/* X96_497 (own code): the 14 mm picture, GCam's final RGB, in place.
 * 1. Colour edges out. The lens draws red up to 4 px (50 MP) further out than green, blue up to 3 px: green rims on one side of a branch, purple ones on the other. Two things decide how to take that out:
 *    - How far it goes depends on the light (daylight about 3 px in the corners, lamps 1) -> measured in every photo: measure() and fit().
 *    - The finest detail is NOT shifted: GCam takes it from green for all three colours, only what is coarser than about 3 px really comes from red and blue. Moving whole colours would put new colour noise into
 *      the fine detail -> only the coarse part moves: new red = red + S(from further out) - S(here), S = red - green + smoothed green. shift()
 * 2. The lens correction of X96_445 (vivo's factory calibration), with 4 x 4 pixels for each new one (cubic) instead of 2 x 2: fine detail keeps 90 to 95 % of its contrast instead of 74 to 84 %. correct()
 * Each step runs in two halves at the same time (0: from the top to the middle, 1: from the bottom to the middle). Rows are read before they are written; what the halves need of each other is kept aside before. */
typedef unsigned char u8; typedef signed char s8; typedef short s16; typedef unsigned short u16; typedef int s32; typedef unsigned int u32; typedef long i64;
#ifdef __aarch64__
#include <arm_neon.h>
#endif
#define HW 4096                                                                                     /* "half" picture: 4096 wide; a 50 MP photo at half size, a 12 MP photo as it is */
#define PAD 16
#define ROWB (3 * 8192 + 64)
#define KN 10

static struct { u8 *p; int w, h, ys, z, hh, mid; float fx, fy, cx, cy; float a[2], b[2]; int spots, used[2]; } U;     /* z: pixels per pixel of the half picture; a, b: the two numbers of the shift, red and blue */
static union {
    struct { u16 q[3][74][2048]; float t[3][74 * 80], p[74 * 80], s[74 * 80]; } m;                    /* measure */
    struct { u16 raw[16][3][HW]; s16 s[16][2][HW + 2 * PAD], d[4][2][HW + 2]; } c;                      /* shift */
    struct { u8 ring[8][ROWB], line[ROWB]; const u8 *row[6144 + 8]; } g;                                  /* correct */
} work[2];
static union { u16 half[20][3][HW]; u8 full[17][ROWB]; } keep;                                          /* rows round the middle, both halves need them */
typedef struct { float r, d[2], w[2]; } spot;                                                           /* distance from the centre (1 = half the width), shift outwards of red and blue in px of a photo 8192 wide, how sure */
static spot spots[2][800]; static int nspots[2];

/* red and blue by daylight, px of a photo 8192 wide, at these distances; from six photos (24 and 26 Dec) */
static const float AT[KN] = {0, .12f, .25f, .38f, .5f, .62f, .74f, .86f, .98f, 1.1f};
static const float SHIFT[2][KN] = {{0, .54f, .72f, .77f, .95f, 1.36f, 2.12f, 2.79f, 2.88f, 2.49f}, {0, -.26f, .14f, .98f, 1.57f, 1.67f, 1.51f, 1.42f, 1.91f, 2.70f}};
static float table(int k, float r) { int i = 1; while (i < KN - 1 && r > AT[i]) i++; float t = (r - AT[i - 1]) / (AT[i] - AT[i - 1]); if (t > 1) t = 1; return SHIFT[k][i - 1] + t * (SHIFT[k][i] - SHIFT[k][i - 1]); }

static inline void copy(u8 *d, const u8 *s, int n) {
    int i = 0;
#ifdef __aarch64__
    for (; i + 64 <= n; i += 64) vst1q_u8_x4(d + i, vld1q_u8_x4(s + i));
#endif
    for (; i < n; i++) d[i] = s[i];
}

/** -> 0 or why not */
static int setup(u8 *p, int w, int h, int xs, int ys, int cs) {
    if (!p || (w != 8192 && w != 4096) || h < 1024 || h > w * 3 / 4 || (h & 3) || xs != 3 || cs != 1 || ys < 3 * w || ys > 32768) return -1;
    float s = w / 4096.f; U.p = p; U.w = w; U.h = h; U.ys = ys; U.z = w / HW; U.hh = h / U.z; U.fx = 1698.182744f * s; U.fy = 1696.500137f * s; U.cx = 2042.360233f * s; U.cy = 1548.313918f * s - (w * 3 / 4 - h) * .5f;
    U.mid = (int)U.cy; if (U.mid < 64 || U.mid > h - 64) return -2;
    U.a[0] = U.a[1] = U.b[0] = U.b[1] = 0; U.spots = U.used[0] = U.used[1] = 0; nspots[0] = nspots[1] = 0; return 0;
}

/* ---- 1a. how far red and blue are off in this photo ----
 * A quarter picture (2048 wide), tiles of 48 x 48. Red in a tile = m times green, moved outwards by d: red = m green - m d (slope of green outwards); least squares give m and d and how sure d is.
 * Only detail of about 6 to 16 px (50 MP) is looked at: what is finer does not show the shift. */
#define T 48
#define M 13                                                                                         /* what the filters need round a tile */
#define R 74
#define S 80

/** one row of the quarter picture: 4 x 2 pixels (50 MP) or 2 x 2 -> one, sums of 8 (12 MP: of 4, doubled) */
static void quarter(int y, u16 *r, u16 *g, u16 *b) {
    int z = 2 * U.z; const u8 *p = U.p + (i64)(y * z + (z >> 2)) * U.ys, *q = p + U.ys; int x = 0;
#ifdef __aarch64__
    if (z == 4) for (; x < 2048; x += 8, p += 96, q += 96) {
        uint8x16x3_t a = vld3q_u8(p), c = vld3q_u8(q), e = vld3q_u8(p + 48), f = vld3q_u8(q + 48); u16 *o[3] = {r + x, g + x, b + x};
        for (int k = 0; k < 3; k++) vst1q_u16(o[k], vpaddq_u16(vpadalq_u8(vpaddlq_u8(a.val[k]), c.val[k]), vpadalq_u8(vpaddlq_u8(e.val[k]), f.val[k])));
    } else for (; x < 2048; x += 8, p += 48, q += 48) {
        uint8x16x3_t a = vld3q_u8(p), c = vld3q_u8(q); u16 *o[3] = {r + x, g + x, b + x};
        for (int k = 0; k < 3; k++) vst1q_u16(o[k], vshlq_n_u16(vpadalq_u8(vpaddlq_u8(a.val[k]), c.val[k]), 1));
    }
#else
    u16 *o[3] = {r, g, b};
    for (; x < 2048; x++, p += 3 * z, q += 3 * z) for (int k = 0; k < 3; k++) { int s = 0; for (int i = 0; i < z; i++) s += p[3 * i + k] + q[3 * i + k]; o[k][x] = (u16)(z == 4 ? s : 2 * s); }
#endif
}

/** v: R x R -> what lies between the two smoothings; good from M - 1 on inwards. p, s: scratch */
static void bandpass(float *restrict v, float *restrict p, float *restrict s) {
    for (int y = 0; y < R; y++) { const float *a = v + S * y; float *o = s + S * y; for (int x = 4; x < R - 4; x++) o[x] = (70 * a[x] + 56 * (a[x - 1] + a[x + 1]) + 28 * (a[x - 2] + a[x + 2]) + 8 * (a[x - 3] + a[x + 3]) + a[x - 4] + a[x + 4]) * (1.f / 256); }
    for (int y = 4; y < R - 4; y++) { const float *a = s + S * y; float *o = p + S * y; for (int x = 4; x < R - 4; x++) o[x] = (70 * a[x] + 56 * (a[x - S] + a[x + S]) + 28 * (a[x - 2 * S] + a[x + 2 * S]) + 8 * (a[x - 3 * S] + a[x + 3 * S]) + a[x - 4 * S] + a[x + 4 * S]) * (1.f / 256); }
#define N9(a, d) (9 * a[x] + 8 * (a[x - d] + a[x + d]) + 7 * (a[x - 2 * d] + a[x + 2 * d]) + 6 * (a[x - 3 * d] + a[x + 3 * d]) + 5 * (a[x - 4 * d] + a[x + 4 * d]) + 4 * (a[x - 5 * d] + a[x + 5 * d]) + 3 * (a[x - 6 * d] + a[x + 6 * d]) + 2 * (a[x - 7 * d] + a[x + 7 * d]) + a[x - 8 * d] + a[x + 8 * d]) * (1.f / 81)
    for (int y = 4; y < R - 4; y++) { const float *a = p + S * y; float *o = s + S * y; for (int x = 12; x < R - 12; x++) o[x] = N9(a, 1); }
    for (int y = 12; y < R - 12; y++) { const float *a = s + S * y, *q = p + S * y; float *o = v + S * y; for (int x = 12; x < R - 12; x++) o[x] = q[x] - N9(a, S); }
#undef N9
}

static void measure(int half) {
    typeof(work[0].m) *k = &work[half].m; const float cx = (U.cx + .5f) / (2 * U.z) - .5f, cy = (U.cy + .5f) / (2 * U.z) - .5f; int H = U.hh / 2, tiles = (H - 2 * M) / T, y0 = half ? tiles / 2 : 0, y1 = half ? tiles : tiles / 2, n = 0;
    for (int ty = y0; ty < y1; ty++) {
        int from = 0;
        if (ty > y0) for (from = 0; from < R - T; from++) for (int c = 0; c < 3; c++) copy((u8 *)k->q[c][from], (const u8 *)k->q[c][from + T], 4096);
        for (int y = from; y < R; y++) quarter(ty * T + y, k->q[0][y], k->q[1][y], k->q[2][y]);
        for (int x0 = 0; x0 + R <= 2048; x0 += T) {
            float x = (x0 + R * .5f - .5f - cx) * (1.f / 1024), y = (ty * T + R * .5f - .5f - cy) * (1.f / 1024), r = __builtin_sqrtf(x * x + y * y); if (r < .1f) continue;
            int hot = 0, sum = 0; i64 sq = 0;
            for (int j = M - 2; j < R - M + 2; j++) { const u16 *a = k->q[0][j] + x0, *b = k->q[1][j] + x0, *c = k->q[2][j] + x0; int s1 = 0; i64 s2 = 0; for (int i = M - 2; i < R - M + 2; i++) { hot += (a[i] > 1880) | (b[i] > 1880) | (c[i] > 1880); s1 += b[i]; s2 += (u32)b[i] * b[i]; } sum += s1; sq += s2; }
            const int A = (T + 4) * (T + 4); float mean = (float)sum / A, var = (float)sq / A - mean * mean; if (hot > 6 || mean < 64 || var < 3 * 64) continue;      /* burnt out; dark; nothing there */
            for (int c = 0; c < 3; c++) { for (int j = 0; j < R; j++) { const u16 *a = k->q[c][j] + x0; float *o = k->t[c] + S * j; for (int i = 0; i < R; i++) o[i] = a[i] * .125f; } bandpass(k->t[c], k->p, k->s); }
            float ux = -.5f * x / r, uy = -.5f * y / r, gg = 0, ge = 0, ee = 0, xg[2] = {0, 0}, xe[2] = {0, 0}, xx[2] = {0, 0};
            for (int j = M; j < R - M; j++) {
                const float *g = k->t[1] + S * j, *a = k->t[0] + S * j, *b = k->t[2] + S * j; float s0 = 0, s1 = 0, s2 = 0, s3 = 0, s4 = 0, s5 = 0, s6 = 0, s7 = 0, s8 = 0;
                for (int i = M; i < R - M; i++) { float e = ux * (g[i + 1] - g[i - 1]) + uy * (g[i + S] - g[i - S]); s0 += g[i] * g[i]; s1 += g[i] * e; s2 += e * e; s3 += a[i] * g[i]; s4 += a[i] * e; s5 += a[i] * a[i]; s6 += b[i] * g[i]; s7 += b[i] * e; s8 += b[i] * b[i]; }
                gg += s0; ge += s1; ee += s2; xg[0] += s3; xe[0] += s4; xx[0] += s5; xg[1] += s6; xe[1] += s7; xx[1] += s8;
            }
            const float N = T * T; float det = gg * ee - ge * ge; if (gg < 3 * N || ee < 1e-3f * gg || det < .01f * gg * ee || n >= 800) continue;
            spot *o = &spots[half][n]; o->r = r; int any = 0;
            for (int c = 0; c < 2; c++) {
                float m = (xg[c] * ee - xe[c] * ge) / det, b = (xe[c] * gg - xg[c] * ge) / det, left = xx[c] - m * xg[c] - b * xe[c]; o->d[c] = o->w[c] = 0;
                if (m < .2f || m > 5 || left > .15f * xx[c]) continue;                                    /* another pattern in this colour: says nothing about the lens */
                if (left < 1e-4f * xx[c]) left = 1e-4f * xx[c];
                o->d[c] = 4 * b / m; o->w[c] = 1 / (16 * 20 * left / N * gg / det / (m * m) + .04f); any = 1;     /* 20: neighbours are not independent; .04: 0.2 px, no tile is surer than that */
            }
            n += any;
        }
    }
    nspots[half] = n;
}

/** two numbers per colour from all tiles: a * table + b * distance; a few wrong tiles do not move them. Nothing to go by: 0 */
static void fit(void) {
    U.spots = nspots[0] + nspots[1];
    for (int c = 0; c < 2; c++) {
        float a = 0, b = 0; int n = 0;
        for (int i = 0; i < 30; i++) {
            float aa = 1, ab = 0, bb = 4, ay = 0, by = 0; n = 0;
            for (int h = 0; h < 2; h++) for (int j = 0; j < nspots[h]; j++) {
                const spot *s = &spots[h][j]; if (s->w[c] <= 0) continue;
                float t = table(c, s->r), d = s->d[c] - a * t - b * s->r, w = i ? s->w[c] / (1 + d * d * (1 / .12f)) : s->w[c]; aa += w * t * t; ab += w * t * s->r; bb += w * s->r * s->r; ay += w * t * s->d[c]; by += w * s->r * s->d[c]; n++;
            }
            float det = aa * bb - ab * ab; a = (ay * bb - by * ab) / det; b = (by * aa - ay * ab) / det;
        }
        U.used[c] = n; if (n < 12) a = b = 0;
        U.a[c] = a; U.b[c] = b;
    }
}
#undef T
#undef M
#undef R
#undef S

/** px of a photo 8192 wide that colour c is too far out at distance r. 1.08: the tiles show a little less than what is there */
static float off(int c, float r) { float d = 1.08f * (U.a[c] * table(c, r) + U.b[c] * r); return d > 6 ? 6 : d < -6 ? -6 : d; }

/* ---- 1b. the coarse part of red and blue moves back ---- */
#define VR 3                                                                                         /* at most this many rows of the half picture */

/** one row of the half picture, quarters of a level */
static void halfrow(int y, u16 o[3][HW]) {
    const u8 *p = U.p + (i64)y * U.z * U.ys, *q = p + U.ys; int x = 0;
#ifdef __aarch64__
    if (U.z == 2) for (; x < HW; x += 8, p += 48, q += 48) { uint8x16x3_t a = vld3q_u8(p), c = vld3q_u8(q); for (int k = 0; k < 3; k++) vst1q_u16(o[k] + x, vpadalq_u8(vpaddlq_u8(a.val[k]), c.val[k])); }
    else for (; x < HW; x += 16, p += 48) { uint8x16x3_t a = vld3q_u8(p); for (int k = 0; k < 3; k++) { vst1q_u16(o[k] + x, vshll_n_u8(vget_low_u8(a.val[k]), 2)); vst1q_u16(o[k] + x + 8, vshll_high_n_u8(a.val[k], 2)); } }
#else
    if (U.z == 2) for (; x < HW; x++, p += 6, q += 6) for (int k = 0; k < 3; k++) o[k][x] = (u16)(p[k] + p[k + 3] + q[k] + q[k + 3]); else for (; x < HW; x++, p += 3) for (int k = 0; k < 3; k++) o[k][x] = (u16)(4 * p[k]);
#endif
}
#define KEEP 10
static void keep_half(void) { for (int i = 0; i < 2 * KEEP; i++) halfrow(U.hh / 2 - KEEP + i, keep.half[i]); }

/** S of red and blue in 16ths of a level: colour - green + green smoothed with 1 8 28 56 70 56 28 8 1 both ways */
static void coarse(const u16 *const r[9][3], s16 o[2][HW + 2 * PAD]) {
    u16 v[HW + 8];
    { const u16 *a = r[0][1], *b = r[1][1], *c = r[2][1], *d = r[3][1], *e = r[4][1], *f = r[5][1], *g = r[6][1], *h = r[7][1], *i = r[8][1]; u16 *w = v + 4;
      for (int x = 0; x < HW; x++) w[x] = (u16)((70u * e[x] + 56u * (u32)(d[x] + f[x]) + 28u * (u32)(c[x] + g[x]) + 8u * (u32)(b[x] + h[x]) + (u32)(a[x] + i[x]) + 8) >> 4); }
    for (int i = 0; i < 4; i++) { v[i] = v[4]; v[HW + 4 + i] = v[HW + 3]; }
    const u16 *w = v + 4, *q = r[4][0], *g = r[4][1], *b = r[4][2]; s16 *R = o[0] + PAD, *B = o[1] + PAD;
    for (int x = 0; x < HW; x++) { s32 l = (s32)((70u * w[x] + 56u * (u32)(w[x - 1] + w[x + 1]) + 28u * (u32)(w[x - 2] + w[x + 2]) + 8u * (u32)(w[x - 3] + w[x + 3]) + (u32)(w[x - 4] + w[x + 4]) + 512) >> 10); R[x] = (s16)(4 * (q[x] - g[x]) + l); B[x] = (s16)(4 * (b[x] - g[x]) + l); }
    for (int i = 0; i < PAD; i++) for (int k = 0; k < 2; k++) { o[k][i] = o[k][PAD]; o[k][HW + PAD + i] = o[k][HW + PAD - 1]; }
}

/** o = S fetched from (dx, dy) further on, minus S; n pixels. Shifts in 128ths */
static void moved(const s16 *restrict here, const s16 *restrict a, const s16 *restrict b, int fx, int fy, s16 *restrict o, int n) {
    const s16 w0 = (s16)((128 - fx) * (128 - fy)), w1 = (s16)(fx * (128 - fy)), w2 = (s16)((128 - fx) * fy), w3 = (s16)(fx * fy);
    for (int x = 0; x < n; x++) { s32 d = ((w0 * a[x] + w1 * a[x + 1] + w2 * b[x] + w3 * b[x + 1] + 8192) >> 14) - here[x]; o[x] = (s16)(d > 8000 ? 8000 : d < -8000 ? -8000 : d); }
}

/** adds d (16ths of a level) to red and blue of one row */
static void add(u8 *p, const s16 *r, const s16 *b, int n) {
    int x = 0;
#ifdef __aarch64__
    for (; x + 16 <= n; x += 16, p += 48) {
        uint8x16x3_t c = vld3q_u8(p); int16x8_t r0 = vrshrq_n_s16(vld1q_s16(r + x), 4), r1 = vrshrq_n_s16(vld1q_s16(r + x + 8), 4), b0 = vrshrq_n_s16(vld1q_s16(b + x), 4), b1 = vrshrq_n_s16(vld1q_s16(b + x + 8), 4);
        c.val[0] = vqmovun_high_s16(vqmovun_s16(vaddq_s16(r0, vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(c.val[0]))))), vaddq_s16(r1, vreinterpretq_s16_u16(vmovl_high_u8(c.val[0]))));
        c.val[2] = vqmovun_high_s16(vqmovun_s16(vaddq_s16(b0, vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(c.val[2]))))), vaddq_s16(b1, vreinterpretq_s16_u16(vmovl_high_u8(c.val[2])))); vst3q_u8(p, c);
    }
#endif
    for (; x < n; x++, p += 3) { int u = p[0] + ((r[x] + 8) >> 4), v = p[2] + ((b[x] + 8) >> 4); p[0] = (u8)(u < 0 ? 0 : u > 255 ? 255 : u); p[2] = (u8)(v < 0 ? 0 : v > 255 ? 255 : v); }
}

/** half 0 from the top down, half 1 from the bottom up, both to the middle; t: rows as this half goes through them. -> rows of the half picture done */
static int shift(int half) {
    typeof(work[0].c) *k = &work[half].c; const int H = U.hh, mid = H / 2, n = half ? H - mid : mid, dir = half ? -1 : 1; int nr = 0, ns = 0, nd = 0;
    const float cx = (U.cx + .5f) / U.z - .5f, cy = (U.cy + .5f) / U.z - .5f; s16 bx[2][HW / 16], by[2][HW / 16]; u8 none[HW / 16]; int blocks = -1; s16 e[2][2 * HW], v[2][HW + 2];
#define ROW(t) (half ? H - 1 - (t) : (t))
    for (int t = 0; t < n; t++) {
        for (; nd <= t + 1; nd++) {                                                                    /* d of row nd */
            for (; ns <= nd + VR + 1; ns++) {                                                           /* S of row ns */
                for (; nr <= ns + 4; nr++) { int y = ROW(nr); if (nr < n) halfrow(y, k->raw[nr & 15]); else copy((u8 *)k->raw[nr & 15], (const u8 *)keep.half[y - mid + KEEP], sizeof keep.half[0]); }
                const u16 *r[9][3]; for (int i = 0; i < 9; i++) { int j = ns - 4 + i; if (j < 0) j = 0; for (int c = 0; c < 3; c++) r[i][c] = k->raw[j & 15][c]; }
                coarse(r, k->s[ns & 15]);
            }
            int y = ROW(nd);
            if (y >> 2 != blocks) {                                                                     /* how far, for blocks of 16 x 4 */
                blocks = y >> 2; float fy = (y | 3) - 1.5f - cy;
                for (int i = 0; i < HW / 16; i++) {
                    float fx = 16 * i + 7.5f - cx, r = __builtin_sqrtf(fx * fx + fy * fy) + 1e-3f, q = 0;
                    for (int c = 0; c < 2; c++) { float d = .5f * off(c, r * (1.f / (HW / 2))) / r, dx = d * fx, dy = d * fy * dir; bx[c][i] = (s16)((int)(dx * 128 + 1024.5f) - 1024); by[c][i] = (s16)((int)(dy * 128 + 1024.5f) - 1024); q += dx * dx + dy * dy; }
                    none[i] = q < .0008f;
                }
            }
            for (int c = 0; c < 2; c++) {
                s16 *o = k->d[nd & 3][c] + 1; const s16 *here = k->s[nd & 15][c] + PAD;
                for (int i = 0; i < HW / 16; i++) {
                    if (none[i]) { for (int x = 0; x < 16; x++) o[16 * i + x] = 0; continue; }
                    int dx = bx[c][i], dy = by[c][i], ix = dx >> 7, iy = dy >> 7, j0 = nd + iy, j1 = j0 + 1; if (j0 < 0) j0 = 0; if (j1 < 0) j1 = 0;
                    moved(here + 16 * i, k->s[j0 & 15][c] + PAD + 16 * i + ix, k->s[j1 & 15][c] + PAD + 16 * i + ix, dx & 127, dy & 127, o + 16 * i, 16);
                }
                o[-1] = o[0]; o[HW] = o[HW - 1];
            }
        }
        int y = ROW(t);
        if (U.z == 1) add(U.p + (i64)y * U.ys, k->d[t & 3][0] + 1, k->d[t & 3][1] + 1, HW);
        else for (int s = 0; s < 2; s++) {                                                              /* back to full size: 3/4 this one, 1/4 the next one, both ways */
            int o = t + (s ? dir : -dir); if (o < 0) o = 0;
            for (int c = 0; c < 2; c++) {
                const s16 *a = k->d[t & 3][c], *b = k->d[o & 3][c]; s16 *restrict q = v[c], *restrict f = e[c];
                for (int x = 0; x < HW + 2; x++) q[x] = (s16)((3 * a[x] + b[x] + 2) >> 2);
                for (int x = 0; x < HW; x++) { f[2 * x] = (s16)((3 * q[x + 1] + q[x] + 2) >> 2); f[2 * x + 1] = (s16)((3 * q[x + 1] + q[x + 2] + 2) >> 2); }
            }
            add(U.p + (i64)(2 * y + s) * U.ys, e[0], e[1], 2 * HW);
        }
    }
#undef ROW
    return n;
}

/* ---- 2. the lens correction ---- */
#define RING 8                                                                                      /* the newest originals behind the row that is written */
#define BAND 8                                                                                      /* rows kept aside on each side of the centre row */
static s8 WX[64][16]; static s32 WY[64][4]; static int ready;

/** where the corrected pixel x, y lies in the camera's picture */
static inline void place(float px, float py, float *ox, float *oy) {
    const float k1 = -0.051307f, k2 = 0.015171f, p1 = 0.000123f, p2 = 0.000357f, k5 = -0.023536f, k6 = 0.014256f;
#ifdef FLAT                                                                                          /* test: a picture that has been corrected already */
    *ox = px; *oy = py; return;
#endif
    float x = (px - U.cx) / U.fx, y = (py - U.cy) / U.fy, r2 = x * x + y * y, g = (1.f + r2 * (k1 + k2 * r2)) / (1.f + r2 * r2 * (k5 + k6 * r2));
    *ox = U.cx + (x * g + 2 * p1 * x * y + p2 * (r2 + 2 * x * x)) * U.fx; *oy = U.cy + (y * g + p1 * (r2 + 2 * y * y) + 2 * p2 * x * y) * U.fy;
}

static void weights(void) {
    if (ready) return;
    for (int i = 0; i < 64; i++) {
        double f = i / 64., A = -.5, a = 1 + f, b = 1 - f, c = 2 - f, w[4] = {((A * a - 5 * A) * a + 8 * A) * a - 4 * A, ((A + 2) * f - (A + 3)) * f * f + 1, ((A + 2) * b - (A + 3)) * b * b + 1, ((A * c - 5 * A) * c + 8 * A) * c - 4 * A};
        int x[4], y[4], sx = 0, sy = 0; for (int j = 0; j < 4; j++) { double u = w[j] * 127, v = w[j] * 4128; sx += x[j] = (int)(u < 0 ? u - .5 : u + .5); sy += y[j] = (int)(v < 0 ? v - .5 : v + .5); }
        int m = f <= .5 ? 1 : 2; x[m] += 127 - sx; y[m] += 4128 - sy;                                  /* 127 * 4128 is 2^19 all but 32: flat places stay exactly what they are */
        for (int j = 0; j < 4; j++) { WY[i][j] = y[j]; for (int n = 0; n < 4; n++) WX[i][4 * n + j] = (s8)x[j]; }
    }
    ready = 1;
}

/** n pixels: positions in 65536ths, first and step */
static void piece(const u8 *const *row, u8 *o, int n, s32 x, s32 y, s32 dx, s32 dy) {
#ifdef __aarch64__
    static const u8 PICK[3][16] = {{0, 3, 6, 9, 16, 19, 22, 25, 32, 35, 38, 41, 48, 51, 54, 57}, {1, 4, 7, 10, 17, 20, 23, 26, 33, 36, 39, 42, 49, 52, 55, 58}, {2, 5, 8, 11, 18, 21, 24, 27, 34, 37, 40, 43, 50, 53, 56, 59}};
    const uint8x16_t pr = vld1q_u8(PICK[0]), pg = vld1q_u8(PICK[1]), pb = vld1q_u8(PICK[2]), flip = vdupq_n_u8(128); const int32x4_t zero = vdupq_n_s32(0);
    for (int i = 0; i < n; i++, x += dx, y += dy, o += 3) {
        i64 b = 3L * (x >> 16) - 3; const u8 *const *r = row + (y >> 16); uint8x16x4_t t; const int8x16_t wx = vld1q_s8(WX[x >> 10 & 63]); const int32x4_t wy = vld1q_s32(WY[y >> 10 & 63]);
        t.val[0] = veorq_u8(vld1q_u8(r[-1] + b), flip); t.val[1] = veorq_u8(vld1q_u8(r[0] + b), flip); t.val[2] = veorq_u8(vld1q_u8(r[1] + b), flip); t.val[3] = veorq_u8(vld1q_u8(r[2] + b), flip);
#define C(p) vmulq_s32(vdotq_s32(zero, vreinterpretq_s8_u8(vqtbl4q_u8(t, p)), wx), wy)
        int32x4_t cr = C(pr), cg = C(pg), cb = C(pb), s = vpaddq_s32(vpaddq_s32(cr, cg), vpaddq_s32(cb, cb)); int16x4_t q = vadd_s16(vqmovn_s32(vrshrq_n_s32(s, 19)), vdup_n_s16(128));
        vst1_lane_u32((u32 *)(void *)o, vreinterpret_u32_u8(vqmovun_s16(vcombine_s16(q, q))), 0);         /* one byte too many: the next pixel, or the spare end of the line */
#undef C
    }
#else
    for (int i = 0; i < n; i++, x += dx, y += dy, o += 3) {
        i64 b = 3L * (x >> 16) - 3; const u8 *const *r = row + (y >> 16) - 1; const s8 *wx = WX[x >> 10 & 63]; const s32 *wy = WY[y >> 10 & 63];
        for (int c = 0; c < 3; c++) {
            s32 s = 0; for (int j = 0; j < 4; j++) { const u8 *a = r[j] + b + c; s += wy[j] * (wx[0] * (a[0] - 128) + wx[1] * (a[3] - 128) + wx[2] * (a[6] - 128) + wx[3] * (a[9] - 128)); }
            s32 q = ((s + (1 << 18)) >> 19) + 128; o[c] = (u8)(q < 0 ? 0 : q > 255 ? 255 : q);
        }
    }
#endif
}

static void keep_full(void) { for (int i = 0; i <= 2 * BAND; i++) copy(keep.full[i], U.p + (i64)(U.mid - BAND + i) * U.ys, 3 * U.w); }

/** half 0: rows 0 to the centre row from the top down; half 1: the others from the bottom up. What a row is made of lies nearer to the centre and is not written yet, but for some rows right behind (ring) and
 *  those of the other half (kept aside). -> rows written */
static int correct(int half) {
    typeof(work[0].g) *k = &work[half].g; const u8 **row = k->row + 2; const int b = 3 * U.w, h = U.h, mid = U.mid; const float X = U.w - 6, Y = h - 3; int n = 0;
    for (int y = -2; y < h + 4; y++) { int q = y < 0 ? 0 : y > h - 1 ? h - 1 : y; row[y] = (half ? q <= mid && q >= mid - BAND : q > mid && q <= mid + BAND) ? keep.full[q - mid + BAND] : U.p + (i64)q * U.ys; }
    for (int i = 0; half ? h - 1 - i > mid : i <= mid; i++, n++) {
        int y = half ? h - 1 - i : i; u8 *t = U.p + (i64)y * U.ys, *r = k->ring[y & (RING - 1)]; float ax, ay, bx, by; place(0, (float)y, &ax, &ay);
        for (int x = 0; x < U.w; x += 16, ax = bx, ay = by) {
            place((float)(x + 16), (float)y, &bx, &by);
            float a0 = ax < 1 ? 1 : ax > X ? X : ax, a1 = ay < 1 ? 1 : ay > Y ? Y : ay, b0 = bx < 1 ? 1 : bx > X ? X : bx, b1 = by < 1 ? 1 : by > Y ? Y : by;      /* never outside; does not happen with this lens */
            piece((const u8 *const *)row, k->line + 3 * x, 16, (s32)(a0 * 65536 + 512.5f), (s32)(a1 * 65536 + 512.5f), (s32)((b0 - a0) * 4096), (s32)((b1 - a1) * 4096));
        }
        copy(r, t, b); row[y] = r; copy(t, k->line, b);
    }
    return n;
}
