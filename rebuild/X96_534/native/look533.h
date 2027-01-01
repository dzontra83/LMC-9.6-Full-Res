/* X96_534 (own code; X96_533 had five of them): what the seven sliders do to a colour, on the finished picture as it is seen (sRGB, 0 to 1). The same steps are in X96Look533.java twice more: FS for the viewfinder and edit() for the still between two lenses.
 * test/colour534.py holds all three against each other.
 *  WB          warmer: red up to 10 % up, blue 20 % down; colder: red 12 % down, blue 22 % up (together about from 2900 to 4000 K); green stays. It fades out from three quarters of white on, a lamp stays white, and no colour runs over
 *  tint        red and blue up to 5 % up and green 8 % down (to green: the other way round); it fades out in the last tenth under white, a lamp stays white
 *  exposure    in linear light x -> G x / (1 + (G - 1) x), G from 1/4 to 4: two stops in the dark, white stays white, nothing burns
 *  shadows     black 2.2 times as bright, or 0.4 times; nothing at white: 1 + a (1 - v)^4
 *  contrast    up: an S through 0.42, 1.74 times as steep there at most; down: flatter there, black and white stay
 *              all three by one factor for a pixel, the smaller of those for its brightness and for its strongest colour: the tone of a colour stays, and nothing runs over white
 *  saturation  up to 1.8 times, or grey; never so far that a colour would be cut off; in nearly black places less, there is only noise
 *  vibrance    the same for pale colours only */
#ifndef LOOK533_H
#define LOOK533_H
#define STEPS533 1024
#define P533 .42f
typedef struct { float r[STEPS533 + 2], tint, sat, vib, wb; int tone; } look533;

static inline float lg533(float x) { union { float f; int i; } u = {x}; int e = (u.i >> 23) - 127; u.i = (u.i & 0x7fffff) | 0x3f800000; if (u.f > 1.41421356f) { u.f *= .5f; e++; } float z = (u.f - 1) / (u.f + 1), q = z * z; return e + 2.88539008f * z * (1 + q * (.33333333f + q * (.2f + q * (.14285714f + q * .11111111f)))); }
static inline float ex533(float x) { if (x < -126) return 0; int i = (int)x; if (i > x) i--; float f = (x - i) * .69314718f, s = 1, t = 1; for (int k = 1; k < 9; k++) { t *= f / k; s += t; } union { int i; float f; } u = {(i + 127) << 23}; return s * u.f; }
static inline float pw533(float x, float g) { return x > 0 ? ex533(g * lg533(x)) : 0; }
/** what v becomes; s, k, e: shadows, contrast, exposure, -1 to 1 */
static inline float tone533(float v, float s, float k, float e) {
    if (e != 0) { const float G = ex533(2 * e), x = pw533(v, 2.2f); v = pw533(G * x / (1 + (G - 1) * x), 1 / 2.2f); }
    float w = 1 - v; w *= w; v *= 1 + (s > 0 ? 1.2f : .6f) * s * w * w;
    if (k > 0) { float g = ex533(.8f * k); return v < P533 ? P533 * pw533(v / P533, g) : 1 - (1 - P533) * pw533((1 - v) / (1 - P533), g); }
    return v + k * 1.52f * v * (1 - v) * (v - P533);
}
/** the seven as they stand on the sliders, in half steps, -20 to 20 */
static void start533(look533 *l, int contrast, int shadows, int sat, int vib, int tint, int expo, int wb) {
    const float s = shadows * .05f, k = contrast * .05f, e = expo * .05f; l->wb = wb * .05f; l->tint = tint * .05f; l->sat = sat * .05f; l->vib = vib * .05f; l->tone = shadows != 0 || contrast != 0 || expo != 0;
    for (int i = 1; i <= STEPS533; i++) { float v = (float)i / STEPS533; l->r[i] = tone533(v, s, k, e) / v; } l->r[0] = l->r[1]; l->r[STEPS533 + 1] = l->r[STEPS533];
}
static inline float lo533(float a, float b) { return a < b ? a : b; }
static inline float hi533(float a, float b) { return a > b ? a : b; }
enum { BLOCK533 = 64 };
/** n pixels (at most BLOCK533), red, green, blue apart, in place */
static inline void block533(const look533 *l, float *restrict r, float *restrict g, float *restrict b, int n) {
    if (l->wb != 0) { const float t = l->wb, u = t > 0 ? .10f * t : .12f * t, v = t > 0 ? -.20f * t : -.22f * t; for (int i = 0; i < n; i++) {        /* a colour that goes up goes softly */
        const float w = lo533(4 - 4 * (.299f * r[i] + .587f * g[i] + .114f * b[i]), 1), a = u > 0 ? lo533(w, 4 - 4 * r[i]) : w, c = v > 0 ? lo533(w, 4 - 4 * b[i]) : w; r[i] *= 1 + u * a; b[i] *= 1 + v * c; } }
    if (l->tint != 0) { const float t = l->tint; for (int i = 0; i < n; i++) {
        float w = (1 - lo533(r[i], lo533(g[i], b[i]))) * 10 * t; w = t > 0 ? lo533(w, t) : hi533(w, t); r[i] = lo533(r[i] * (1 + .05f * w), 1); g[i] = lo533(g[i] * (1 - .08f * w), 1); b[i] = lo533(b[i] * (1 + .05f * w), 1); } }
    if (l->tone) {
        float y[BLOCK533], m[BLOCK533], f[BLOCK533]; for (int i = 0; i < n; i++) { y[i] = (.299f * r[i] + .587f * g[i] + .114f * b[i]) * STEPS533; m[i] = hi533(r[i], hi533(g[i], b[i])) * STEPS533; }
        for (int i = 0; i < n; i++) { const int a = (int)y[i], c = (int)m[i]; const float u = l->r[a] + (l->r[a + 1] - l->r[a]) * (y[i] - a), v = l->r[c] + (l->r[c + 1] - l->r[c]) * (m[i] - c); f[i] = u < v ? u : v; }
        for (int i = 0; i < n; i++) { r[i] *= f[i]; g[i] *= f[i]; b[i] *= f[i]; }
    }
    if (l->sat != 0 || l->vib != 0) { const float s = l->sat * (l->sat > 0 ? .8f : 1), v = l->vib * (l->vib > 0 ? .9f : .72f); for (int i = 0; i < n; i++) {
        const float y = .299f * r[i] + .587f * g[i] + .114f * b[i], m = hi533(r[i], hi533(g[i], b[i])), q = lo533(r[i], lo533(g[i], b[i])), p = 1 - (m - q) / hi533(m, .001f); float a = s + v * p * p;
        float up = a * lo533(y * (1 / .06f), 1), h = hi533((m - y) / hi533(1 - y, .0001f), (y - q) / hi533(y, .0001f)), most = 1 / hi533(h, .0001f) - 1; most = hi533(most, 0); up = lo533(up, most); a = a > 0 ? up : hi533(a, -1);
        r[i] += (r[i] - y) * a; g[i] += (g[i] - y) * a; b[i] += (b[i] - y) * a; } }
}
/** n pixels of a picture with red, green, blue side by side */
static void row533(const look533 *l, unsigned char *restrict p, int n) {
    float r[BLOCK533], g[BLOCK533], b[BLOCK533];
    for (int x = 0; x < n; x += BLOCK533, p += 3 * BLOCK533) {
        const int k = n - x < BLOCK533 ? n - x : BLOCK533; for (int i = 0; i < k; i++) { r[i] = p[3 * i] * (1 / 255.f); g[i] = p[3 * i + 1] * (1 / 255.f); b[i] = p[3 * i + 2] * (1 / 255.f); }
        block533(l, r, g, b, k);
        for (int i = 0; i < k; i++) { p[3 * i] = (unsigned char)(int)(lo533(hi533(r[i], 0), 1) * 255 + .5f); p[3 * i + 1] = (unsigned char)(int)(lo533(hi533(g[i], 0), 1) * 255 + .5f); p[3 * i + 2] = (unsigned char)(int)(lo533(hi533(b[i], 0), 1) * 255 + .5f); }
    }
}
#endif
