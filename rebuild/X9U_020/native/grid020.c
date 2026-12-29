/* X9U_020 (own code): takes the grid of the four-pixel cells out of the finished 50 MP picture, place by place (14 and 230 mm of the OPPO Find X9 Ultra).
 * Four pixels sit under one micro lens there. Next to edges the left and the right pixel (the upper and the lower) do not see quite the same: every second column or row is brighter on one side of the edge and darker on
 * the other. The step before (lines019.c) takes out what is the same over a wide field, this one what changes from place to place.
 *  1. ask:   in fields of 256 x 256 pixels: how strong is the rhythm of 2 pixels (columns, rows) and of 4 pixels across (both diagonals), and how strong are rhythms close by, that only detail and noise make?
 *            Noise gives the same for both, real detail less for the finest rhythm, the grid several times more.
 *  2. apply: only in fields that have it: the rhythm as it is within some 3 to 5 pixels round each pixel, off its brightness. Everything of another rhythm (detail, grain, colour) stays.
 *  3. sharp: (230 mm only, asked for by the caller) what is 3 to 15 pixels wide gets more contrast, what is finer than the lens can draw a little less. Made from DB's pair with MSL of 28 Dec, 10:40 and 10:43: our picture
 *            had half of MSL's contrast there, of the same detail. Stays within the brightness round it, so no bright or dark seams along edges.
 * Two halves at the same time. No picture without the grid is touched by 2. */
typedef unsigned char u8; typedef short s16; typedef unsigned short u16; typedef unsigned u32; typedef int s32; typedef long long i64;
#ifdef __aarch64__
#include <arm_neon.h>
#endif
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Grid020_##n
#define F 256
#define G 33
#define PAD 8
#define MW (F * G)
#define ROWS (F + 2 * PAD)
enum { COL, ROW, DIA, DIB, KINDS };
static struct { u8 *p; int w, h, xs, ys, fw, fh, lit; } J;
static float R[KINDS][G][G], K[KINDS][G][G];                                                          /* what was found; 0 to 1: how much of it goes */
static s16 L[2][ROWS][MW + 2 * PAD], mid_[2 * PAD][MW + 2 * PAD];                                     /* brightness (4 x) of the rows being worked on, before they change; the rows where the halves meet */
static u8 noise[16][512 + 16];
typedef float tile[ROWS][ROWS]; static struct { tile a, b, c, d, e, f, t; float o[F][F]; s16 d16[F + 16], q[10][F + 2 * PAD]; } X[2];      /* room for each half */
static inline void copy(s16 *restrict o, const s16 *restrict q, int n) { for (int i = 0; i < n; i++) o[i] = q[i]; }

static inline float ramp(float x, float a, float b) { float t = (x - a) / (b - a); return t < 0 ? 0 : t > 1 ? 1 : t; }

/** brightness x 4 = r + 2 g + b of row y (outside: mirrored) */
static void luma(int y, s16 *restrict o) {
    y = y < 0 ? -y : y >= J.h ? 2 * J.h - 2 - y : y; const u8 *restrict p = J.p + (i64)y * J.ys; const int xs = J.xs, w = J.w; o += PAD; int x = 0;
#ifdef __aarch64__
    if (xs == 3) for (; x + 16 <= w; x += 16) {
        const uint8x16x3_t v = vld3q_u8(p + 3 * x); const uint16x8_t a = vaddl_u8(vget_low_u8(v.val[0]), vget_low_u8(v.val[2])), b = vaddl_high_u8(v.val[0], v.val[2]);
        vst1q_s16(o + x, vreinterpretq_s16_u16(vaddq_u16(a, vshll_n_u8(vget_low_u8(v.val[1]), 1)))); vst1q_s16(o + x + 8, vreinterpretq_s16_u16(vaddq_u16(b, vshll_high_n_u8(v.val[1], 1))));
    }
#endif
    for (; x < w; x++) o[x] = (s16)(p[x * xs] + 2 * p[x * xs + 1] + p[x * xs + 2]);
    for (int i = 1; i <= PAD; i++) { o[-i] = o[i]; o[w - 1 + i] = o[w - 1 - i]; }
}

/** one field: energies of blocks of 8 x 8, a quarter of them */
static void ask(int fx, int fy, int half) {
    static const float C8[8] = {1, -.70710678f, 0, .70710678f, -1, .70710678f, 0, -.70710678f}, S8[8] = {0, .70710678f, -1, .70710678f, 0, -.70710678f, 1, -.70710678f};      /* 3 / 8 of a turn per pixel */
    static const float C1[8] = {1, .70710678f, 0, -.70710678f, -1, -.70710678f, 0, .70710678f}, S1[8] = {0, .70710678f, 1, .70710678f, 0, -.70710678f, -1, -.70710678f};      /* 1 / 8 */
    float e[KINDS] = {0}, c[KINDS] = {0}; int n = 0; s16 (*a)[F + 2 * PAD] = X[half].q;
    for (int by = 0; by < F / 16; by++) {
        const int y0 = fy * F + 16 * by + 8 * (fx & 1); if (y0 < 1 || y0 + 9 > J.h) continue;
        for (int j = 0; j < 10; j++) {
            const u8 *p = J.p + (i64)(y0 - 1 + j) * J.ys + (i64)(fx * F) * J.xs; const int m = J.w - fx * F < F + 2 ? J.w - fx * F : F + 2, xs = J.xs; for (int x = 0; x < m; x++) a[j][x] = (s16)(p[x * xs] + 2 * p[x * xs + 1] + p[x * xs + 2]); for (int x = m; x < F + 2; x++) a[j][x] = a[j][m - 1];
        }
        for (int bx = 0; bx < F / 16; bx++) {
            const int x0 = 16 * bx + 8 * (by & 1); if (fx * F + x0 + 9 > J.w || (x0 == 0)) continue; float d[8][8], s = 0;
            for (int j = 0; j < 8; j++) for (int i = 0; i < 8; i++) { const s16 *q = a[j + 1] + x0 + i, *u = a[j] + x0 + i, *v = a[j + 2] + x0 + i; d[j][i] = 4 * q[0] - q[-1] - q[1] - u[0] - v[0]; s += q[0]; }
            if (s < 64 * 4 * 16) continue;                                                             /* black: nothing to be seen */
            float t[6][2] = {{0}}, v5 = 0, h5 = 0;                                                     /* 3/8 across, 3/8 down, and the two by two places near the diagonals */
            float da[2] = {0}, db[2] = {0};
            for (int j = 0; j < 8; j++) for (int i = 0; i < 8; i++) {
                const float z = d[j][i]; v5 += i & 1 ? -z : z; h5 += j & 1 ? -z : z; t[0][0] += z * C8[i]; t[0][1] += z * S8[i]; t[1][0] += z * C8[j]; t[1][1] += z * S8[j];
                const int k = (i + j) & 3, l = (i - j) & 3; da[0] += k == 0 ? z : k == 2 ? -z : 0; da[1] += k == 1 ? z : k == 3 ? -z : 0; db[0] += l == 0 ? z : l == 2 ? -z : 0; db[1] += l == 1 ? z : l == 3 ? -z : 0;
                const float ci = C8[i], si = S8[i], cj = C1[j], sj = S1[j], ck = C1[i], sk = S1[i], cl = C8[j], sl = S8[j];
                t[2][0] += z * (ci * cj - si * sj); t[2][1] += z * (si * cj + ci * sj); t[3][0] += z * (ci * cj + si * sj); t[3][1] += z * (si * cj - ci * sj);
                t[4][0] += z * (ck * cl - sk * sl); t[4][1] += z * (sk * cl + ck * sl); t[5][0] += z * (ck * cl + sk * sl); t[5][1] += z * (sk * cl - ck * sl);
            }
#define SQ(q) ((q)[0] * (q)[0] + (q)[1] * (q)[1])
            /* the first filter lets through: 4 at (1/2, 0), 3.414 at (3/8, 0), 4 at (1/4, 1/4) and 4 at (3/8, 1/8) */
            e[COL] += v5 * v5; e[ROW] += h5 * h5; c[COL] += SQ(t[0]) * 1.3726f; c[ROW] += SQ(t[1]) * 1.3726f; e[DIA] += SQ(da); e[DIB] += SQ(db); c[DIA] += (SQ(t[2]) + SQ(t[4])) * .5f; c[DIB] += (SQ(t[3]) + SQ(t[5])) * .5f; n++;
        }
    }
    for (int k = 0; k < KINDS; k++) R[k][fy][fx] = n > 12 ? e[k] / (c[k] + 400.f * n) : 0;            /* 400: a trace, so that a flat white field asks for nothing */
}

/** -> thousandths of the picture that change */
static int plan(void) {
    float all = 0; int sure = 0; for (int y = 0; y < J.fh; y++) for (int x = 0; x < J.fw; x++) sure += R[COL][y][x] > 1.3f || R[ROW][y][x] > 1.3f;
    const float g = ramp((float)sure / (J.fw * J.fh), .1f, .25f);                                     /* a picture with the grid in many fields has it everywhere, only weaker */
    for (int k = 0; k < KINDS; k++) for (int y = 0; y < J.fh; y++) for (int x = 0; x < J.fw; x++) {
        float s = 0; int n = 0; for (int j = y - 1; j < y + 2; j++) for (int i = x - 1; i < x + 2; i++) if (j >= 0 && j < J.fh && i >= 0 && i < J.fw) { const float r = R[k][j][i]; s += r > 6 ? 6 : r; n++; }
        const float r = .5f * (R[k][y][x] > 6 ? 6 : R[k][y][x]) + .5f * s / n; K[k][y][x] = k < DIA ? ramp(r, 1.15f - .5f * g, 1.6f - .65f * g) : ramp(r, 1.5f - .3f * g, 2.2f - .5f * g); all += k < DIA ? K[k][y][x] : 0;
    }
    return (int)(all * 500 / (J.fw * J.fh));
}

/* smooth weights, sum 1: across the lines (narrow) and along them */
static const float A[4] = {.3325f, .2350f, .0829f, .0159f};                                         /* 1.2 pixels */
static const float B[7] = {.1597f, .1474f, .1160f, .0777f, .0444f, .0216f, .0090f};                  /* 2.5 pixels; .1597 + 2 x the others */
static const float D[7] = {.1995f, .1761f, .1210f, .0648f, .0270f, .0087f, .0022f};                  /* 2 pixels */

/** a field and its rim: Y in, what goes off comes out in o (quarters of a level) */
static void work(const s16 *y0, int stride, const float *kc, float (*restrict o)[F], int half) {
    float (*restrict Y)[ROWS] = X[half].a, (*restrict T)[ROWS] = X[half].b, (*restrict U)[ROWS] = X[half].c, (*restrict V)[ROWS] = X[half].d; const int N = ROWS;
    for (int j = 0; j < N; j++) { const s16 *q = y0 + (i64)j * stride; for (int i = 0; i < N; i++) Y[j][i] = q[i]; }
    if (kc[COL]) {                                                                                    /* (y - (1 2 1) / 4) x (+ - + -), smooth = one filter with changing signs */
        for (int j = 0; j < N; j++) { const float *restrict q = Y[j]; float *restrict t = U[j]; t[0] = t[N - 1] = 0; for (int i = 1; i < N - 1; i++) t[i] = .5f * q[i] - .25f * (q[i - 1] + q[i + 1]); }
        for (int j = 0; j < N; j++) { const float *restrict q = U[j]; float *restrict t = T[j]; for (int i = 4; i < N - 4; i++) t[i] = A[0] * q[i] - A[1] * (q[i - 1] + q[i + 1]) + A[2] * (q[i - 2] + q[i + 2]) - A[3] * (q[i - 3] + q[i + 3]); }
        for (int j = PAD; j < N - PAD; j++) for (int i = 0; i < F; i++) { const int x = i + PAD; float s = B[0] * T[j][x]; for (int k = 1; k < 7; k++) s += B[k] * (T[j - k][x] + T[j + k][x]); o[j - PAD][i] += s * kc[COL]; }
    }
    if (kc[ROW]) {
        for (int j = 1; j < N - 1; j++) { const float *restrict q = Y[j], *restrict u = Y[j - 1], *restrict v = Y[j + 1]; float *restrict t = U[j]; for (int i = 0; i < N; i++) t[i] = .5f * q[i] - .25f * (u[i] + v[i]); }
        for (int j = 4; j < N - 4; j++) { float *restrict t = T[j]; const float *restrict q = U[j]; for (int i = 0; i < N; i++) t[i] = A[0] * q[i] - A[1] * (U[j - 1][i] + U[j + 1][i]) + A[2] * (U[j - 2][i] + U[j + 2][i]) - A[3] * (U[j - 3][i] + U[j + 3][i]); }
        for (int j = PAD; j < N - PAD; j++) { const float *restrict t = T[j]; for (int i = 0; i < F; i++) { const int x = i + PAD; float s = B[0] * t[x]; for (int k = 1; k < 7; k++) s += B[k] * (t[x - k] + t[x + k]); o[j - PAD][i] += s * kc[ROW]; } }
    }
    if (!kc[DIA] && !kc[DIB]) return;
    for (int j = 1; j < N - 1; j++) for (int i = 1; i < N - 1; i++) U[j][i] = .5f * Y[j][i] - .125f * (Y[j][i - 1] + Y[j][i + 1] + Y[j - 1][i] + Y[j + 1][i]);      /* 1/2 of what is at (1/4, 1/4), so twice below */
    for (int k = DIA; k <= DIB; k++) if (kc[k]) for (int q = 0; q < 2; q++) {                           /* the cosine and the sine of the rhythm */
        static const float W[2][4] = {{1, 0, -1, 0}, {0, 1, 0, -1}}; const float *w = W[q];
        for (int j = 1; j < N - 1; j++) for (int i = 1; i < N - 1; i++) V[j][i] = U[j][i] * w[(k == DIA ? i + j : i - j) & 3];
        for (int j = 1; j < N - 1; j++) for (int i = 7; i < N - 7; i++) { float s = D[0] * V[j][i]; for (int m = 1; m < 7; m++) s += D[m] * (V[j][i - m] + V[j][i + m]); T[j][i] = s; }
        for (int j = PAD; j < N - PAD; j++) for (int i = 0; i < F; i++) { const int x = i + PAD; float s = D[0] * T[j][x]; for (int m = 1; m < 7; m++) s += D[m] * (T[j - m][x] + T[j + m][x]); o[j - PAD][i] += 4 * s * w[(k == DIA ? x + j : x - j) & 3] * kc[k]; }
    }
}

static const float G1[4] = {0.49868f, 0.22831f, 0.02191f, 0.00044f}, G2[6] = {0.24946f, 0.20520f, 0.11421f, 0.04301f, 0.01096f, 0.00189f}, G3[9] = {0.12563f, 0.11964f, 0.10334f, 0.08095f, 0.05752f, 0.03706f, 0.02166f, 0.01148f, 0.00552f};                       /* 0.8, 1.6, 3.2 pixels */

/** smooth a field and its rim: r = how far the smooth weights g go, e = how much rim is needed after it */
static void smooth(float (*restrict in)[ROWS], float (*restrict out)[ROWS], float (*restrict t)[ROWS], const float *g, int r, int e) {
    const int a = PAD - e, z = ROWS - PAD + e;
    for (int j = a - r < 0 ? 0 : a - r; j < (z + r > ROWS ? ROWS : z + r); j++) { const float *restrict q = in[j]; float *restrict o = t[j]; for (int i = a; i < z; i++) o[i] = g[0] * q[i]; for (int k = 1; k <= r; k++) for (int i = a; i < z; i++) o[i] += g[k] * (q[i - k] + q[i + k]); }
    for (int j = a; j < z; j++) { float *restrict o = out[j]; for (int i = a; i < z; i++) o[i] = g[0] * t[j][i]; for (int k = 1; k <= r; k++) { const float *restrict u = t[j - k], *restrict v = t[j + k]; for (int i = a; i < z; i++) o[i] += g[k] * (u[i] + v[i]); } }
}

/** a field and its rim: Y in, what goes off comes out in o (quarters of a level) */
static void sharp(const s16 *y0, int stride, float k, float (*restrict o)[F], int half) {
    float (*restrict Y)[ROWS] = X[half].a, (*restrict a)[ROWS] = X[half].b, (*restrict b)[ROWS] = X[half].c, (*restrict c)[ROWS] = X[half].d, (*restrict lo)[ROWS] = X[half].e, (*restrict hi)[ROWS] = X[half].f, (*t)[ROWS] = X[half].t;
    for (int j = 0; j < ROWS; j++) { const s16 *q = y0 + (i64)j * stride; for (int i = 0; i < ROWS; i++) Y[j][i] = q[i]; }
    smooth(Y, a, t, G1, 3, 2); smooth(Y, b, t, G2, 5, 0); smooth(Y, c, t, G3, 8, 0);
    for (int j = PAD - 2; j < ROWS - PAD + 2; j++) for (int i = PAD; i < ROWS - PAD; i++) {                 /* darkest and brightest of 5 x 5 */
        const float *q = a[j] + i; float l = q[-2], h = q[-2]; for (int m = -1; m < 3; m++) { l = l < q[m] ? l : q[m]; h = h > q[m] ? h : q[m]; } lo[j][i] = l; hi[j][i] = h;
    }
    for (int j = PAD; j < ROWS - PAD; j++) { const float *restrict q = Y[j], *restrict g1 = a[j], *restrict g2 = b[j], *restrict g3 = c[j]; float *restrict r = o[j - PAD];
        for (int i = PAD; i < ROWS - PAD; i++) {
            float l = lo[j - 2][i], h = hi[j - 2][i]; for (int m = -1; m < 3; m++) { const float u = lo[j + m][i], v = hi[j + m][i]; l = l < u ? l : u; h = h > v ? h : v; }
            const float m = .15f * (h - l) + 4, y = q[i]; float z = y - .68f * (y - g1[i]) + k * (1.02f * (g1[i] - g2[i]) + 1.03f * (g2[i] - g3[i])); z = z < l - m ? l - m : z > h + m ? h + m : z; r[i - PAD] = y - z;
        }
    }
}

/** 16 pixels: d = 128ths of a level that go off all three colours */
static inline void some(u8 *q, int n, const s16 *d, const u8 *t) {
#ifdef __aarch64__
    if (J.xs == 3 && n == 16) {
        uint8x16x3_t p = vld3q_u8(q); const uint8x16_t z = vld1q_u8(t);
        const int16x8_t a = vshrq_n_s16(vaddq_s16(vld1q_s16(d), vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(z)))), 7), b = vshrq_n_s16(vaddq_s16(vld1q_s16(d + 8), vreinterpretq_s16_u16(vmovl_u8(vget_high_u8(z)))), 7);
        for (int c = 0; c < 3; c++) p.val[c] = vcombine_u8(vqmovun_s16(vsubq_s16(vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(p.val[c]))), a)), vqmovun_s16(vsubq_s16(vreinterpretq_s16_u16(vmovl_u8(vget_high_u8(p.val[c]))), b)));
        vst3q_u8(q, p); return;
    }
#endif
    for (int i = 0; i < n; i++, q += J.xs) { const int v = (d[i] + t[i]) >> 7; for (int c = 0; c < 3; c++) { const int x = q[c] - v; q[c] = (u8)(x < 0 ? 0 : x > 255 ? 255 : x); } }
}

/** fields fy0 .. fy1 - 1 -> pixels / 1024 gone over */
static int apply(int half, int fy0, int fy1, float power) {
    s16 (*l)[MW + 2 * PAD] = L[half]; int n = 0; float (*restrict o)[F] = X[half].o; s16 *d = X[half].d16;
    for (int fy = fy0; fy < fy1; fy++) {
        const int y0 = fy * F, y1 = fy == J.fh - 1 ? J.h : (fy + 1) * F;                                /* the last field takes what is left of the picture */
        for (int yy = y0; yy < y1; yy += F) {
            for (int j = 0; j < ROWS; j++) {
                const int y = yy - PAD + j;
                if (j < 2 * PAD && !(yy == fy0 * F)) { copy(l[j], l[j + F], MW + 2 * PAD); continue; }              /* rows of the piece above, as they were */
                if (y >= J.h / 2 / F * F - PAD && y < J.h / 2 / F * F + PAD && J.lit) { copy(l[j], mid_[y - (J.h / 2 / F * F - PAD)], MW + 2 * PAD); continue; }
                luma(y, l[j]);
            }
            for (int xx = 0; xx < J.w; xx += F) {
                const int fx = xx / F < J.fw ? xx / F : J.fw - 1; float kc[KINDS], most = 0; for (int k = 0; k < KINDS; k++) { kc[k] = K[k][fy][fx]; most = kc[k] > most ? kc[k] : most; } if (power == 0 && most <= 0) continue;
                const int m = J.w - xx < F ? J.w - xx : F, r = J.h - yy < F ? J.h - yy : F; const int x0 = m < F ? J.w - F : xx;               /* the last column of fields: moved to the left, so that it is whole */
                for (int j = 0; j < F; j++) for (int i = 0; i < F; i++) o[j][i] = 0; if (power > 0) sharp(l[0] + x0, MW + 2 * PAD, power, o, half); else work(l[0] + x0, MW + 2 * PAD, kc, o, half);
                for (int j = 0; j < r && yy + j < y1; j++) {
                    const float *restrict q = o[j] + (xx - x0); for (int i = 0; i < m; i++) { float v = q[i] * 32; v = v > 8000 ? 8000 : v < -8000 ? -8000 : v; d[i] = (s16)(s32)v; }
                    u8 *p = J.p + (i64)(yy + j) * J.ys + (i64)xx * J.xs; const u8 *t = noise[(yy + j) & 15] + (((yy + j) * 37 >> 4 & 31) << 4) % 256;
                    for (int i = 0; i < m; i += 16) some(p + (i64)i * J.xs, m - i < 16 ? m - i : 16, d + i, t + i % 256);
                }
                n += r * m >> 10;
            }
        }
    }
    return n;
}

JNI(int, start)(void *env, void *cls, i64 p, int w, int h, int xs, int ys, int cs) {
    (void)env; (void)cls; if (!p || w < 2 * F || h < 2 * F || w > MW - F || h > MW - F || !(xs == 3 || xs == 4) || cs != 1 || ys < w * xs) return 1;
    J.p = (u8 *)p; J.w = w; J.h = h; J.xs = xs; J.ys = ys; J.fw = w / F; J.fh = h / F;
    u32 z = 88172645u; for (int y = 0; y < 16; y++) for (int x = 0; x < 512 + 16; x++) { z ^= z << 13; z ^= z >> 17; z ^= z << 5; noise[y][x] = z >> 25; }
    const int m = h / 2 / F * F; J.lit = 0; for (int j = 0; j < 2 * PAD; j++) luma(m - PAD + j, mid_[j]); J.lit = 1; return 0;
}
/** k 0 ask (two halves), 1 plan -> thousandths of the fields, 2 apply (two halves) -> pixels / 1024 */
JNI(int, step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; if (!J.p) return 0; const int m = J.h / 2 / F;
    if (k == 0) { for (int y = half ? m : 0; y < (half ? J.fh : m); y++) for (int x = 0; x < J.fw; x++) ask(x, y, half); return 1; }
    if (k == 1) return plan();
    return half ? apply(1, m, J.fh, 0) : apply(0, 0, m, 0);
}
/** power in hundredths; -1 before the halves: notes the rows where they meet, as they are now */
JNI(int, sharpen)(void *env, void *cls, int power, int half) {
    (void)env; (void)cls; if (!J.p) return 0; const int m = J.h / 2 / F; if (half < 0) { J.lit = 0; for (int j = 0; j < 2 * PAD; j++) luma(m * F - PAD + j, mid_[j]); J.lit = 1; return 1; }
    return half ? apply(1, m, J.fh, power * .01f) : apply(0, 0, m, power * .01f);
}
/** for the tests */
JNI(int, ratio)(void *env, void *cls, int k, int y, int x) { (void)env; (void)cls; return (int)(R[k][y][x] * 100); }
