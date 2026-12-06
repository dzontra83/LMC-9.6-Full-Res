// X96_219 (Xenius GR1): quad geometry for Sabre's merge kernel. GCam's quad extraction builds each 2x2 cell from
// four neighbouring quads, so virtual pixel v sits at physical v - {0,2,1,1}[v & 3] (v >= 2); the native 3x3 RBF
// treats them as a regular Bayer grid. Here the kernel runs over the physical 5x5 around the target, each photosite
// at its true position (218), stretched along the local edge (218). 219: on a quad sensor each colour arrives in
// 2x2 clumps, so the samples of a colour are often off to one side of the target. A weighted plane fit through the
// greens gives the local gradient; every colour's weighted mean is moved back to the target along that gradient
// (mean - grad . centroid), i.e. red and blue follow green's detail and only their difference to green is averaged.
// Red and blue use a wider kernel than green (X96_CW). Original code; idea credit MSL / juhana.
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
#ifndef X96_CW
#define X96_CW 1.0
#endif
#ifndef X96_CM
#define X96_CM 0.0
#endif
#ifndef X96_R2
#define X96_R2 1
#endif
#ifndef X96_GLIN
#define X96_GLIN 1.0
#endif
#ifndef X96_CLIN
#define X96_CLIN 1.0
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
  vec3 cc = qc * float(X96_CW);
  // per output channel o (0 R, 1 G, 2 B): sum w, sum w*v, sum w*dx, sum w*dy
  vec3 sw = vec3(0.0), sv = vec3(0.0), sx = vec3(0.0), sy = vec3(0.0);
  // green plane moments
  float gxx = 0.0, gyy = 0.0, gxy = 0.0, gxv = 0.0, gyv = 0.0, gvv = 0.0;
  float gmin = 1e30, gmax = -1e30;
  vec2 rbmin = vec2(1e30), rbmax = vec2(-1e30);
  for (int y = -X96_R; y <= X96_R; ++y) {
    for (int x = -X96_R; x <= X96_R; ++x) {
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
  if (sw.r > 0.0 && sw.g > 0.0 && sw.b > 0.0) {
    // weighted least-squares plane through the greens: centred moments
    vec3 m = sv / sw, mx = sx / sw, my = sy / sw;
    float cxx = gxx - sw.g * mx.g * mx.g, cyy = gyy - sw.g * my.g * my.g, cxy = gxy - sw.g * mx.g * my.g;
    float cxv = gxv - sw.g * mx.g * m.g, cyv = gyv - sw.g * my.g * m.g;
    float det = cxx * cyy - cxy * cxy;
    vec2 grad = vec2(0.0);
    if (det > 1e-4 * sw.g * sw.g) grad = vec2(cyy * cxv - cxy * cyv, cxx * cyv - cxy * cxv) / det;
    float gr = (gmax - gmin) * float(X96_CM);
#if X96_R2
    // fit quality: share of the green variance the plane explains
    float vt = gvv - sw.g * m.g * m.g;
    float ve = grad.x * cxv + grad.y * cyv;
    grad *= clamp(ve / max(vt, 1e-12), 0.0, 1.0);
#endif
    // X96_236 (idea credit MSL): only frames GCam's rejection fully trusts get the plane fit; a partly rejected frame
    // adds the plain weighted mean at the true photosite positions (x96_fw / X96_FWMIN come from the rewritten main).
    if (x96_fw < float(X96_FWMIN)) grad = vec2(0.0);
    float g0 = clamp(m.g - float(X96_GLIN) * dot(grad, vec2(mx.g, my.g)), gmin, gmax);
    float r0 = clamp(m.r - float(X96_CLIN) * dot(grad, vec2(mx.r, my.r)), rbmin.x - gr, rbmax.x + gr);
    float b0 = clamp(m.b - float(X96_CLIN) * dot(grad, vec2(mx.b, my.b)), rbmin.y - gr, rbmax.y + gr);
    accum_intensities = vec3(r0, g0, b0) * sw;
    accum_weights = sw;
    return;
  }
  X96NatSampleNeighborhoodRBF(sampl_uv, covariance, accum_intensities, accum_weights);
}
#endif
