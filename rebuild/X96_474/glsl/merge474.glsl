// X96_474 (Xenius GR1): the quad kernel of 219 / 236 with the same result in fewer steps. GCam's quad extraction stores four photosites per texel; virtual cell q holds the
// physical columns 2q - (q & 1) and 2q - 1 + (q & 1) (rows alike), so the physical 5x5 around the target always lies in 3x3 texels: 9 reads and four photosites at a time
// instead of 25 reads, an index and a branch for each one. Photosites outside the 5x5 (one row, one column) get weight 0. Values are taken relative to the middle texel
// (less rounding than 219 on flat areas). A frame that GCam rejects at this place adds nothing, so nothing is computed for it.
// X96_O (x96_fastmerge474_off.txt): the kernel of 219 / 236 as it was, its fixed options (R 2, ACROSS 1, CW 1, CM 0, R2 1) written in.
#if defined(QUAD_BAYER) && !defined(SABRE_RGB)
#ifndef X96_ALONG
#define X96_ALONG 0.5
#endif
#ifndef X96_GLIN
#define X96_GLIN 1.0
#define X96_CLIN 1.0
#endif
#if defined(BAYER_BGGR)
#define X96S(a) (a).wzyx
#define X96I(i) 3 - i
#elif defined(BAYER_GRBG)
#define X96S(a) (a).yxwz
#define X96I(i) i ^ 1
#elif defined(BAYER_GBRG)
#define X96S(a) (a).zwxy
#define X96I(i) i ^ 2
#else
#define X96S(a) (a)
#define X96I(i) i
#endif
vec3 X96Cov(vec3 c) {
  float h = 0.5 * (c.x + c.y);
  float q = sqrt(max(0.25 * (c.x - c.y) * (c.x - c.y) + c.z * c.z, 0.0));
  float a = h + q, m = max(h - q, 0.0);
  vec2 u = (abs(c.z) > 1e-6) ? normalize(vec2(a - c.y, c.z)) : ((c.x >= c.y) ? vec2(1.0, 0.0) : vec2(0.0, 1.0));
  vec2 v = vec2(-u.y, u.x);
  float b = m * mix(1.0, float(X96_ALONG), (a - m) / max(a + m, 1e-6));
  return vec3(a * u.x * u.x + b * v.x * v.x, a * u.y * u.y + b * v.y * v.y, a * u.x * u.y + b * v.x * v.y);
}
void SampleNeighborhoodRBF(in vec2 sampl_uv, in vec3 covariance, out vec3 A, out vec3 B) {
  vec2 t = sampl_uv * (tex_size.xy * 2.0) - 1.0;
  ivec2 c = ivec2(floor(t)), n = ivec2(tex_size.xy);
  vec3 k = X96Cov(covariance);
#ifdef X96_O
  vec3 w = vec3(0.0), s = w, X = w, Y = w;
  float xx = 0.0, yy = 0.0, xy = 0.0, xv = 0.0, yv = 0.0, vv = 0.0, l = 1e30, h = -1e30;
  vec2 L = vec2(1e30), H = vec2(-1e30);
  for (int y = -2; y <= 2; ++y) {
    for (int x = -2; x <= 2; ++x) {
      ivec2 p = c + ivec2(x, y);
      ivec2 v = p + ((p & 3) + 1) / 2;
      if (any(lessThan(v, ivec2(2))) || any(greaterThanEqual(v, n * 2))) continue;
      vec4 e = vec4(texelFetch(bayer_texture, v >> 1, 0));
      int i = ((v.y & 1) << 1) | (v.x & 1), q = X96I(i);
      float a = e[i] * gains[q] + black_levels_times_gains[q];
      vec2 d = vec2(p) + 0.5 - t;
      float g = GetKernelWeight(d, k);
      if (q == 1 || q == 2) {
        w.g += g; s.g += g * a; X.g += g * d.x; Y.g += g * d.y;
        xx += g * d.x * d.x; yy += g * d.y * d.y; xy += g * d.x * d.y; xv += g * d.x * a; yv += g * d.y * a; vv += g * a * a;
        l = min(l, a); h = max(h, a);
      } else {
        int o = q == 0 ? 0 : 2;
        w[o] += g; s[o] += g * a; X[o] += g * d.x; Y[o] += g * d.y;
        if (o == 0) { L.x = min(L.x, a); H.x = max(H.x, a); }
        else { L.y = min(L.y, a); H.y = max(H.y, a); }
      }
    }
  }
  if (w.r > 0.0 && w.g > 0.0 && w.b > 0.0) {
    vec3 m = s / w, a = X / w, b = Y / w;
    float cx = xx - w.g * a.g * a.g, cy = yy - w.g * b.g * b.g, cz = xy - w.g * a.g * b.g;
    float dx = xv - w.g * a.g * m.g, dy = yv - w.g * b.g * m.g;
    float d = cx * cy - cz * cz;
    vec2 g = vec2(0.0);
    if (d > 1e-4 * w.g * w.g) g = vec2(cy * dx - cz * dy, cx * dy - cz * dx) / d;
    g *= clamp((g.x * dx + g.y * dy) / max(vv - w.g * m.g * m.g, 1e-12), 0.0, 1.0);
    if (x96_fw < float(X96_FWMIN)) g = vec2(0.0);
    A = vec3(clamp(m.r - float(X96_CLIN) * dot(g, vec2(a.r, b.r)), L.x, H.x), clamp(m.g - float(X96_GLIN) * dot(g, vec2(a.g, b.g)), l, h), clamp(m.b - float(X96_CLIN) * dot(g, vec2(a.b, b.b)), L.y, H.y)) * w;
    B = w;
    return;
  }
#else
  A = vec3(0.0); B = A;
  if (x96_fw <= 0.0) return;
  ivec2 o = (c - 1) >> 1;
  vec4 E = X96S(vec4(texelFetch(bayer_texture, clamp(o + 1, ivec2(1), n - 1), 0))) * gains + black_levels_times_gains;
  E.z = E.y;
  // in the order R, G, G, B: sum w, w*v, w*dx, w*dy; smallest and largest value
  vec4 F = black_levels_times_gains - E, W = vec4(0.0), V = W, X = W, Y = W, L = W + 1e30, H = -L;
  vec3 M = A, N = A;      // green: w*(dx dx, dy dy, dx dy), w*v*(dx, dy, v)
  for (int j = 0; j < 3; ++j) {
    int q = o.y + j, s = q & 1;
    if (q < 1 || q >= n.y) continue;
    ivec2 r = ivec2(2 * q - s, 2 * q - 1 + s);
    vec4 y = X96S((vec2(r) + 0.5 - t.y).xxyy), e = X96S(vec2(lessThanEqual(abs(r - c.y), ivec2(2))).xxyy), g = -0.5 * k.y * y * y, f = -k.z * y;
    for (int i = 0; i < 3; ++i) {
      int z = o.x + i, u = z & 1;
      if (z < 1 || z >= n.x) continue;
      ivec2 l = ivec2(2 * z - u, 2 * z - 1 + u);
      vec4 x = X96S((vec2(l) + 0.5 - t.x).xyxy), m = e * X96S(vec2(lessThanEqual(abs(l - c.x), ivec2(2))).xyxy);
      vec4 a = X96S(vec4(texelFetch(bayer_texture, ivec2(z, q), 0))) * gains + F;
      vec4 w = m * (exp2(x * (f - 0.5 * k.x * x) + g) + 0.00005), h = 1e30 - m * 1e30, v = w * a, wx = w * x, wy = w * y;
      W += w; V += v; X += wx; Y += wy;
      L = min(L, a + h); H = max(H, a - h);
      M += vec3(dot(wx.yz, x.yz), dot(wy.yz, y.yz), dot(wx.yz, y.yz));
      N += vec3(dot(v.yz, x.yz), dot(v.yz, y.yz), dot(v.yz, a.yz));
    }
  }
  vec3 w = vec3(W.x, W.y + W.z, W.w);
  if (min(w.x, min(w.y, w.z)) > 0.0) {
    // weighted least-squares plane through the greens, trusted as far as it explains their variance; only for frames GCam fully trusts (236)
    vec3 m = vec3(V.x, V.y + V.z, V.w) / w, a = vec3(X.x, X.y + X.z, X.w) / w, b = vec3(Y.x, Y.y + Y.z, Y.w) / w;
    vec3 C = M - w.y * vec3(a.y * a.y, b.y * b.y, a.y * b.y), D = N - w.y * m.y * vec3(a.y, b.y, m.y);
    float d = C.x * C.y - C.z * C.z;
    if (d > 1e-4 * w.y * w.y && x96_fw >= float(X96_FWMIN)) {
      vec2 g = vec2(C.y * D.x - C.z * D.y, C.x * D.y - C.z * D.x) / d;
      m -= vec3(X96_CLIN, X96_GLIN, X96_CLIN) * clamp(dot(g, D.xy) / max(D.z, 1e-12), 0.0, 1.0) * (g.x * a + g.y * b);
    }
    A = (clamp(m, vec3(L.x, min(L.y, L.z), L.w), vec3(H.x, max(H.y, H.z), H.w)) + E.xyw) * w;
    B = w;
    return;
  }
#endif
  X96NatSampleNeighborhoodRBF(sampl_uv, covariance, A, B);
}
#endif
