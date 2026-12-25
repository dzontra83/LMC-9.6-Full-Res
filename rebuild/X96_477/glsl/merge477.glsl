// X96_477 (Xenius GR1): the quad kernel of 219 / 236, every photosite with the same formula as there; only the reading is different. GCam's quad extraction stores four photosites
// per texel; virtual cell z holds the physical columns 2z - (z & 1) and 2z - 1 + (z & 1) (rows alike), so the physical 5x5 around the target always lies in 3x3 texels: each texel is
// read once (9 reads, not 25) and the colour of a photosite is known when the shader is compiled. No arithmetic tricks (unlike 474, which gave a saw tooth on the phone).
// X96_O (x96_fastmerge477_off.txt): photosite by photosite as before, with the fixed options of 219 (R 2, ACROSS 1, CW 1, CM 0, R2 1) written in.
#if defined(QUAD_BAYER) && !defined(SABRE_RGB)
#ifndef X96_ALONG
#define X96_ALONG 0.5
#endif
#ifndef X96_GLIN
#define X96_GLIN 1.0
#define X96_CLIN 1.0
#endif
#if defined(BAYER_BGGR)
#define X96I(i) (3 - (i))
#elif defined(BAYER_GRBG)
#define X96I(i) ((i) ^ 1)
#elif defined(BAYER_GBRG)
#define X96I(i) ((i) ^ 2)
#else
#define X96I(i) (i)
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
  vec3 w = vec3(0.0), s = w, X = w, Y = w;
  float xx = 0.0, yy = 0.0, xy = 0.0, xv = 0.0, yv = 0.0, vv = 0.0;
  vec3 L = vec3(1e30), H = vec3(-1e30);
// photosite p, number i of texel e
#define X96P(i) { \
  float a = e[i] * gains[X96I(i)] + black_levels_times_gains[X96I(i)]; \
  vec2 d = vec2(p) + 0.5 - t; \
  float g = GetKernelWeight(d, k); \
  if (X96I(i) == 1 || X96I(i) == 2) { \
    w.g += g; s.g += g * a; X.g += g * d.x; Y.g += g * d.y; \
    xx += g * d.x * d.x; yy += g * d.y * d.y; xy += g * d.x * d.y; xv += g * d.x * a; yv += g * d.y * a; vv += g * a * a; \
    L.g = min(L.g, a); H.g = max(H.g, a); \
  } else if (X96I(i) == 0) { w.r += g; s.r += g * a; X.r += g * d.x; Y.r += g * d.y; L.r = min(L.r, a); H.r = max(H.r, a); \
  } else { w.b += g; s.b += g * a; X.b += g * d.x; Y.b += g * d.y; L.b = min(L.b, a); H.b = max(H.b, a); } }
#ifdef X96_O
  for (int y = -2; y <= 2; ++y) {
    for (int x = -2; x <= 2; ++x) {
      ivec2 p = c + ivec2(x, y);
      ivec2 v = p + ((p & 3) + 1) / 2;
      if (any(lessThan(v, ivec2(2))) || any(greaterThanEqual(v, n * 2))) continue;
      vec4 e = vec4(texelFetch(bayer_texture, v >> 1, 0));
      int i = ((v.y & 1) << 1) | (v.x & 1);
      X96P(i)
    }
  }
#else
  if (x96_fw <= 0.0) { A = w; B = w; return; }
#define X96Q(i, q) p = q; if (abs(p.x - c.x) < 3 && abs(p.y - c.y) < 3) X96P(i)
  for (int y = 0; y < 3; ++y) {
    for (int x = 0; x < 3; ++x) {
      ivec2 z = ((c - 1) >> 1) + ivec2(x, y);
      if (any(lessThan(z, ivec2(1))) || any(greaterThanEqual(z, n))) continue;
      vec4 e = vec4(texelFetch(bayer_texture, z, 0));
      ivec2 u = 2 * z - (z & 1), v = 2 * z - 1 + (z & 1), p;
      X96Q(0, u)
      X96Q(1, ivec2(v.x, u.y))
      X96Q(2, ivec2(u.x, v.y))
      X96Q(3, v)
    }
  }
#endif
  if (w.r > 0.0 && w.g > 0.0 && w.b > 0.0) {
    // weighted least-squares plane through the greens, trusted as far as it explains their variance; only for frames GCam fully trusts (236)
    vec3 m = s / w, a = X / w, b = Y / w;
    float cx = xx - w.g * a.g * a.g, cy = yy - w.g * b.g * b.g, cz = xy - w.g * a.g * b.g;
    float dx = xv - w.g * a.g * m.g, dy = yv - w.g * b.g * m.g;
    float d = cx * cy - cz * cz;
    vec2 g = vec2(0.0);
    if (d > 1e-4 * w.g * w.g) g = vec2(cy * dx - cz * dy, cx * dy - cz * dx) / d;
    g *= clamp((g.x * dx + g.y * dy) / max(vv - w.g * m.g * m.g, 1e-12), 0.0, 1.0);
    if (x96_fw < float(X96_FWMIN)) g = vec2(0.0);
    A = vec3(clamp(m.r - float(X96_CLIN) * dot(g, vec2(a.r, b.r)), L.r, H.r), clamp(m.g - float(X96_GLIN) * dot(g, vec2(a.g, b.g)), L.g, H.g), clamp(m.b - float(X96_CLIN) * dot(g, vec2(a.b, b.b)), L.b, H.b)) * w;
    B = w;
    return;
  }
  X96NatSampleNeighborhoodRBF(sampl_uv, covariance, A, B);
}
#endif
