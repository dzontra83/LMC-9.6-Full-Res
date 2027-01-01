/* X96_520 (own code): the 85 mm outdoors by day, in place of our shadow curve of 154. No libc, no imports. Class X96Tone520.
 * Since 503 GCam plans the shadows of a daylight photo 20 of 255 lighter. On the 85 mm 154 made them lighter once more (the 35 mm has not had it since 306), and GCam draws a bright scene with sky and trees closer together on this
 * lens anyway: shadows 14 to 19 levels lighter and whites 14 darker than the 35 mm had the same things in the same minute. Now
 *   - a dark scene (much of it in the dark) keeps 154: the class calls it as before;
 *   - a bright one gets the contrast of the 35 mm instead: measured on two pairs of photos (30 Dec, 13:10 to 13:11), KNOTS;
 *   - in between a mixture; and with haze in the picture (519 takes it off later, as approved) it stays as it was. */
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned u32; typedef long long i64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Tone520_##n
#define ONE 65535.f                                                            /* linear light: 0 black, ONE white */
#define FINE 4                                                                 /* the tables are by brightness / FINE */
#define STEPS (65536 / FINE)
#define BINS 1024                                                              /* the count: brightness / 64 */
#define PLAIN _Pragma("clang loop vectorize(disable) interleave(disable)")
#define OFFSET 3590                                                            /* sRGB is nearly (level + 14.025) ^ 2.4: so a factor in light is a factor here, in 256ths of a level */
#define SHADE 80.f                                                             /* darker than this counts as dark, the more the darker */
#define BRIGHT .190f                                                           /* so much of the picture in the dark, and less: a bright scene, all of it (the four flat photos: .14 to .18) */
#define DARK .245f                                                             /* so much and more: a dark one, 154 as before (the two good ones: .26 and .34) */
#define CLEAR 22.f                                                             /* the darkest places, before 154: from here on 519 begins to take haze off (30 of 255 after 154) .. */
#define HAZY 41.f                                                              /* .. and here it does all of it (52) */

static const float KNOTS[][2] = {{0, 0}, {15, 12.7f}, {30, 25.8f}, {57, 49.5f}, {80, 72}, {96, 88.5f}, {125, 121.5f}, {150, 150.5f}, {182, 188.5f}, {191, 197.5f}, {210, 214.5f}, {230, 232.5f}, {255, 255}};       /* level of the 85 mm without 154 -> level of the 35 mm */
#define KN (int)(sizeof KNOTS / sizeof *KNOTS)

static struct { u8 *p; int w, h, ys, mid; float shade, black, much; int seen[2]; } H;
static u16 lin[256], by[STEPS], wide[STEPS], up[256]; static float slope[KN]; static u32 count[2][BINS + 1]; static int ready;

static inline float root(float v) { return __builtin_sqrtf(v); }
/** v ^ (1 / 2.4) = v ^ (5 / 12), v 0 to 1 */
static float p12(float v) { if (!(v > 0)) return 0; float c = root(root(v)), r = c; for (int i = 0; i < 40; i++) c -= (c * c * c - r) / (3 * c * c + 1e-12f); float q = c * c; return q * q * c; }
static float unsrgb(int i) { float x = i / 255.f; if (x <= .04045f) return x / 12.92f; x = (x + .055f) / 1.055f; float r = root(x), t = x * x, f = r; for (int k = 0; k < 40; k++) { float f4 = f * f * f * f; f -= (f4 * f - x) / (5 * f4 + 1e-12f); } return t * f * f; }
/** light 0 to 1 -> level 0 to 255 */
static float level(float v) { return (v > .0031308f ? 1.055f * p12(v) - .055f : 12.92f * v) * 255; }
static inline float soft(float x) { x = x < 0 ? 0 : x > 1 ? 1 : x; return x * x * (3 - 2 * x); }

static inline u32 light(const u8 *q) { return (19595u * lin[q[0]] + 38470u * lin[q[1]] + 7471u * lin[q[2]]) >> 16; }

/** the slopes in the knots, so that nothing overshoots between them (Fritsch and Butland), and the curve */
static void knots(void) {
    float h[KN], d[KN]; PLAIN for (int i = 0; i + 1 < KN; i++) { h[i] = KNOTS[i + 1][0] - KNOTS[i][0]; d[i] = (KNOTS[i + 1][1] - KNOTS[i][1]) / h[i]; }
    slope[0] = d[0]; slope[KN - 1] = d[KN - 2]; PLAIN for (int i = 1; i + 1 < KN; i++) { const float a = 2 * h[i] + h[i - 1], b = h[i] + 2 * h[i - 1]; slope[i] = (a + b) / (a / d[i - 1] + b / d[i]); }
}
static float curve(float y) {
    int i = 0; while (i < KN - 2 && y >= KNOTS[i + 1][0]) i++;
    const float h = KNOTS[i + 1][0] - KNOTS[i][0], t = (y - KNOTS[i][0]) / h, t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * KNOTS[i][1] + (t3 - 2 * t2 + t) * h * slope[i] + (3 * t2 - 2 * t3) * KNOTS[i + 1][1] + (t3 - t2) * h * slope[i + 1];
}

/** how light it is: every fourth place both ways, 2 x 2 pixels each, so that grain does not pass for black */
static int look(int half) {
    const int y0 = half ? H.mid : 0, y1 = half ? H.h : H.mid; u32 *n = count[half]; int all = 0;
    for (int y = (y0 + 3) & ~3; y + 1 < y1; y += 4) { const u8 *a = H.p + (i64)y * H.ys, *b = a + H.ys; for (int x = 0; x + 1 < H.w; x += 4, all++) { const u32 v = light(a + 3 * x) + light(a + 3 * x + 3) + light(b + 3 * x) + light(b + 3 * x + 3); n[v >> 8]++; } }
    return all;
}
/** the light at which a share of the places is darker (519) */
static float share(float q, float all) { float s = 0, t = q * all; for (int i = 0; i < BINS; i++) { const float n = count[0][i] + count[1][i]; if (s + n >= t && n > 0) return (i + (t - s) / n) * 64 / ONE; s += n; } return 1; }
/** day: how much of 503 this photo had, 0 to 100; haze: 1 when 519 takes haze off -> how much of the new curve, in 1000ths; 0: 154 as before */
static int decide(int day, int haze) {
    const float all = (float)H.seen[0] + H.seen[1]; float d = 0, b = 0; if (all < 1000 || day <= 0) return 0;
    for (int i = 0; i < BINS; i++) { const float y = level((i + .5f) * 64 / ONE); if (y >= SHADE) break; d += (count[0][i] + count[1][i]) * (1 - y / SHADE); }
    for (int i = 0; i < 20; i++) b += share(.001f * (.1f + 1.8f * i / 19), all);
    H.shade = d /= all; H.black = b = level(b / 20); float s = soft((DARK - d) / (DARK - BRIGHT)) * .01f * (day > 100 ? 100 : day); if (haze) s *= 1 - soft((b - CLEAR) / (HAZY - CLEAR));
    if (s < .04f) s = 0; H.much = s; if (s == 0) return 0;
    PLAIN for (int m = 0; m < 256; m++) up[m] = (u16)(4096.5f + (m < 192 ? (1 - s) * (192 - m) * (192 - m) / 22.5f : 0));          /* what is left of 154: its gain by the brightest of the three colours */
    PLAIN for (int i = 0; i < STEPS; i++) {
        const float y = level((i + .5f) * FINE / ONE), t = y + s * (curve(y) - y), y2 = y + 1, t2 = y2 + s * (curve(y2) - y2), m = y < 192 ? y : 192, g = 1 + (1 - s) * (192 - m) * (192 - m) / 92160;
        float w = (t2 - t) * g; by[i] = (u16)((t + 14.025f) / (y + 14.025f) * 32768 + .5f); w = w < 1 ? 1 : w > 3 ? 3 : w; wide[i] = (u16)(w * 256 + .5f);                                  /* wide: by how much two neighbouring levels are apart afterwards */
    }
    return (int)(s * 1000 + .5f);
}
static int work(int half) {
    const int y0 = half ? H.mid : 0, y1 = half ? H.h : H.mid, w = H.w;
    for (int y = y0; y < y1; y++) {
        u8 *q = H.p + (i64)y * H.ys; u32 d = y * 37345u;
        for (int x = 0; x < w; x++, q += 3, d += 49471u) {
            const u32 i = light(q) / FINE, k = by[i], m = q[0] > q[1] ? q[0] : q[1], g = up[m > q[2] ? m : q[2]]; const int u = (int)((((i64)(int)(d & 0xffff) - 32768) * wide[i]) >> 16);   /* a level is a step: the space between two of them is filled evenly, the same for all three colours */
            for (int c = 0; c < 3; c++) { int o = (int)((((q[c] * g) >> 4) + OFFSET) * k + 16384 >> 15) - OFFSET; o = (o + u + 128) >> 8; q[c] = (u8)(o < 0 ? 0 : o > 255 ? 255 : o); }
        }
    }
    return 1;
}

/** a new picture: q first pixel; steps to the next pixel, row and colour. -> 0 known, the steps can follow; 1 not known */
JNI(int, start)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs) {
    (void)env; (void)cls; H.p = 0; if (!q || w < 256 || h < 256 || w > 16384 || h > 16384 || xs != 3 || cs != 1 || ys < 3 * w || ys > 65536) return 1;
    if (!ready) { for (int i = 0; i < 256; i++) lin[i] = (u16)(unsrgb(i) * ONE + .5f); knots(); ready = 1; }
    for (int s = 0; s < 2; s++) { H.seen[s] = 0; for (int i = 0; i <= BINS; i++) count[s][i] = 0; }
    H.w = w; H.h = h; H.ys = ys; H.mid = h / 2 & ~3; H.shade = H.black = H.much = 0; H.p = (u8 *)q; return 0;
}
/** 0 look, 2 work: both halves, at the same time if you like; anything else: done with this picture */
JNI(int, step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; half &= 1; if (!H.p) return 0;
    if (k == 0) return H.seen[half] = look(half);
    if (k == 2) return H.much > 0 ? work(half) : 0;
    H.p = 0; return 0;
}
/** once, between look and work */
JNI(int, decide)(void *env, void *cls, int day, int haze) { (void)env; (void)cls; return H.p ? decide(day, haze) : 0; }
/** for the log: 0 how much lies in the dark, in 1000ths; else the level of the darkest places */
JNI(int, said)(void *env, void *cls, int i) { (void)env; (void)cls; return (int)((i ? H.black : H.shade * 1000) + .5f); }
