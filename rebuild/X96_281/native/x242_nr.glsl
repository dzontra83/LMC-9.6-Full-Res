// X96_242: GPU night denoise on GCam's final 8-bit RGB. Original code (Xenius). Four GLES 3.1 compute kernels, picked
// by X242_PASS. The image is processed in horizontal strips; every value is in 8-bit units (0..255).
//   1 LOWRES  : 4x4 block means of Y, U = B - Y, V = R - Y (Y = (77R + 150G + 29B) / 256) into the low-res plane.
//   2 ATROUS  : one edge-aware a-trous pass (3x3 [1 2 1], step X) on the low-res U, V: X96_212's chroma NR, in float.
//   3 LUMA    : luma of the strip (plus a 4-row halo) into an r32f image.
//   4 COMPOSE : luma non-local means (3x3 patches, 7x7 search, h per brightness from the measured noise) blended by
//               the luma strength; chroma = denoised low-res + cored per-pixel detail (X96_212), blended by the chroma
//               strength (deep-shadow ramp as X96_215); optional pale-magenta highlight fix (X96_212 flag 2). Luma of
//               the chroma step is kept exactly, as on the CPU.
precision highp float;
precision highp int;
layout(local_size_x = 16, local_size_y = 16) in;
#if X242_PASS == 1
uniform highp sampler2D src;              // strip RGBA8, full res
layout(rgba16f, binding = 0) writeonly uniform highp image2D lo;
uniform ivec2 lo_off;                     // low-res row of the strip's first block
uniform ivec2 lo_size;
void main() {
  ivec2 b = ivec2(gl_GlobalInvocationID.xy);
  if (b.x >= lo_size.x || b.y + lo_off.y >= lo_size.y) return;
  ivec2 ts = textureSize(src, 0);
  if (4 * b.y + 3 >= ts.y) return;
  vec3 s = vec3(0.0);
  for (int j = 0; j < 4; ++j) for (int i = 0; i < 4; ++i) {
    vec3 c = texelFetch(src, ivec2(4 * b.x + i, 4 * b.y + j), 0).rgb * 255.0;
    float y = floor((77.0 * c.r + 150.0 * c.g + 29.0 * c.b + 128.0) / 256.0);
    s += vec3(y, c.b - y, c.r - y);
  }
  imageStore(lo, b + lo_off, vec4(s / 16.0, 0.0));
}
#elif X242_PASS == 2
uniform highp sampler2D lsrc;             // low-res Y U V (nearest)
layout(rgba16f, binding = 0) writeonly uniform highp image2D ldst;
uniform int step_px;
uniform vec2 noise_yc;                     // noise floors of the low-res Y and |U| + |V| (median neighbour difference)
void main() {
  ivec2 p = ivec2(gl_GlobalInvocationID.xy);
  ivec2 sz = textureSize(lsrc, 0);
  if (p.x >= sz.x || p.y >= sz.y) return;
  vec4 c0 = texelFetch(lsrc, p, 0);
  float sY = clamp(max(3.0 * noise_yc.x, 1.5 + max(c0.x, 0.0) / 8.0), 0.0, 16.0);
  float sC = clamp(max(4.0 * noise_yc.y, 6.0 + 0.5 * (abs(c0.y) + abs(c0.z))), 8.0, 40.0);
  float ws = 0.0; vec2 a = vec2(0.0);
  for (int j = -1; j <= 1; ++j) for (int i = -1; i <= 1; ++i) {
    vec4 q = texelFetch(lsrc, clamp(p + ivec2(i, j) * step_px, ivec2(0), sz - 1), 0);
    float dy = abs(q.x - c0.x), dc = abs(q.y - c0.y) + abs(q.z - c0.z);
    if (dy >= sY || dc >= sC) continue;
    float w = float((2 - abs(i)) * (2 - abs(j))) * (sY - dy) * (sC - dc);
    ws += w; a += w * q.yz;
  }
  imageStore(ldst, p, vec4(c0.x, ws > 0.0 ? a / ws : c0.yz, 0.0));
}
#elif X242_PASS == 3
uniform highp sampler2D src;              // strip RGBA8 with halo rows
layout(r32f, binding = 0) writeonly uniform highp image2D ly;
void main() {
  ivec2 p = ivec2(gl_GlobalInvocationID.xy);
  ivec2 ts = textureSize(src, 0);
  if (p.x >= ts.x || p.y >= ts.y) return;
  vec3 c = texelFetch(src, p, 0).rgb * 255.0;
  imageStore(ly, p, vec4((77.0 * c.r + 150.0 * c.g + 29.0 * c.b) / 256.0, 0.0, 0.0, 0.0));
}
#elif X242_PASS == 4
uniform highp sampler2D src;              // strip RGBA8 with halo rows (nearest)
uniform highp sampler2D ylum;             // r32f luma of the same rows (nearest)
uniform highp sampler2D lden;             // low-res denoised Y U V (linear)
uniform highp sampler2D lorg;             // low-res original Y U V (linear)
layout(rgba8, binding = 0) writeonly uniform highp image2D dst;   // strip without halo
uniform ivec4 geo;                         // x: halo rows above, y: output rows, z: full-res y of the first output row, w: flags
uniform vec4 str;                          // x: luma strength 0..1, y: chroma strength 0..1, z: coring T, w: NLM h factor
uniform float sig[8];                      // luma noise sigma per 32-level brightness bin
uniform vec3 neut;                         // X96_244: x (B-Y)/Y, y (R-Y)/Y of the scene white point, z pull 0..1 (0 = off)
uniform vec3 wbc;                          // X96_248: x tile size px, z shift 0..1 (0 = off)
uniform highp sampler2D wbg;              // X96_248: smoothed cast per tile, ln(B/G) ln(R/G) (linear, centres at (i + 0.5) tile)
shared float tile[24 * 24];
float L(ivec2 q) { return tile[q.y * 24 + q.x]; }
void main() {
  ivec2 ts = textureSize(src, 0);
  ivec2 g0 = ivec2(gl_WorkGroupID.xy) * 16 - 4 + ivec2(0, geo.x), lid = ivec2(gl_LocalInvocationID.xy);   // strip texel coords
  for (int k = lid.y * 16 + lid.x; k < 576; k += 256) {
    ivec2 q = clamp(g0 + ivec2(k % 24, k / 24), ivec2(0), ts - 1);
    tile[k] = texelFetch(ylum, q, 0).x;
  }
  barrier();
  ivec2 o = ivec2(gl_GlobalInvocationID.xy);
  if (o.x >= ts.x || o.y >= geo.y) return;
  ivec2 p = o + ivec2(0, geo.x);              // texel in the strip textures
  ivec2 t = lid + 4;                          // same pixel in the tile
  vec3 c = texelFetch(src, p, 0).rgb * 255.0;
  float y = L(t), yn = y;
  if (str.x > 0.0) {
    float s = sig[clamp(int(y) >> 5, 0, 7)], h2 = max(str.w * str.w * s * s, 1e-4), off = 2.0 * s * s;
    float ws = 0.0, a = 0.0, wmax = 0.0;
    for (int j = -3; j <= 3; ++j) for (int i = -3; i <= 3; ++i) {
      if (i == 0 && j == 0) continue;
      ivec2 q = t + ivec2(i, j);
      float d = 0.0;
      for (int v = -1; v <= 1; ++v) for (int u = -1; u <= 1; ++u) { float e = L(t + ivec2(u, v)) - L(q + ivec2(u, v)); d += e * e; }
      float w = exp(-max(d / 9.0 - off, 0.0) / h2);
      ws += w; a += w * L(q); wmax = max(wmax, w);
    }
    wmax = max(wmax, 1e-3);
    // X96_256: half strength on bright areas (luma 96 -> 192), where faint marks are about as strong as the noise and the
    //   NLM wiped them (owner vs RawR, 08:11); shadows and mid-tones unchanged. Flag 16 (off: x96_nrbright256_off.txt).
    float kb = (geo.w & 16) != 0 ? 1.0 - 0.5 * smoothstep(96.0, 192.0, y) : 1.0;
    yn = y + str.x * kb * ((a + wmax * y) / (ws + wmax) - y);
  }
  // chroma (X96_212 step 3): low-res centre of cell k sits at full-res pixel 4k + 1.5
  vec2 lsz = vec2(textureSize(lden, 0));
  vec2 uv = (vec2(o.x, o.y + geo.z) + 0.5) / 4.0 / lsz;
  vec2 dn = texture(lden, uv).yz, bs = texture(lorg, uv).yz;
  float yc = (77.0 * c.r + 150.0 * c.g + 29.0 * c.b) / 256.0;
  vec2 uv0 = vec2(c.b - yc, c.r - yc), e = uv0 - bs;
  float T = str.z;
  vec2 k = abs(e), gn = (T > 0.0) ? k * k / (k * k + T * T) : vec2(1.0);
  vec2 nuv = dn + e * gn;
  float sp = str.y;
  if ((geo.w & 8) != 0) {                     // X96_215 deep shadows
    float ds = yc <= 24.0 ? 1.0 : yc >= 64.0 ? 0.0 : (64.0 - yc) / 40.0;
    sp = max(sp, ds);
    if (yc < 12.0) nuv *= yc / 12.0;
  }
  vec2 d = (nuv - uv0) * sp;                  // dU, dV
  if (neut.z > 0.0) {                         // X96_244: dark near-neutral areas (hue close to the scene's warm white
    vec2 f = uv0 + d;                         //   point) pulled towards grey, fading out from luma 30 to 90.
    // X96_246: the gate reads the denoised low-res planes (smooth over ~100 px), not the pixel itself: a per-pixel
    //   gate left orange and grey patches side by side on gently graded walls (owner 19:24 / 19:26).
    vec3 lw = texture(lden, uv).xyz;
    float yl = max(lw.x, 0.0), w = clamp((90.0 - yl) / 60.0, 0.0, 1.0);
    float dist = abs(lw.y - yl * neut.x) + abs(lw.z - yl * neut.y), tol = 2.0 + 0.1 * yl;   // denoised: tighter
    float near = clamp(1.0 - (dist - tol) / tol, 0.0, 1.0);          // coloured areas (beyond 2 tol) untouched
    d = f * (1.0 - neut.z * w * near) - uv0;
  }
  float dY = yn - y;
  vec3 r = vec3(c.r + d.y + dY, c.g + dY - (77.0 * d.y + 29.0 * d.x) / 150.0, c.b + d.x + dY);
  if (wbc.z > 0.0) {                          // X96_248: white balance moved part of the way from GCam's choice to neutral,
    // locally: the cast of the low-saturation areas measured per tile (CPU, x248_grid) and interpolated here; gains that
    // make that cast grey, raised to wbc.z, luma restored. Deep shadows (luma < 4, ramp to 10; X96_249: was 6 to 14) and
    // highlights (fade from 200 to 250) keep GCam's balance: 247 turned already-neutral near-black purple (owner 20:07-20:09).
    vec2 cst = texture(wbg, (vec2(o.x, o.y + geo.z) + 0.5) / wbc.x / vec2(textureSize(wbg, 0))).xy;
    vec3 g = exp(-wbc.z * vec3(cst.y, 0.0, cst.x));
    vec3 rc = clamp(r, 0.0, 255.0);
    float y0 = dot(rc, vec3(77.0, 150.0, 29.0)) / 256.0;
    vec3 r2 = rc * g; float y1 = dot(r2, vec3(77.0, 150.0, 29.0)) / 256.0;
    if (y1 > 0.0) r2 *= y0 / y1;
    float mx = max(r2.r, max(r2.g, r2.b));
    if (mx > 255.0) r2 = mix(vec3(y0), r2, (255.0 - y0) / max(mx - y0, 1e-3));   // in gamut: desaturate, don't clip
    r = mix(rc, r2, clamp((250.0 - y0) / 50.0, 0.0, 1.0) * clamp((y0 - 4.0) / 6.0, 0.0, 1.0));
  }
  r = clamp(floor(r + 0.5), 0.0, 255.0);
  if ((geo.w & 2) != 0 && r.g >= 200.0 && r.g < r.r && r.g < r.b) {   // X96_212 pale magenta clipped highlight
    float m = min(r.r, r.b), tt = m - r.g, rb = abs(r.r - r.b);
    if (tt <= 64.0 && rb < 16.0) {
      float wg = r.g >= 232.0 ? 1.0 : (r.g - 200.0) / 32.0;
      if (rb > 4.0) wg *= (16.0 - rb) / 12.0;
      r.g = min(255.0, r.g + floor(tt * wg + 0.5));
    }
  }
  imageStore(dst, o, vec4(r / 255.0, 1.0));
}
#endif
