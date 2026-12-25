// X96_483 / 479 (Xenius GR1): the quad kernel of 219 / 236 in eight ways to write it down. W = 0 is the text of 476 token for token (its fixed options written in); 1 to 7 are the same sums
// in the same formulas, faster to compute. The compiler of the phone's graphics driver got two such texts wrong (474, 477: the last row of texels, seen as a saw tooth along the sensor's
// rows), so X96Merge478 lets the phone draw all of them once, compares them with the exact result and only then uses the fastest right one.
// 479: the phone's preprocessor does not expand a macro whose name was handed to another macro (478 handed over X96T: six of eight ways refused). No such thing here any more.
// W = 4 C + 2 B + A, set by the lines "#define X96A 1" and so on that libx96cfa187.so puts in front:
//   A  the nine texels written out instead of a loop        B  four photosites at a time        C  texture() and distances in floats instead of texelFetch() and whole numbers
//   C alone: photosite by photosite as in 0, but without indices that are only known while drawing (they are what makes 0 slow)
// GCam's quad extraction stores four photosites per texel; virtual cell q holds the physical columns 2q - (q & 1) and 2q - 1 + (q & 1) (rows alike): the physical 5x5 lies in 3x3 texels.
#if defined(QUAD_BAYER) && !defined(SABRE_RGB)
#ifndef X96A
#define X96A 0
#endif
#ifndef X96B
#define X96B 0
#endif
#ifndef X96C
#define X96C 0
#endif
#define X96W (4 * X96C + 2 * X96B + X96A)
int X96Chan(ivec2 v) {
  int i = ((v.y & 1) << 1) | (v.x & 1);
#if defined(BAYER_BGGR)
#define X96S wzyx
#define X96I(i) (3 - i)
  return 3 - i;
#elif defined(BAYER_GRBG)
#define X96S yxwz
#define X96I(i) (i ^ 1)
  return i ^ 1;
#elif defined(BAYER_GBRG)
#define X96S zwxy
#define X96I(i) (i ^ 2)
  return i ^ 2;
#else
#define X96S xyzw
#define X96I(i) i
  return i;
#endif
}
vec3 X96QuadCov(vec3 c) {
  float h = 0.5 * (c.x + c.y);
  float q = sqrt(max(0.25 * (c.x - c.y) * (c.x - c.y) + c.z * c.z, 0.0));
  float l1 = h + q, l2 = max(h - q, 0.0);
  vec2 u = (abs(c.z) > 1e-6) ? normalize(vec2(l1 - c.y, c.z)) : ((c.x >= c.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0));
  vec2 v = vec2(-u.y, u.x);
  float an = (l1 - l2) / max(l1 + l2, 1e-6);
  float a = l1 * mix(1.0, float(1.0), an), b = l2 * mix(1.0, float(0.5), an);
  return vec3(a * u.x * u.x + b * v.x * v.x, a * u.y * u.y + b * v.y * v.y, a * u.x * u.y + b * v.x * v.y);
}
void SampleNeighborhoodRBF(in vec2 sampl_uv, in vec3 covariance,
                           out vec3 accum_intensities, out vec3 accum_weights) {
  vec2 t = sampl_uv * (tex_size.xy * 2.0) - 1.0;
  ivec2 c = ivec2(floor(t));
  ivec2 lim = ivec2(tex_size.xy) * 2;
  vec3 qc = X96QuadCov(covariance);
#if X96W == 0
  vec3 cc = qc * float(1.0);
  vec3 sw = vec3(0.0), sv = vec3(0.0), sx = vec3(0.0), sy = vec3(0.0);
  float gxx = 0.0, gyy = 0.0, gxy = 0.0, gxv = 0.0, gyv = 0.0, gvv = 0.0;
  float gmin = 1e30, gmax = -1e30;
  vec2 rbmin = vec2(1e30), rbmax = vec2(-1e30);
  for (int y = -2; y <= 2; ++y) {
    for (int x = -2; x <= 2; ++x) {
      ivec2 p = c + ivec2(x, y);
      ivec2 v = p + ((p & 3) + 1) / 2;
      if (any(lessThan(v, ivec2(2))) || any(greaterThanEqual(v, lim))) continue;
      vec4 cell = vec4(texelFetch(bayer_texture, v >> 1, 0));
      int ch = X96Chan(v);
      float val = cell[((v.y & 1) << 1) | (v.x & 1)] * gains[ch] + black_levels_times_gains[ch];
      vec2 d = vec2(p) + 0.5 - t;
      if (ch == 1 || ch == 2) {
        float k = GetKernelWeight(d, qc);
        sw.g += k; sv.g += k * val; sx.g += k * d.x; sy.g += k * d.y;
        gxx += k * d.x * d.x; gyy += k * d.y * d.y; gxy += k * d.x * d.y; gxv += k * d.x * val; gyv += k * d.y * val; gvv += k * val * val;
        gmin = min(gmin, val); gmax = max(gmax, val);
      } else {
        float k = GetKernelWeight(d, cc);
        int o = ch == 0 ? 0 : 2;
        sw[o] += k; sv[o] += k * val; sx[o] += k * d.x; sy[o] += k * d.y;
        if (o == 0) { rbmin.x = min(rbmin.x, val); rbmax.x = max(rbmax.x, val); }
        else { rbmin.y = min(rbmin.y, val); rbmax.y = max(rbmax.y, val); }
      }
    }
  }
#else
  vec3 sw = vec3(0.0), sv = sw, sx = sw, sy = sw, L = vec3(1e30), H = -L;
  float gxx = 0.0, gyy = 0.0, gxy = 0.0, gxv = 0.0, gyv = 0.0, gvv = 0.0;
  vec4 e, G = gains.X96S, K = black_levels_times_gains.X96S;
  ivec2 z = (c - 1) >> 1;
  vec2 o = vec2(c) + 0.5 - t;
#define X96O(q) all(greaterThan(q, ivec2(0))) && all(lessThan(q, lim / 2))
#if X96W > 4
#define X96E texture(bayer_texture, (vec2(q) + 0.5) * tex_size.zw)
// one texel: u and v are its two physical columns and rows, counted from c
#define X96U(x, y) vec2 s = abs(vec2(z & 1) - vec2(x & 1, y & 1)), u = vec2(c & 1) - 2.0 + 2.0 * vec2(x, y) - s, v = u - 1.0 + 2.0 * s;
#else
#define X96E texelFetch(bayer_texture, q, 0)
#define X96U(x, y) ivec2 s = q & 1; vec2 u = vec2(2 * q - s - c), v = vec2(2 * q - 1 + s - c);
#endif
#define X96T(x, y) { ivec2 q = z + ivec2(x, y); X96U(x, y) if (X96O(q)) { e = vec4(X96E) * G + K; X96M } }
#if X96W != 4
  if (x96_fw <= 0.0) { accum_intensities = sw; accum_weights = sw; return; }
#endif
#if !X96B
// a photosite of colour i with value a at distance d: green, red, blue
#define X96G { sw.g += k; sv.g += k * a; sx.g += k * d.x; sy.g += k * d.y; gxx += k * d.x * d.x; gyy += k * d.y * d.y; gxy += k * d.x * d.y; gxv += k * d.x * a; gyv += k * d.y * a; gvv += k * a * a; L.g = min(L.g, a); H.g = max(H.g, a); }
#define X96N(o) { sw.o += k; sv.o += k * a; sx.o += k * d.x; sy.o += k * d.y; L.o = min(L.o, a); H.o = max(H.o, a); }
#define X96P(i, a) { float k = GetKernelWeight(d, qc); if (i == 1 || i == 2) X96G else if (i == 0) X96N(r) else X96N(b) }
#if X96W == 4
  for (int y = -2; y <= 2; ++y) for (int x = -2; x <= 2; ++x) {
    ivec2 p = c + ivec2(x, y), v = p + ((p & 3) + 1) / 2, q = v >> 1;
    if (!(X96O(q))) continue;
    e = vec4(texelFetch(bayer_texture, q, 0)) * G + K; v &= 1;
    vec2 d = vec2(p) + 0.5 - t, f = v.y == 0 ? e.xy : e.zw;
    float a = v.x == 0 ? f.x : f.y;
    int i = X96Chan(v);
    X96P(i, a)
  }
#else
#define X96Q(i, X, Y) if (abs(X) < 2.5 && abs(Y) < 2.5) { float a = e[i]; vec2 d = vec2(X, Y) + o; const int n = X96I(i); X96P(n, a) }
#define X96M X96Q(0, u.x, u.y) X96Q(1, v.x, u.y) X96Q(2, u.x, v.y) X96Q(3, v.x, v.y)
#endif
#else
  // four photosites at a time; outside of the 5x5: weight 0, and never smallest or largest
  vec4 W = vec4(0.0), V = W, A = W, B = W, M = W + 1e30, N = -M;
#define X96M vec4 X = vec2(u.x, v.x).xyxy + o.x, Y = vec2(u.y, v.y).xxyy + o.y; bvec4 m = lessThan(abs(vec4(u, v)), vec4(2.5)); m = bvec4(m.x && m.y, m.z && m.y, m.x && m.w, m.z && m.w); \
  vec4 k = mix(vec4(0.0), exp2(-0.5 * (X * X * qc.x + Y * Y * qc.y + X * Y * qc.z * 2.0)) + 0.00005, m), h = k * e, f = k * X, g = k * Y; W += k; V += h; A += f; B += g; M = min(M, mix(vec4(1e30), e, m)); N = max(N, mix(vec4(-1e30), e, m)); \
  X = X.X96S; Y = Y.X96S; f = f.X96S; h = h.X96S; gxx += dot(f.yz, X.yz); gyy += dot(g.X96S.yz, Y.yz); gxy += dot(f.yz, Y.yz); gxv += dot(h.yz, X.yz); gyv += dot(h.yz, Y.yz); gvv += dot(h.yz, e.X96S.yz);
#endif
#if X96A
  X96T(0, 0) X96T(1, 0) X96T(2, 0) X96T(0, 1) X96T(1, 1) X96T(2, 1) X96T(0, 2) X96T(1, 2) X96T(2, 2)
#elif X96W != 4
  for (int y = -1; y <= 1; ++y) for (int x = -1; x <= 1; ++x) X96T(x + 1, y + 1)
#endif
#if X96B
#define X96R(f) vec3(f.X96S.x, f.X96S.y + f.X96S.z, f.X96S.w)
  sw = X96R(W); sv = X96R(V); sx = X96R(A); sy = X96R(B); M = M.X96S; N = N.X96S; L = vec3(M.x, min(M.y, M.z), M.w); H = vec3(N.x, max(N.y, N.z), N.w);
#endif
  float gmin = L.g, gmax = H.g;
  vec2 rbmin = L.rb, rbmax = H.rb;
#endif
  if (sw.r > 0.0 && sw.g > 0.0 && sw.b > 0.0) {
    // weighted least-squares plane through the greens: centred moments
    vec3 m = sv / sw, mx = sx / sw, my = sy / sw;
    float cxx = gxx - sw.g * mx.g * mx.g, cyy = gyy - sw.g * my.g * my.g, cxy = gxy - sw.g * mx.g * my.g;
    float cxv = gxv - sw.g * mx.g * m.g, cyv = gyv - sw.g * my.g * m.g;
    float det = cxx * cyy - cxy * cxy;
    vec2 grad = vec2(0.0);
    if (det > 1e-4 * sw.g * sw.g) grad = vec2(cyy * cxv - cxy * cyv, cxx * cyv - cxy * cxv) / det;
    float gr = (gmax - gmin) * float(0.0);
    float vt = gvv - sw.g * m.g * m.g;
    float ve = grad.x * cxv + grad.y * cyv;
    grad *= clamp(ve / max(vt, 1e-12), 0.0, 1.0);
    if (x96_fw < float(X96_FWMIN)) grad = vec2(0.0);
    float g0 = clamp(m.g - float(1.0) * dot(grad, vec2(mx.g, my.g)), gmin, gmax);
    float r0 = clamp(m.r - float(1.0) * dot(grad, vec2(mx.r, my.r)), rbmin.x - gr, rbmax.x + gr);
    float b0 = clamp(m.b - float(1.0) * dot(grad, vec2(mx.b, my.b)), rbmin.y - gr, rbmax.y + gr);
    // 483: frames of another light than GCam's reference frame (gains.y = 1 / 959 there): the darker a frame, the more read noise it brings, the less it counts
    if (gains.y < 7e-4 || gains.y > 2.3e-3) sw *= inversesqrt(gains.y * 959.0);
    accum_intensities = vec3(r0, g0, b0) * sw;
    accum_weights = sw;
    return;
  }
  X96NatSampleNeighborhoodRBF(sampl_uv, covariance, accum_intensities, accum_weights);
}
#endif
