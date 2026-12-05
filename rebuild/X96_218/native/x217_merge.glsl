// X96_218 (Xenius GR1): quad geometry for Sabre's merge kernel. GCam's quad extraction builds each 2x2 cell from
// four neighbouring quads, so virtual pixel v sits at physical v - {0,2,1,1}[v & 3] (v >= 2); the native 3x3 RBF
// treats them as a regular Bayer grid. Here the kernel runs over the physical 5x5 around the target, each photosite
// at its true position, so every colour (which arrives in 2x2 clumps on a quad sensor) has support on both sides of
// the target. The kernel is stretched along the local edge (the guide's low-precision axis) so it bridges the clumps
// instead of tracing them. Original code; idea credit MSL / juhana.
#if defined(QUAD_BAYER) && !defined(SABRE_RGB)
#ifndef X96_R
#define X96_R 2
#endif
#ifndef X96_ALONG
#define X96_ALONG 0.5
#endif
#ifndef X96_ACROSS
#define X96_ACROSS 1.0
#endif
int X96Chan(ivec2 v) {
  int i = ((v.y & 1) << 1) | (v.x & 1);
#if defined(BAYER_BGGR)
  return 3 - i;
#elif defined(BAYER_GRBG)
  return i ^ 1;
#elif defined(BAYER_GBRG)
  return i ^ 2;
#else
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
  float a = l1 * mix(1.0, float(X96_ACROSS), an), b = l2 * mix(1.0, float(X96_ALONG), an);
  return vec3(a * u.x * u.x + b * v.x * v.x, a * u.y * u.y + b * v.y * v.y, a * u.x * u.y + b * v.x * v.y);
}
void SampleNeighborhoodRBF(in vec2 sampl_uv, in vec3 covariance,
                           out vec3 accum_intensities, out vec3 accum_weights) {
  vec2 t = sampl_uv * (tex_size.xy * 2.0) - 1.0;
  ivec2 c = ivec2(floor(t));
  ivec2 lim = ivec2(tex_size.xy) * 2;
  vec3 qc = X96QuadCov(covariance);
  vec3 ac = vec3(0.0), aw = vec3(0.0);
  for (int y = -X96_R; y <= X96_R; ++y) {
    for (int x = -X96_R; x <= X96_R; ++x) {
      ivec2 p = c + ivec2(x, y);
      ivec2 v = p + ((p & 3) + 1) / 2;
      if (any(lessThan(v, ivec2(2))) || any(greaterThanEqual(v, lim))) continue;
      vec4 cell = vec4(texelFetch(bayer_texture, v >> 1, 0));
      int ch = X96Chan(v);
      float val = cell[((v.y & 1) << 1) | (v.x & 1)] * gains[ch] + black_levels_times_gains[ch];
      float k = GetKernelWeight(vec2(p) + 0.5 - t, qc);
      int o = ch == 0 ? 0 : (ch == 3 ? 2 : 1);
      ac[o] += val * k;
      aw[o] += k;
    }
  }
  if (aw.r > 0.0 && aw.g > 0.0 && aw.b > 0.0) {
    accum_intensities = ac;
    accum_weights = aw;
    return;
  }
  X96NatSampleNeighborhoodRBF(sampl_uv, covariance, accum_intensities, accum_weights);
}
#endif
