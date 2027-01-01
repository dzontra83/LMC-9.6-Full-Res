/* X96_519 (own code): light that is spread by the lens and lies over the whole picture, outdoors by day. No libc, no imports. Class X96Haze519.
 * Such light lifts everything by the same amount, also what should be black. So the darkest tenth of a percent of the finished picture tells how much of it there is, and that much is taken off again, in linear light:
 *     new = (old - much) / (1 - much), with a soft end at black, for the brightness of a pixel; its three colours keep their proportion.
 * A photo with real black in it stays bit for bit as it is, and so does one without anything dark (fog, a white wall, only sky): there the darkest places do not tell. */
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned u32; typedef long long i64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Haze519_##n
#define ONE 65535.f                                                            /* linear light: 0 black, ONE white */
#define FINE 4                                                                 /* the tables are by brightness / FINE */
#define STEPS (65536 / FINE)
#define BINS 1024                                                              /* the count: brightness / 64 */
#define OFFSET 3590                                                            /* sRGB is nearly (level + 14.025) ^ 2.4: so a factor in light is a factor here, in 256ths of a level */
#define LOW 6230                                                               /* 24.335: under it sRGB is a straight line */

/* The darkest places end at KEEP (17 of 255). It begins when they are lighter than FROM (30 of 255), the whole of it from FULL (52 of 255) on; never more than MOST, and not more than MIDDLE of the picture's middle brightness
 * (asphalt, a grey wall: flat, but no haze); where they are lighter than GONE (91 of 255) less and less, nothing from twice that light on */
#define KEEP .0050f
#define FROM .0130f
#define FULL .0345f
#define MOST .0480f
#define MIDDLE .19f
#define GONE .1050f

static struct { u8 *p; int w, h, ys, mid; float dark, much; int seen[2]; } H;
static u16 lin[256], by[STEPS], wide[STEPS], low[LOW / 16 + 1]; static u32 count[2][BINS + 1]; static int ready;

static inline float root(float v) { return __builtin_sqrtf(v); }
/** v ^ (1 / 2.4) = v ^ (5 / 12), v 0 to 1 */
static float p12(float v) { if (!(v > 0)) return 0; float c = v, r = root(root(v)); for (int i = 0; i < 40; i++) c -= (c * c * c - r) / (3 * c * c + 1e-12f); float q = c; /* v^(1/12) */ float q2 = q * q; return q2 * q2 * q; }
static float unsrgb(int i) { float x = i / 255.f; if (x <= .04045f) return x / 12.92f; x = (x + .055f) / 1.055f; float r = root(x), t = x * x; /* x^2.4 = x^2 * x^.4 ; x^.4 = (x^.2)^2 */ float f = r; for (int k = 0; k < 40; k++) { float f4 = f * f * f * f; f -= (f4 * f - x) / (5 * f4 + 1e-12f); } return t * f * f; }

static inline u32 light(const u8 *q) { return (19595u * lin[q[0]] + 38470u * lin[q[1]] + 7471u * lin[q[2]]) >> 16; }

/** brightness after: y 0 to 1 */
static inline float after(float y, float r) {
    const float s = r < KEEP ? r : KEEP, a = r - s, b = r + s, e = 1 - r;       /* the soft end: from r - s to r + s */
    return y <= a ? 0 : y < b ? (y - a) * (y - a) / (4 * s * e) : (y - r) / e;
}

/** the darkest: every fourth place both ways, 2 x 2 pixels each, so that grain does not pass for black */
static int look(int half) {
    const int y0 = half ? H.mid : 0, y1 = half ? H.h : H.mid; u32 *n = count[half]; int all = 0;
    for (int y = (y0 + 3) & ~3; y + 1 < y1; y += 4) { const u8 *a = H.p + (i64)y * H.ys, *b = a + H.ys; for (int x = 0; x + 1 < H.w; x += 4, all++) { const u32 v = light(a + 3 * x) + light(a + 3 * x + 3) + light(b + 3 * x) + light(b + 3 * x + 3); n[v >> 8]++; } }
    return all;
}
/** the light at which a share of the places is darker */
static float share(float q, float all) { float s = 0, t = q * all; for (int i = 0; i < BINS; i++) { const float n = count[0][i] + count[1][i]; if (s + n >= t && n > 0) return (i + (t - s) / n) * 64 / ONE; s += n; } return 1; }
/** -> much, in 10000ths of white; 0: the picture stays */
static int decide(void) {
    const float all = (float)H.seen[0] + H.seen[1]; float d = 0; if (all < 1000) return 0;
    for (int i = 0; i < 20; i++) d += share(.001f * (.1f + 1.8f * i / 19), all); d /= 20;                                  /* as GCam's own haze step does it: the mean of 20 shares from 0.01 to 0.19 % */
    H.dark = d; float g = (d - FROM) / (FULL - FROM); g = g < 0 ? 0 : g > 1 ? 1 : g; g *= g * (3 - 2 * g); float r = d - KEEP, m = MIDDLE * share(.5f, all); if (r > MOST) r = MOST; if (r > m) r = m;
    float z = (2 * GONE - d) / GONE; z = z < 0 ? 0 : z > 1 ? 1 : z; r *= g * z; if (r < .0010f) r = 0; H.much = r; if (r == 0) return 0;
    for (int i = 0; i < STEPS; i++) {
        const float y = (i + .5f) * FINE / ONE, f = after(y, r), k = p12(f / y), v = p12(y), y2 = y * 1.02f, k2 = p12(after(y2, r) / y2), v2 = p12(y2);
        float s = (k2 * v2 - k * v) / (v2 - v); s = s < 1 ? 1 : s > 3 ? 3 : s;                                              /* by how much two neighbouring levels are apart afterwards */
        by[i] = (u16)(k * 65535 + .5f); wide[i] = (u16)(s * 256 + .5f);
    }
    return (int)(r * 10000 + .5f);
}
static int work(int half) {
    const int y0 = half ? H.mid : 0, y1 = half ? H.h : H.mid, w = H.w; int n = 0;
    for (int y = y0; y < y1; y++) {
        u8 *q = H.p + (i64)y * H.ys; u32 d = y * 37345u;
        for (int x = 0; x < w; x++, q += 3, d += 49471u) {
            const u32 i = light(q) / FINE, k = by[i]; const int u = (int)((((i64)(int)(d & 0xffff) - 32768) * wide[i]) >> 16);   /* a level is a step: the space between two of them is filled evenly, the same for all three colours */
            int all = 0;
            for (int c = 0; c < 3; c++) {
                const int v = (int)(((q[c] * 256u + OFFSET) * (unsigned long)k + 32768) >> 16); int o = v < LOW ? low[v >> 4] : v - OFFSET; o = (o + u + 128) >> 8; o = o < 0 ? 0 : o > 255 ? 255 : o; all |= o ^ q[c]; q[c] = (u8)o;
            }
            n += all != 0;
        }
    }
    return n;
}

/** a new picture: q first pixel; steps to the next pixel, row and colour. -> 0 known, the steps can follow; 1 not known */
JNI(int, start)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs) {
    (void)env; (void)cls; H.p = 0; if (!q || w < 256 || h < 256 || w > 16384 || h > 16384 || xs != 3 || cs != 1 || ys < 3 * w || ys > 65536) return 1;
    if (!ready) {
        for (int i = 0; i < 256; i++) lin[i] = (u16)(unsrgb(i) * ONE + .5f);
        for (int i = 0; i <= LOW / 16; i++) { const float x = (i + .5f) / 16 / 269.025f, r = root(x); float f = r; for (int k = 0; k < 40; k++) { float f4 = f * f * f * f; f -= (f4 * f - x) / (5 * f4 + 1e-12f); } low[i] = (u16)(x * x * f * f * 12.92f * 255 * 256 + .5f); }
        ready = 1;
    }
    for (int s = 0; s < 2; s++) { H.seen[s] = 0; for (int i = 0; i <= BINS; i++) count[s][i] = 0; }
    H.w = w; H.h = h; H.ys = ys; H.mid = h / 2 & ~3; H.dark = H.much = 0; H.p = (u8 *)q; return 0;
}
/** 0 look, 2 work: both halves, at the same time if you like; 1 decide: once, between the two (-> 0: the picture stays); anything else: done with this picture */
JNI(int, step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; half &= 1; if (!H.p) return 0;
    if (k == 0) return H.seen[half] = look(half);
    if (k == 1) return decide();
    if (k == 2) return H.much > 0 ? work(half) : 0;
    H.p = 0; return 0;
}
/** for the log, how light the darkest places are: 0 as a level, 0 to 255; else in 100000ths of white */
JNI(int, said)(void *env, void *cls, int i) { (void)env; (void)cls; const float d = H.dark; return i ? (int)(d * 100000 + .5f) : (int)((d > .0031308f ? 1.055f * p12(d) - .055f : 12.92f * d) * 255 + .5f); }
