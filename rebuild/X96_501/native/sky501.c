/* X96_501 (own code): even colour in dark skies and walls. The finished picture, in place, last step before GCam writes its JPEG.
 * A night sky has only three or four whole steps of colour between one end and the other. The noise reduction leaves soft clouds of colour, some 100 px wide and about one step strong, and both JPEGs (GCam's and
 * the one of the LUT) round to whole steps: patches in brown, grey, violet and green, with an edge round each one.
 *  1. gather: mean colour of each cell (16 x 16 pixels at 50 MP, 8 x 8 at 12 MP). The grain in the brightness keeps the parts of a step in it.
 *  2. even:   that colour, taken together with what is round it: 1, 2, 4 to 32 cells away, only from cells that are dark, not full of detail, and alike in brightness and colour. How alike goes by the colour noise
 *             of the place itself: 3 steps where it is clean, up to 5 where few frames were merged.
 *  3. apply:  the difference goes on every pixel, with a noise of one step up or down in places of 2 x 2: it keeps the parts of a step alive in both JPEGs.
 * Brightness, detail and everything over about 100 of 255 stay as they are. */
typedef unsigned char u8; typedef short s16; typedef unsigned short u16; typedef unsigned u32; typedef long long i64;
#ifdef __aarch64__
#include <arm_neon.h>
#endif
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Sky501_##n
#define PAD 32                                                                                      /* cells round the map: no look to the side leaves it */
#define GN (512 + 2 * PAD)
#define TW 512                                                                                      /* the noise: 512 x 32 pixels, begun somewhere else in every second row */
#define TH 32
static struct { u8 *p; int w, h, xs, ys, cs, c, cw, ch, lit; } J;
typedef float map[GN][GN]; static map Y, Q, U, V, A, B, K, C;                                       /* brightness, the same a little smoother, colour (two maps each), how much a cell takes part, 1 / (how far colours may differ)^2 */
static s16 noise[3][TH][TW]; static s16 off[3][GN][GN]; static u8 act[GN][GN];                       /* 256ths of a level; what goes on a cell in 4096ths */

static inline float ramp(float x, float a, float b) { float t = (x - a) * (1 / (b - a)); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
static inline float least(float a, float b) { return a < b ? a : b; }

/** sums of n x m pixels */
static inline void sums(const u8 *q, int n, int m, u32 *s) {
    const int xs = J.xs, cs = J.cs; u32 r = 0, g = 0, b = 0;
#ifdef __aarch64__
    if (xs == 3 && cs == 1 && n == 16) {
        uint16x8_t a0 = vdupq_n_u16(0), a1 = a0, a2 = a0; for (int y = 0; y < m; y++) { uint8x16x3_t v = vld3q_u8(q + (i64)y * J.ys); a0 = vpadalq_u8(a0, v.val[0]); a1 = vpadalq_u8(a1, v.val[1]); a2 = vpadalq_u8(a2, v.val[2]); }
        s[0] = vaddlvq_u16(a0); s[1] = vaddlvq_u16(a1); s[2] = vaddlvq_u16(a2); return;
    }
#endif
    for (int y = 0; y < m; y++) { const u8 *p = q + (i64)y * J.ys; for (int x = 0; x < n; x++, p += xs) { r += p[0]; g += p[cs]; b += p[2 * cs]; } }
    s[0] = r; s[1] = g; s[2] = b;
}

static void gather(int half) {
    const int c = J.c, y0 = half ? J.ch / 2 : 0, y1 = half ? J.ch : J.ch / 2;
    for (int y = y0; y < y1; y++) for (int x = 0; x < J.cw; x++) {
        const int n = J.w - x * c < c ? J.w - x * c : c, m = J.h - y * c < c ? J.h - y * c : c; u32 s[3]; sums(J.p + (i64)(y * c) * J.ys + x * c * J.xs, n, m, s); const float k = 1.f / (n * m);
        float r = s[0] * k, g = s[1] * k, b = s[2] * k, l = .299f * r + .587f * g + .114f * b; Y[PAD + y][PAD + x] = l; U[PAD + y][PAD + x] = (b - l) * .5643f; V[PAD + y][PAD + x] = (r - l) * .7133f;
    }
}

/** the outermost cells go on */
static void frame(map a) {
    const int w = J.cw, h = J.ch;
    for (int y = PAD; y < PAD + h; y++) for (int i = 0; i < PAD; i++) { a[y][i] = a[y][PAD]; a[y][PAD + w + i] = a[y][PAD + w - 1]; }
    for (int i = 0; i < PAD; i++) for (int x = 0; x < w + 2 * PAD; x++) { a[i][x] = a[PAD][x]; a[PAD + h + i][x] = a[PAD + h - 1][x]; }
}

/** K: 1 dark and calm, 0 bright or full of detail. Q */
static void calm(void) {
    const int w = J.cw, h = J.ch; frame(Y);
    for (int y = PAD - 1; y <= PAD + h; y++) for (int x = PAD - 1; x <= PAD + w; x++) {
        float o = 2 * Y[y][x], a = Y[y][x - 1] + Y[y][x + 1] - o, b = Y[y - 1][x] + Y[y + 1][x] - o, c = Y[y - 1][x - 1] + Y[y + 1][x + 1] - o, d = Y[y - 1][x + 1] + Y[y + 1][x - 1] - o;
        A[y][x] = (a * a + b * b + c * c + d * d) * .25f; Q[y][x] = .25f * Y[y][x] + .125f * (Y[y][x - 1] + Y[y][x + 1] + Y[y - 1][x] + Y[y + 1][x]) + .0625f * (Y[y - 1][x - 1] + Y[y - 1][x + 1] + Y[y + 1][x - 1] + Y[y + 1][x + 1]);
    }
    for (int y = PAD; y < PAD + h; y++) for (int x = PAD; x < PAD + w; x++) {
        float s = 0; for (int j = -1; j < 2; j++) for (int i = -1; i < 2; i++) s += A[y + j][x + i]; s *= 1.f / 9;
        K[y][x] = (1 - ramp(Y[y][x], 70, 100)) * (1 - ramp(s, 16, 100));
    }
    frame(K); frame(Q);
}

/** C: how far colours may differ, by the colour noise of the place: mean step from cell to cell in blocks of 8 x 8, the calmest of the 9 blocks round it, so that a real edge does not count */
static void alike(void) {
    static float b[66][66]; const int w = J.cw, h = J.ch, bw = (w + 7) / 8, bh = (h + 7) / 8;
    for (int j = 0; j < bh; j++) for (int i = 0; i < bw; i++) {
        float s = 0; int n = 0;
        for (int y = 8 * j; y < 8 * j + 8 && y < h; y++) for (int x = 8 * i; x < 8 * i + 8 && x < w; x++) {
            const int Yy = PAD + y, X = PAD + x; float u = U[Yy][X], v = V[Yy][X], a = U[Yy][X - 1] - u, c = V[Yy][X - 1] - v, d = U[Yy - 1][X] - u, e = V[Yy - 1][X] - v; s += __builtin_sqrtf(a * a + c * c) + __builtin_sqrtf(d * d + e * e); n += 2;
        }
        b[j + 1][i + 1] = s / n;
    }
    for (int j = 1; j <= bh; j++) { b[j][0] = b[j][1]; b[j][bw + 1] = b[j][bw]; }
    for (int i = 0; i <= bw + 1; i++) { b[0][i] = b[1][i]; b[bh + 1][i] = b[bh][i]; }
    static float m[66][66];
    for (int j = 1; j <= bh; j++) for (int i = 1; i <= bw; i++) { float s = b[j][i]; for (int q = -1; q < 2; q++) for (int p = -1; p < 2; p++) s = least(s, b[j + q][i + p]); m[j][i] = 3 + 2 * ramp(s, .15f, .35f); }
    for (int j = 1; j <= bh; j++) { m[j][0] = m[j][1]; m[j][bw + 1] = m[j][bw]; }
    for (int i = 0; i <= bw + 1; i++) { m[0][i] = m[1][i]; m[bh + 1][i] = m[bh][i]; }
    for (int y = 0; y < h; y++) { float v = (y + .5f) * .125f + .5f; int j = (int)v; float g = v - j; for (int x = 0; x < w; x++) { float u = (x + .5f) * .125f + .5f; int i = (int)u; float f = u - i, t = (m[j][i] * (1 - f) + m[j][i + 1] * f) * (1 - g) + (m[j + 1][i] * (1 - f) + m[j + 1][i + 1] * f) * g; C[PAD + y][PAD + x] = 1 / (t * t); } }
}

/** a, b -> o, q: every cell with the eight that are s cells away */
static void round_(map a, map b, map o, map q, int s) {
    const int w = J.cw, h = J.ch; static const float G[3] = {.5f, .25f, .25f};
    for (int y = PAD; y < PAD + h; y++) {
        float n[GN], u[GN], v[GN]; const float *restrict a0 = a[y] + PAD, *restrict b0 = b[y] + PAD, *restrict l0 = Q[y] + PAD, *restrict c0 = C[y] + PAD;
        for (int x = 0; x < w; x++) { n[x] = 1e-3f; u[x] = 1e-3f * a0[x]; v[x] = 1e-3f * b0[x]; }
        for (int j = -1; j < 2; j++) for (int i = -1; i < 2; i++) {
            const float g = G[j & 3 ? 1 : 0] * G[i & 3 ? 1 : 0]; const float *restrict a1 = a[y + j * s] + PAD + i * s, *restrict b1 = b[y + j * s] + PAD + i * s, *restrict l1 = Q[y + j * s] + PAD + i * s, *restrict k1 = K[y + j * s] + PAD + i * s;
            for (int x = 0; x < w; x++) {
                float d = a1[x] - a0[x], e = b1[x] - b0[x], l = l1[x] - l0[x], p = 1 - (d * d + e * e) * c0[x], r = 1 - l * l * (1.f / 400); p = p < 0 ? 0 : p; r = r < 0 ? 0 : r; p *= r; p = g * k1[x] * p * p; n[x] += p; u[x] += p * a1[x]; v[x] += p * b1[x];
            }
        }
        for (int x = 0; x < w; x++) { float k = 1 / n[x]; o[y][PAD + x] = u[x] * k; q[y][PAD + x] = v[x] * k; }
    }
    frame(o); frame(q);
}

/** -> cells that change */
static int even(void) {
    static map U0, V0; const int w = J.cw, h = J.ch; int n = 0; frame(U); frame(V); calm(); alike();
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { U0[PAD + y][PAD + x] = U[PAD + y][PAD + x]; V0[PAD + y][PAD + x] = V[PAD + y][PAD + x]; }
    for (int s = 1; s <= PAD; s *= 4) { round_(U, V, A, B, s); round_(A, B, U, V, 2 * s); }              /* 1, 2, 4, 8, 16, 32 */
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) {
        const int j = PAD + y, i = PAD + x; float k = K[j][i], u = (U[j][i] - U0[j][i]) * k, v = (V[j][i] - V0[j][i]) * k, d = u * u + v * v; if (d > 16) { d = 4 / __builtin_sqrtf(d); u *= d; v *= d; }
        const float o[3] = {1.402f * v, -.344136f * u - .714136f * v, 1.772f * u}; for (int c = 0; c < 3; c++) off[c][j][i] = (s16)(o[c] * 4096 + (o[c] < 0 ? -.5f : .5f)); act[j][i] = k > .02f; n += act[j][i];
    }
    return n;
}

static void grain(void) {
    if (J.lit) return; u32 z = 2463534242u;
#define RND (z ^= z << 13, z ^= z >> 17, z ^= z << 5)
    for (int y = 0; y < TH; y += 2) for (int x = 0; x < TW; x += 2) {
        const float u = (int)(RND >> 23) * (1.f / 256) - 1 + 1.f / 512, v = (int)(RND >> 23) * (1.f / 256) - 1 + 1.f / 512; const int o[3] = {(int)(1.402f * v * 256 + 1024) - 1024, (int)((-.344136f * u - .714136f * v) * 256 + 1024) - 1024, (int)(1.772f * u * 256 + 1024) - 1024};
        for (int k = 0; k < 4; k++) { const int t = RND >> 24; for (int c = 0; c < 3; c++) noise[c][y + (k >> 1)][x + (k & 1)] = (s16)(o[c] + t); }
    }
    J.lit = 1;
}

/** n (16 or 8) pixels: + (s + k * d) 4096ths + noise 256ths, whole levels downwards; the noise has the half in it */
static inline void some(u8 *q, int n, const int *s, const int *d, const s16 *t0, const s16 *t1, const s16 *t2) {
    const s16 *t[3] = {t0, t1, t2};
#ifdef __aarch64__
    if (J.xs == 3 && J.cs == 1 && (n == 16 || n == 8)) {
        static const s16 UP[8] = {0, 1, 2, 3, 4, 5, 6, 7}; const int16x8_t up = vld1q_s16(UP);
        if (n == 16) {
            uint8x16x3_t p = vld3q_u8(q);
            for (int c = 0; c < 3; c++) {
                const int16x8_t a = vmlaq_n_s16(vdupq_n_s16((s16)s[c]), up, (s16)d[c]), b = vaddq_s16(a, vdupq_n_s16((s16)(8 * d[c])));
                const int16x8_t e = vshrq_n_s16(vaddq_s16(vshrq_n_s16(a, 4), vld1q_s16(t[c])), 8), f = vshrq_n_s16(vaddq_s16(vshrq_n_s16(b, 4), vld1q_s16(t[c] + 8)), 8);
                p.val[c] = vqmovun_high_s16(vqmovun_s16(vreinterpretq_s16_u16(vaddw_u8(vreinterpretq_u16_s16(e), vget_low_u8(p.val[c])))), vreinterpretq_s16_u16(vaddw_high_u8(vreinterpretq_u16_s16(f), p.val[c])));
            }
            vst3q_u8(q, p);
        } else {
            uint8x8x3_t p = vld3_u8(q);
            for (int c = 0; c < 3; c++) { const int16x8_t a = vmlaq_n_s16(vdupq_n_s16((s16)s[c]), up, (s16)d[c]), e = vshrq_n_s16(vaddq_s16(vshrq_n_s16(a, 4), vld1q_s16(t[c])), 8); p.val[c] = vqmovun_s16(vreinterpretq_s16_u16(vaddw_u8(vreinterpretq_u16_s16(e), p.val[c]))); }
            vst3_u8(q, p);
        }
        return;
    }
#endif
    for (int c = 0; c < 3; c++) { u8 *p = q + c * J.cs; for (int k = 0; k < n; k++, p += J.xs) { int v = *p + ((((s[c] + k * d[c]) >> 4) + t[c][k]) >> 8); *p = (u8)(v < 0 ? 0 : v > 255 ? 255 : v); } }
}

/** -> pixels gone over */
static int apply(int half) {
    const int c = J.c, y0 = (half ? J.ch / 2 : 0) * c, y1 = half ? J.h : J.ch / 2 * c; int n = 0;
    for (int y = y0; y < y1; y++) {
        const int g = 2 * y + 1 - c, j = PAD + (g < 0 ? -1 : g / (2 * c)), f = (g + 2 * c) % (2 * c);        /* between the middles of rows j and j + 1 of the cells: f / 2c */
        u32 z = (u32)(y >> 1) * 2654435761u; z ^= z >> 15; z *= 2246822519u; z ^= z >> 13; const int ty = (int)(z >> 28) * 2 + (y & 1), tx = (int)(z & 63) * 2; const s16 *t[3] = {noise[0][ty] + tx, noise[1][ty] + tx, noise[2][ty] + tx};
        u8 *p = J.p + (i64)y * J.ys; const u8 *a0 = act[j], *a1 = act[j + 1]; int last[3], now[3];
        for (int k = 0; k < 3; k++) last[k] = (off[k][j][PAD - 1] * (2 * c - f) + off[k][j + 1][PAD - 1] * f) / (2 * c);
        for (int i = 0; i <= J.cw; i++) {                                                                 /* from the middle of cell i - 1 to that of cell i */
            const int m = PAD + i; for (int k = 0; k < 3; k++) now[k] = (off[k][j][m] * (2 * c - f) + off[k][j + 1][m] * f) / (2 * c);
            if (a0[m - 1] | a0[m] | a1[m - 1] | a1[m]) {
                int x = i * c - c / 2, e = x + c, d[3], s[3]; for (int k = 0; k < 3; k++) { d[k] = (now[k] - last[k]) / c; s[k] = last[k] + d[k] / 2; }
                if (x < 0) { for (int k = 0; k < 3; k++) s[k] -= x * d[k]; x = 0; } if (e > J.w) e = J.w;
                if (e > x) { const int b = x & 255; some(p + x * J.xs, e - x, s, d, t[0] + b, t[1] + b, t[2] + b); n += e - x; }
            }
            for (int k = 0; k < 3; k++) last[k] = now[k];
        }
    }
    return n;
}

/** off and act round the map: the outermost cells go on by one */
static void rim(void) {
    const int w = J.cw, h = J.ch;
    for (int k = 0; k < 4; k++) {
        for (int y = PAD; y < PAD + h; y++) if (k < 3) { off[k][y][PAD - 1] = off[k][y][PAD]; off[k][y][PAD + w] = off[k][y][PAD + w - 1]; } else { act[y][PAD - 1] = act[y][PAD]; act[y][PAD + w] = act[y][PAD + w - 1]; }
        for (int x = PAD - 1; x <= PAD + w; x++) if (k < 3) { off[k][PAD - 1][x] = off[k][PAD][x]; off[k][PAD + h][x] = off[k][PAD + h - 1][x]; } else { act[PAD - 1][x] = act[PAD][x]; act[PAD + h][x] = act[PAD + h - 1][x]; }
    }
}

/** a new picture: q first pixel; steps to the next pixel, row, colour. 0: known, the steps can follow */
JNI(int, start)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs) {
    (void)env; (void)cls; if (!q || w < 256 || h < 256 || w > 8192 || h > 8192 || cs < 1 || (cs == 1 ? xs < 3 : xs != 1) || (i64)ys < (i64)w * xs) return -1;
    J.p = (u8 *)q; J.w = w; J.h = h; J.xs = xs; J.ys = ys; J.cs = cs; J.c = w > 4096 || h > 4096 ? 16 : 8; J.cw = (w + J.c - 1) / J.c; J.ch = (h + J.c - 1) / J.c; return 0;
}
/** 0 gather, 2 apply: both halves, at the same time if you like; 1 between them, once. -> 1: cells that change, 2: pixels gone over */
JNI(int, step)(void *env, void *cls, int k, int half) { (void)env; (void)cls; half &= 1; if (k == 0) { gather(half); return 0; } if (k == 1) { int n = even(); rim(); grain(); return n; } return k == 2 ? apply(half) : -1; }
