// X96_251: ER remosaic on the GPU, in row bands. GLES 3.1 compute port of libtbin quad.c mode 0 (main 50 MP quad CFA
// -> Bayer RGGB): QSC apply, pass A (directional cubic green), pass M (block moments), pass C (colour line fit).
// quad.c is the C port of RawR app/src/main/cpp/imaging/CfaRemosaic.h, quality Detail, by Ed (GPL-3.0, see
// LICENSE-RAWR); this file ports that port and is GPL-3.0 as well. Same arithmetic in the same order as the scalar C
// code; "precise" (OES_gpu_shader5 / ES 3.2) keeps the compiler from fusing or reordering it, so the result can be
// compared exactly with the CPU (tools/er_gpu). All coordinates are frame coordinates; textures hold a band of rows:
// tex row = frame row - oy. Pass C writes 8 pixels per rgba32ui texel (2 x u16 per component) = the u16 row layout.
#if __VERSION__ < 320
#extension GL_OES_gpu_shader5 : enable
#endif
#if __VERSION__ >= 320 || defined(GL_OES_gpu_shader5)
#define PRECISE precise
#else
#define PRECISE
#endif
precision highp float; precision highp int;
layout(local_size_x = 16, local_size_y = 16) in;
uniform ivec4 geo;                                // x: w, y: h, z: black
uniform ivec4 band;                               // x: first output unit (row / group row / block row), y: count,
                                                  // z: source / corr band origin row, w: green band origin row
int qch(int bx, int by) { int i = ((by & 1) << 1) | (bx & 1); return i == 0 ? 0 : (i == 3 ? 2 : 1); }
float qherm(float p0, float p1, float m0, float m1, float t) {
  PRECISE float t2 = t * t, t3 = t2 * t;
  PRECISE float v = (2.0 * t3 - 3.0 * t2 + 1.0) * p0 + (t3 - 2.0 * t2 + t) * m0 + (-2.0 * t3 + 3.0 * t2) * p1 + (t3 - t2) * m1;
  float lo = min(p0, p1), hi = max(p0, p1); return v < lo ? lo : (v > hi ? hi : v);
}
uint qround(float v) { if (v < 0.0) v = 0.0; if (v > 65535.0) v = 65535.0; return uint(int(v + 0.5)); }

#if ER_PASS == 1
// QSC: (v - black) * inverse gain (bilinear over 32 x 24 region centres, per colour and sub-pixel), 16.16 fixed point
uniform highp usampler2D src;                     // R16UI raw band (origin band.z)
layout(r32ui, binding = 0) writeonly uniform highp uimage2D dst;    // corrected band (origin band.z)
layout(std430, binding = 1) readonly buffer QT { float qt[]; };   // [3][4][24][32]
float qtv(int k, int p, int r, int c) { return qt[((k * 4 + p) * 24 + r) * 32 + c]; }
void main() {
  int x = int(gl_GlobalInvocationID.x), y = band.x + int(gl_GlobalInvocationID.y), w = geo.x, h = geo.y, blk = geo.z;
  if (x >= w || y >= band.x + band.y) return;
  ivec2 t = ivec2(x, y - band.z);
  int v = int(texelFetch(src, t, 0).r);
  if (v >= 1020) { imageStore(dst, t, uvec4(uint(v))); return; }
  int hw = w >> 1;
  PRECISE float yy = ((float(y >> 1) + 0.5) * 24.0) / float(h >> 1) - 0.5;
  if (yy < 0.0) yy = 0.0; if (yy > 23.0) yy = 23.0;
  int y0i = int(yy); if (y0i > 22) y0i = 22; PRECISE float fy = yy - float(y0i);
  int p = ((y & 1) << 1) | (x & 1), i = x >> 1, k = qch(i & 1, y >> 1);
  PRECISE float xx = ((float(i) + 0.5) * 32.0) / float(hw) - 0.5;
  if (xx < 0.0) xx = 0.0; if (xx > 31.0) xx = 31.0;
  int c0 = int(xx); if (c0 > 30) c0 = 30;
  PRECISE float a0 = qtv(k, p, y0i, c0) + fy * (qtv(k, p, y0i + 1, c0) - qtv(k, p, y0i, c0));
  PRECISE float a1 = qtv(k, p, y0i, c0 + 1) + fy * (qtv(k, p, y0i + 1, c0 + 1) - qtv(k, p, y0i, c0 + 1));
  PRECISE float gf = (a0 + (xx - float(c0)) * (a1 - a0)) * 65536.0 + 0.5;
  int G = int(gf);
  int r = blk + (((v - blk) * G + 32768) >> 16);
  imageStore(dst, t, uvec4(uint(clamp(r, 0, 65535))));
}
#endif

#if ER_PASS == 2
// pass A: one invocation per 2x2 group; green groups copy, R/B groups get the directional cubic green
uniform highp usampler2D src;                     // corrected band (origin band.z)
layout(r32ui, binding = 0) writeonly uniform highp uimage2D gout;   // green band (origin band.w)
float RAW(int x, int y) { return float(texelFetch(src, ivec2(x, y - band.z), 0).r); }
float PX(int x, int y) { return RAW(clamp(x, 0, geo.x - 1), clamp(y, 0, geo.y - 1)); }
float green_at(int X, int Y) {                    // RawR CfaRemosaicGreen::at, n = 2, cubic (border groups)
  int w = geo.x, h = geo.y;
  int x0 = X & ~1, y0 = Y & ~1;
  int xl = x0 - 1 >= 0 ? x0 - 1 : x0 + 2, xr = x0 + 2 < w ? x0 + 2 : xl;
  int yt = y0 - 1 >= 0 ? y0 - 1 : y0 + 2, yb = y0 + 2 < h ? y0 + 2 : yt;
  float gl = PX(xl, Y), gr = PX(xr, Y), gt = PX(X, yt), gb = PX(X, yb);
  PRECISE float th = xr != xl ? float(X - xl) / float(xr - xl) : 0.5, tv = yb != yt ? float(Y - yt) / float(yb - yt) : 0.5;
  PRECISE float gh = gl + (gr - gl) * th, gv = gt + (gb - gt) * tv;
  if (xr != xl) { float len = float(xr - xl); gh = qherm(gl, gr, (gl - PX(xl - 1 < 0 ? 0 : xl - 1, Y)) * len, (PX(xr + 1 > w - 1 ? w - 1 : xr + 1, Y) - gr) * len, th); }
  if (yb != yt) { float len = float(yb - yt); gv = qherm(gt, gb, (gt - PX(X, yt - 1 < 0 ? 0 : yt - 1)) * len, (PX(X, yb + 1 > h - 1 ? h - 1 : yb + 1) - gb) * len, tv); }
  PRECISE float ah = abs(gl - gr) + abs(PX(x0, Y) - PX(x0 + 1, Y)) + 0.5 * abs(PX(x0 - 3, Y) - PX(x0 + 4, Y));
  PRECISE float av = abs(gt - gb) + abs(PX(X, y0) - PX(X, y0 + 1)) + 0.5 * abs(PX(X, y0 - 3) - PX(X, y0 + 4));
  PRECISE float wh = 1.0 / ((ah + 1.0) * (ah + 1.0)), wv = 1.0 / ((av + 1.0) * (av + 1.0));
  PRECISE float r = (wh * gh + wv * gv) / (wh + wv);
  return r;
}
void G(int x, int y, uint v) { imageStore(gout, ivec2(x, y - band.w), uvec4(v)); }
void main() {
  int gx = int(gl_GlobalInvocationID.x), gy = band.x + int(gl_GlobalInvocationID.y), w = geo.x, h = geo.y;
  if (gx >= (w + 1) / 2 || gy >= band.x + band.y) return;
  int x0 = gx * 2, y0 = gy * 2;
  if (qch(gx, gy) == 1) {
    for (int j = 0; j < 2; ++j) for (int i = 0; i < 2; ++i)
      if (y0 + j < h && x0 + i < w) G(x0 + i, y0 + j, uint(RAW(x0 + i, y0 + j)));
    return;
  }
  float g[4];
  if (!(x0 >= 4 && y0 >= 4 && x0 + 5 < w && y0 + 5 < h)) {
    for (int j = 0; j < 2; ++j) for (int i = 0; i < 2; ++i) g[j * 2 + i] = (y0 + j < h && x0 + i < w) ? green_at(x0 + i, y0 + j) : 0.0;
  } else {
    float gh[4], ah[2], gv[4], av[2];
    for (int j = 0; j < 2; ++j) {
      int yy = y0 + j; float gl = RAW(x0 - 1, yy), gr = RAW(x0 + 2, yy);
      PRECISE float a = abs(gl - gr) + abs(RAW(x0, yy) - RAW(x0 + 1, yy)) + 0.5 * abs(RAW(x0 - 3, yy) - RAW(x0 + 4, yy)); ah[j] = a;
      for (int i = 0; i < 2; ++i)
        gh[j * 2 + i] = qherm(gl, gr, (gl - RAW(x0 - 2, yy)) * 3.0, (RAW(x0 + 3, yy) - gr) * 3.0, float(i + 1) / 3.0);
    }
    for (int i = 0; i < 2; ++i) {
      int xx = x0 + i; float gt = RAW(xx, y0 - 1), gb = RAW(xx, y0 + 2);
      PRECISE float a = abs(gt - gb) + abs(RAW(xx, y0) - RAW(xx, y0 + 1)) + 0.5 * abs(RAW(xx, y0 - 3) - RAW(xx, y0 + 4)); av[i] = a;
      for (int j = 0; j < 2; ++j)
        gv[j * 2 + i] = qherm(gt, gb, (gt - RAW(xx, y0 - 2)) * 3.0, (RAW(xx, y0 + 3) - gb) * 3.0, float(j + 1) / 3.0);
    }
    for (int j = 0; j < 2; ++j) for (int i = 0; i < 2; ++i) {
      PRECISE float a = (ah[j] + 1.0) * (ah[j] + 1.0), b = (av[i] + 1.0) * (av[i] + 1.0);
      PRECISE float r = (gh[j * 2 + i] * b + gv[j * 2 + i] * a) / (a + b); g[j * 2 + i] = r;
    }
  }
  for (int j = 0; j < 2; ++j) for (int i = 0; i < 2; ++i)
    if (y0 + j < h && x0 + i < w) G(x0 + i, y0 + j, qround(g[j * 2 + i]));
}
#endif

#if ER_PASS == 3
// pass M: moments of each R/B 2x2 block (mean green, mean sample, green variance, green/sample covariance)
uniform highp usampler2D src; uniform highp usampler2D grn;
layout(rgba32f, binding = 0) writeonly uniform highp image2D mom;   // (bw + 1) / 2 x block rows, origin band.x
void main() {
  int bx = int(gl_GlobalInvocationID.x), by = band.x + int(gl_GlobalInvocationID.y), w = geo.x, h = geo.y;
  if (bx >= (w + 1) / 2 || by >= band.x + band.y || qch(bx, by) == 1) return;
  float g[4], v[4];
  for (int j = 0; j < 2; ++j) for (int i = 0; i < 2; ++i) {
    int yy = min(2 * by + j, h - 1), xx = min(2 * bx + i, w - 1);
    g[j * 2 + i] = float(texelFetch(grn, ivec2(xx, yy - band.w), 0).r); v[j * 2 + i] = float(texelFetch(src, ivec2(xx, yy - band.z), 0).r);
  }
  PRECISE float mg = 0.25 * ((g[0] + g[1]) + (g[2] + g[3])), mv = 0.25 * ((v[0] + v[1]) + (v[2] + v[3]));
  PRECISE float gg = 0.0, gv = 0.0;
  for (int k = 0; k < 4; ++k) { PRECISE float dg = g[k] - mg; gg += dg * dg; gv += dg * (v[k] - mv); }
  imageStore(mom, ivec2(bx >> 1, by - band.x), vec4(mg, mv, gg, gv));
}
#endif

#if ER_PASS == 4
// pass C: R/B at a foreign site from a colour line fitted to the wanted colour's blocks within 7 px; own colour keeps
// the raw sample, green sites take the green plane. 8 pixels per invocation -> one rgba32ui texel.
uniform highp usampler2D src; uniform highp usampler2D grn; uniform highp sampler2D mom;
uniform int oym;                                  // moments band origin (block row)
layout(rgba32ui, binding = 0) writeonly uniform highp uimage2D dst; // w / 8 x output rows (origin band.x)
layout(std430, binding = 1) readonly buffer TP { int ntap[16]; ivec4 tap[1024]; };  // (dbx, dby, sp bits, 0)
uint px(int x, int y) {
  int w = geo.x, h = geo.y;
  if (x >= w) return 0u;
  int bw = (w + 1) / 2, bh = (h + 1) / 2, ti = ((y & 3) << 2) | (x & 3), n = ntap[ti];
  uint g0u = texelFetch(grn, ivec2(x, y - band.w), 0).r; float g0 = float(g0u);
  if (n == 0) return qch(x & 1, y & 1) != 1 ? texelFetch(src, ivec2(x, y - band.z), 0).r : g0u;
  int bx0 = x >> 1, by0 = y >> 1;
  bool interior = bx0 >= 4 && by0 >= 4 && bx0 + 4 < bw && by0 + 4 < bh;
  PRECISE float sw = 0.0, su = 0.0, sv = 0.0, suu = 0.0, suv = 0.0; float umin = 1e30, umax = -1e30;
  for (int k = 0; k < n; ++k) {
    ivec4 t = tap[ti * 64 + k]; int bx = bx0 + t.x, by = by0 + t.y;
    if (!interior && (bx < 0 || by < 0 || bx >= bw || by >= bh)) continue;
    vec4 m = texelFetch(mom, ivec2(bx >> 1, by - oym), 0);
    PRECISE float d = m.x - g0, e = m.y - g0;
    PRECISE float sg = 0.5 * (g0 > m.x ? g0 : m.x) + 4.0;
    PRECISE float s2 = sg * sg, s4 = s2 * s2, d2 = d * d;
    PRECISE float wgt = intBitsToFloat(t.z) * s4 / (s4 + d2 * d2);
    sw += 4.0 * wgt; su += 4.0 * wgt * d; sv += 4.0 * wgt * e;
    suu += wgt * (m.z + 4.0 * d * d); suv += wgt * (m.w + 4.0 * d * e);
    if (wgt > 1e-3) { umin = umin < d ? umin : d; umax = umax > d ? umax : d; }
  }
  PRECISE float v = g0;
  if (sw > 0.0) {
    PRECISE float mu = su / sw, mv = sv / sw;
    PRECISE float var = suu / sw - mu * mu, cov = suv / sw - mu * mv;
    PRECISE float slope = (cov + 4.0) / (var + 4.0);
    PRECISE float margin = umax - umin;
    float uh = 0.0; if (uh < umin - margin) uh = umin - margin; if (uh > umax + margin) uh = umax + margin;
    v = g0 + mv + slope * (uh - mu) - uh;
  }
  return qround(v);
}
void main() {
  int xo = int(gl_GlobalInvocationID.x), y = band.x + int(gl_GlobalInvocationID.y);
  if (xo * 8 >= geo.x || y >= band.x + band.y) return;
  int x = xo * 8; uvec4 o;
  o.x = px(x, y) | (px(x + 1, y) << 16); o.y = px(x + 2, y) | (px(x + 3, y) << 16);
  o.z = px(x + 4, y) | (px(x + 5, y) << 16); o.w = px(x + 6, y) | (px(x + 7, y) << 16);
  imageStore(dst, ivec2(xo, y - band.x), o);
}
#endif
