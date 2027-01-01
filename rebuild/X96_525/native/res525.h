/* X96_525 (own code): the last step of merge 1 (GCam's Sabre) for quad frames.
 *
 * What GCam does. The merge gives every place its own number of frames: where something moved (people, cars, twigs, water) only one to three of the 17 fit. Its last step, "ResolveSabre", does not trust such places: under 4 frames it
 * takes away, under 3 completely, two of the three merged colours of every pixel and makes them again out of the neighbours, a demosaic for an ordinary Bayer sensor (kernel_params.demosaic_blend_start 3, demosaic_blend_end 4). In a quad
 * frame a pixel's neighbour has the same colour, so the colours that this demosaic keeps are not the ones that were measured there: detail goes; green, yellow and pink edges and a woven pattern come.
 *
 * What is done instead, for quad frames only (GR1; SR and 12 MP stay with GCam's way):
 *  1. GCam's demosaic is left out (res525.c gives it limits that no place is under). The merge itself is made for quad and gives all three colours at every pixel.
 *  2. What is still wrong in places with few frames is their colour: in a quad frame red and blue come in pairs, two pixels with, two without. The brightness, .15 red + .7 green + .15 blue, stays as merged. The colour, red and blue as
 *     ratios to it, is made new out of the neighbourhood: in 12 x 12 pixels the line that tells the ratio by the (logarithm of the) brightness, 3 x 3 such windows averaged, a guided filter. Stripes of a wrong colour go, borders
 *     between things of different colour and brightness stay sharp. Where one line cannot tell the colours, sparks and little lights of many colours side by side, the merged ones stay. The idea to refit the colour where frames are missing is from RawLens' LK-R v2 (github.com/matthew777777/lucas-kanade-burst-sr, LostFrameChroma), the owner's
 *     hint of 31 Dec; none of its code is used.
 *     Fully up to 3 frames, less up to 6, nothing from there on: what stands still is not touched (with fewer than 12 frames: a quarter and half of them). Burnt pixels stay as they are and give no colour to the others. In the
 *     deepest dark, where there is nothing but noise, the colours stay as merged too: with one colour for all the noise would only be seen better.
 *  3. The finish takes out as much grain as the number of frames says. In these places it is told a little more, by day 1.1 times, in little light 1.3 times, and with 2 or 3 frames, where the demosaic smeared the grain until now, 0.2
 *     on top: then moving things have about the grain of what stands still around them.
 *
 * On a desk with GCam's own merge, last step and finish, 13 pieces of the owner's photos turned back into quad frames: numbers in READMEX96_525.md. */
#ifndef RES525_H
#define RES525_H
typedef _Float16 half;
enum { CELL = 4, FAR = 3, SUMS = 8, FITS = 7, PIECE = 64, WIDE525 = 16384, HIGH525 = 256,      /* sums are kept for cells of 4 x 4 pixels; a pixel's colour comes from 3 cells around at most; bands of 256 rows, only pieces of 64 pixels that need it */
    RS = 8, RF = 8, RA = 4 };                                                          /* rows of cells that are kept: sums, lines, averaged lines */
#define LIFT525 .015f                                                                  /* keeps the ratio calm in the dark; white of the first frame = 1 */
#define BURNT525 .95f                                                                  /* of the white of the RAW */
#define SOFT525 .03f                                                                   /* brightness that varies less than this (square of a factor 2^x) tells nothing about the colour */
#define MOST525 6.6f                                                                   /* a pure colour: 1 / .15 */
#define OTHER525 .2f                                                                   /* one frame: ratios that lie farther than this (mean square) from the line are colours of their own; with n frames, less noise and less false colour, n times less */
#define NOISY525 .03f                                                                  /* and in the dark, where the ratio is noisy, more: .2 + .03 / brightness */

/** the merged picture: red, green, blue (white balance in, 1 = white of the first frame), share of the frames that count there; the next row is `row` values further. top: where a colour is burnt;
 *  grain: how much more grain the finish is told; none: from so many frames on nothing is done, slope: 1 / (none - full) */
struct merged { half *p; int w, h; long row; float frames, top[3], grain, none, slope; };
struct count525 { long few, calm; };                                                   /* pixels under 4 frames (GCam's demosaic would have been there), pixels whose colour was made new */

static inline void limits525(struct merged *m) { float n = .5f * m->frames; if (n > 6) n = 6; m->none = n; m->slope = 2 / n; }
/** how much of the step, by the number of frames that count there */
static inline float much525(const struct merged *m, float n) { float k = (m->none - n) * m->slope; k = k > 0 ? k : 0; return k < 1 ? k : 1; }
/** s: GCam's own number for how sharp its demosaic is, it follows how clean the first frame is: 0 up to 5 times the noise, 0.5 at 20 times */
static inline float grain525(float s) { s = s > 0 ? s : 0; s = s < .5f ? s : .5f; return .3f - .36f * s; }
/** how much more grain the finish is told, k: how much of the step, light: 0 in the deepest dark */
static inline float more525(const struct merged *m, float n, float k, float light) { float a = n - 1, b = (5 - n) * .5f, t = a < b ? a : b; t = t > 0 ? t : 0; t = t < 1 ? t : 1; return 1 + k * (m->grain + .2f * t + .5f * (1 - light)); }
/** the logarithm to the base 2 in straight pieces between the powers of two: the number's own bits */
static inline float log525(float y) { union { float f; int i; } q; q.f = y > 1e-4f ? y : 1e-4f; return (float)q.i * 1.1920929e-7f - 127.f; }
static inline float back525(float l) { union { float f; int i; } q; q.i = (int)((l + 127.f) * 8388608.f); return q.f; }

#ifdef __aarch64__
#include <arm_neon.h>
static void split525(const half *s, int n, float *r, float *g, float *b, float *a) {
    int x = 0; float *o[4] = {r, g, b, a};
    for (; x + 8 <= n; x += 8) { float16x8x4_t q = vld4q_f16((const float16_t *)s + 4L * x); for (int c = 0; c < 4; c++) { vst1q_f32(o[c] + x, vcvt_f32_f16(vget_low_f16(q.val[c]))); vst1q_f32(o[c] + x + 4, vcvt_high_f32_f16(q.val[c])); } }
    for (; x < n; x++) for (int c = 0; c < 4; c++) o[c][x] = s[4L * x + c];
}
static void join525(half *s, int n, const float *r, const float *g, const float *b, const float *a) {
    int x = 0; const float *o[4] = {r, g, b, a};
    for (; x + 8 <= n; x += 8) { float16x8x4_t q; for (int c = 0; c < 4; c++) q.val[c] = vcvt_high_f16_f32(vcvt_f16_f32(vld1q_f32(o[c] + x)), vld1q_f32(o[c] + x + 4)); vst4q_f16((float16_t *)s + 4L * x, q); }
    for (; x < n; x++) for (int c = 0; c < 4; c++) s[4L * x + c] = (half)o[c][x];
}
#else
static void split525(const half *s, int n, float *r, float *g, float *b, float *a) { for (long x = 0; x < n; x++) { r[x] = s[4 * x]; g[x] = s[4 * x + 1]; b[x] = s[4 * x + 2]; a[x] = s[4 * x + 3]; } }
static void join525(half *s, int n, const float *r, const float *g, const float *b, const float *a) { for (long x = 0; x < n; x++) { s[4 * x] = (half)r[x]; s[4 * x + 1] = (half)g[x]; s[4 * x + 2] = (half)b[x]; s[4 * x + 3] = (half)a[x]; } }
#endif

/** cells in a row of the picture; numbers in a row, for a whole row of cells and what is needed on both sides of it */
static inline int cells525(int w) { return (w + CELL - 1) / CELL; }
static inline long wide525(int w) { return cells525(w) + 2 * FAR + 10; }
/** room for one band, in floats: the rows that are kept, and 24 rows of pixels to work in */
enum { ROWS525 = 24 };
static inline long room525(int w) { return wide525(w) * (RS * SUMS + RF * FITS + RA * FITS + 1) + (long)ROWS525 * (w + 48); }
/** the sums of one row of cells, a to b (inside the picture): how many of its 4 squares of 2 x 2 pixels count, then logarithm of the brightness, its square, red, red x logarithm, blue, blue x logarithm (red and blue as ratios), their squares.
 *  With 1 to 3 frames red and blue are softer than green: a dark twig before a bright sky would be told red and blue against its own brightness, and get purple. So the brightness is made as soft there (0.05, 0.1, 0.15 from the neighbours).
 *  o: SUMS rows, `wide` apart, first for cell a. t: ROWS525 rows of w + 48 */
static void sums525(const struct merged *m, int j, int a, int b, float *o, long wide, float *t) {
    int l = a * CELL, r = b * CELL, e = (b - a) * CELL; long s = m->w + 48; float *restrict R = t + 8, *restrict G = R + s, *restrict B = G + s, *restrict A = B + s, *Y = A + s, *W = Y + 6 * s, *U = W + 6 * s, *V = U + 2 * s, *Q = V + 2 * s; const float tr = m->top[0], tg = m->top[1], tb = m->top[2], N = m->frames;
    int L = l - 1 < 0 ? 0 : l - 1, E = r + 1 > m->w ? m->w : r + 1;                   /* one pixel more on both sides, inside the picture */
    for (int k = 0; k < SUMS; k++) for (int i = 0; i < b - a; i++) o[k * wide + i] = 0;
    for (int k = 0; k < 6; k++) {
        int y = j * CELL + k - 1; y = y < 0 ? 0 : y >= m->h ? m->h - 1 : y; int d = L - l; split525(m->p + y * m->row + 4L * L, E - L, R + d, G + d, B + d, A + d); if (d == 0) { R[-1] = R[0]; G[-1] = G[0]; B[-1] = B[0]; A[-1] = A[0]; }
        for (int x = E - l; x <= e; x++) { R[x] = R[E - l - 1]; G[x] = G[E - l - 1]; B[x] = B[E - l - 1]; A[x] = A[E - l - 1]; }
        float *restrict yy = Y + k * s, *restrict w = W + k * s; for (int x = -1; x <= e; x++) { yy[x] = .15f * R[x] + .7f * G[x] + .15f * B[x]; int ok = (R[x] < tr) & (G[x] < tg) & (B[x] < tb); w[x] = ok ? 1.f : 0.f; }
        if (k > 0 && k < 5) { int q = (k - 1) / 2; float *restrict u = U + q * s, *restrict v = V + q * s, *restrict n = Q + q * s; if (k & 1) for (int x = 0; x < e; x++) { u[x] = R[x]; v[x] = B[x]; n[x] = A[x]; } else for (int x = 0; x < e; x++) { u[x] += R[x]; v[x] += B[x]; n[x] += A[x]; } }
    }
    for (int q = 0; q < 2; q++) {
        const float *restrict y0 = Y + 2 * q * s, *restrict y1 = y0 + s, *restrict y2 = y1 + s, *restrict y3 = y2 + s, *restrict w0 = W + 2 * q * s, *restrict w1 = w0 + s, *restrict w2 = w1 + s, *restrict w3 = w2 + s, *restrict u_ = U + q * s, *restrict v_ = V + q * s, *restrict n_ = Q + q * s;
        float *restrict in = R, *restrict up = B, *restrict ok_ = A;                    /* the two rows in the middle together, the two outer ones together, whether all four count */
        for (int x = -1; x <= e; x++) { in[x] = y1[x] + y2[x]; up[x] = y0[x] + y3[x]; ok_[x] = w0[x] * w1[x] * w2[x] * w3[x]; }
        for (int h = 0; h < 2; h++) { float *restrict S0 = o, *restrict S1 = o + wide, *restrict S2 = o + 2 * wide, *restrict S3 = o + 3 * wide, *restrict S4 = o + 4 * wide, *restrict S5 = o + 5 * wide, *restrict S6 = o + 6 * wide, *restrict S7 = o + 7 * wide;
            for (int i = 0; i < b - a; i++) {
                int x = CELL * i + 2 * h; float k = .2f - .0125f * N * (n_[x] + n_[x + 1]); k = k > 0 ? k : 0;      /* .05 x (4 - frames) */
                float y = ((1 - k) * (1 - k) * (in[x] + in[x + 1]) + k * (1 - k) * (in[x - 1] + in[x + 2] + up[x] + up[x + 1]) + k * k * (up[x - 1] + up[x + 2])) * .25f + LIFT525, d = 1 / (y > LIFT525 / 4 ? y : LIFT525 / 4), u = ((u_[x] + u_[x + 1]) * .25f + LIFT525) * d, v = ((v_[x] + v_[x + 1]) * .25f + LIFT525) * d, g = log525(y);
                int ok = (ok_[x - 1] * ok_[x] * ok_[x + 1] * ok_[x + 2] > 0) & (y > LIFT525 / 4) & (u > -1) & (v > -1) & (u < 8) & (v < 8) & (y < 1e4f); float w = ok ? 1.f : 0.f; u = ok ? u : 0.f; v = ok ? v : 0.f; g = ok ? g : 0.f;
                S0[i] += w; S1[i] += g; S2[i] += g * g; S3[i] += u; S4[i] += u * g; S5[i] += v; S6[i] += v * g; S7[i] += u * u + v * v;
            } }
    }
}
/* the work on one piece: columns of cells a to b (b not in it); rows of numbers start at cell a - FAR */
struct piece { const struct merged *m; int y0, y1, a, b, cw, ch; long wide; const float *up, *down; long gap; float *s, *f, *v, *row, *t; int hs[RS], hf[RF], hv[RA]; };      /* up, down: what border525 gave for the border over and under the band */
/** sums of a row of cells, from a - FAR to b + FAR; those of the 3 rows over and under a border between two bands were made before anything was changed */
static const float *sum_(struct piece *p, int j) {
    j = j < 0 ? 0 : j >= p->ch ? p->ch - 1 : j; float *o = p->s + (j % RS) * SUMS * p->wide; if (p->hs[j % RS] == j) return o; p->hs[j % RS] = j;
    int l = p->a - FAR, r = p->b + FAR, L = l < 0 ? 0 : l, R = r > p->cw ? p->cw : r, j0 = p->y0 / CELL, j1 = j0 + HIGH525 / CELL; const float *q = j < j0 + FAR ? p->up + (j - j0 + FAR) * SUMS * p->gap : j >= j1 - FAR ? p->down + (j - j1 + FAR) * SUMS * p->gap : 0;
    if (q) for (int k = 0; k < SUMS; k++) for (int i = L; i < R; i++) o[k * p->wide + i - l] = q[k * p->gap + i]; else sums525(p->m, j, L, R, o + (L - l), p->wide, p->t);
    for (int k = 0; k < SUMS; k++) { float *z = o + k * p->wide; for (int i = l; i < L; i++) z[i - l] = z[L - l]; for (int i = R; i < r; i++) z[i - l] = z[R - 1 - l]; } return o;
}
/** the lines of a row of windows of 3 x 3 cells: red = a x logarithm + b, blue the same, what they leave over (mean square), 1, the mean logarithm; with fewer than 4 of 36 squares that count nothing. From a - FAR + 1 to b + FAR - 1 */
static const float *fit_(struct piece *p, int j) {
    j = j < 0 ? 0 : j >= p->ch ? p->ch - 1 : j; float *o = p->f + (j % RF) * FITS * p->wide; if (p->hf[j % RF] == j) return o; const float *u = sum_(p, j - 1), *c = sum_(p, j), *d = sum_(p, j + 1); p->hf[j % RF] = j; long w = p->wide; int n = p->b - p->a + 2 * FAR; float *t = p->t;
    for (int k = 0; k < SUMS; k++) { const float *restrict U = u + k * w, *restrict C = c + k * w, *restrict D = d + k * w; float *restrict T = t + k * w; for (int i = 0; i < n; i++) T[i] = U[i] + C[i] + D[i]; }
    float *restrict a1 = o, *restrict b1 = o + w, *restrict a2 = o + 2 * w, *restrict b2 = o + 3 * w, *restrict r2 = o + 4 * w, *restrict w1 = o + 5 * w, *restrict g1 = o + 6 * w;
    for (int i = 1; i < n - 1; i++) {
#define S525(k) (t[k * w + i - 1] + t[k * w + i] + t[k * w + i + 1])
        float N = S525(0), q = 1 / (N > 1 ? N : 1), g = S525(1) * q, z = S525(2) * q - g * g, u_ = S525(3) * q, v_ = S525(5) * q; z = 1 / ((z > 0 ? z : 0) + SOFT525); float cu = S525(4) * q - g * u_, cv = S525(6) * q - g * v_, A = cu * z, B = cv * z, e = S525(7) * q - u_ * u_ - v_ * v_ - A * cu - B * cv; int ok = N > 3.5f;
        a1[i] = ok ? A : 0.f; b1[i] = ok ? u_ - A * g : 0.f; a2[i] = ok ? B : 0.f; b2[i] = ok ? v_ - B * g : 0.f; r2[i] = (ok & (e > 0)) ? e : 0.f; w1[i] = ok ? 1.f : 0.f; g1[i] = ok ? g : 0.f;
    }
    return o;
}
/** 3 x 3 of them averaged. From a - FAR + 2 to b + FAR - 2 */
static const float *line_(struct piece *p, int j) {
    j = j < 0 ? 0 : j >= p->ch ? p->ch - 1 : j; float *o = p->v + (j % RA) * FITS * p->wide; if (p->hv[j % RA] == j) return o; const float *u = fit_(p, j - 1), *c = fit_(p, j), *d = fit_(p, j + 1); p->hv[j % RA] = j; long w = p->wide; int n = p->b - p->a + 2 * FAR;
    for (int k = 0; k < FITS; k++) { const float *restrict U = u + k * w, *restrict C = c + k * w, *restrict D = d + k * w; float *restrict O = o + k * w, *restrict T = p->t; for (int i = 1; i < n - 1; i++) T[i] = U[i] + C[i] + D[i]; for (int i = 2; i < n - 2; i++) O[i] = (T[i - 1] + T[i] + T[i + 1]) * (1.f / 9); }
    return o;
}
/** a piece of a band, in place */
static void piece525(struct piece *p, struct count525 *c) {
    const struct merged *m = p->m; int l = p->a * CELL, e = p->b * CELL, n; if (e > m->w) e = m->w; n = e - l; long s = m->w + 48, w = p->wide; const float N = m->frames, tr = m->top[0], tg = m->top[1], tb = m->top[2]; static const float NEAR[CELL] = {.375f, .125f, .125f, .375f};
    for (int i = 0; i < RS; i++) p->hs[i] = -1; for (int i = 0; i < RF; i++) p->hf[i] = -1; for (int i = 0; i < RA; i++) p->hv[i] = -1;
    for (int j = p->y0 / CELL; j * CELL < p->y1; j++) {
        int y1 = (j + 1) * CELL; if (y1 > p->y1) y1 = p->y1; float *restrict R = p->t, *restrict G = R + s, *restrict B = G + s, *restrict A = B + s, *restrict K = A + s, *restrict O1 = K + s, *restrict O2 = O1 + s, *restrict O3 = O2 + s, *restrict O4 = O3 + s, *restrict O5 = O4 + s, *restrict O6 = O5 + s, *restrict O7 = O6 + s; const half low = (half)(m->none / N * 1.001f); int any = 0;
        for (int y = j * CELL; y < y1; y++) { const half *q = m->p + y * m->row + 4L * l + 3; for (int x = 0; x < n; x++) any |= q[4L * x] < low; } if (!any) continue;
        const float *v0 = line_(p, j - 1), *v1 = line_(p, j), *v2 = line_(p, j + 1);
        for (int y = j * CELL; y < y1; y++) {
            int t = y - j * CELL; const float *v = t < 2 ? v0 : v2, f = NEAR[t]; float *o[FITS] = {O1, O2, O3, O4, O5, O6, O7}; half *q = m->p + y * m->row + 4L * l; long few = 0, calm = 0;
            for (int k = 0; k < FITS; k++) { const float *restrict a = v1 + k * w, *restrict b = v + k * w; float *restrict z = p->row; for (int i = FAR - 1; i < p->b - p->a + FAR + 1; i++) z[i] = a[i] + f * (b[i] - a[i]); float *restrict d = o[k]; z += FAR;
                for (int i = 0; i < p->b - p->a; i++) { d[4 * i] = z[i] + .375f * (z[i - 1] - z[i]); d[4 * i + 1] = z[i] + .125f * (z[i - 1] - z[i]); d[4 * i + 2] = z[i] + .125f * (z[i + 1] - z[i]); d[4 * i + 3] = z[i] + .375f * (z[i + 1] - z[i]); } }
            split525(q, n, R, G, B, A); for (int x = 0; x < n; x++) { float k = much525(m, A[x] * N); K[x] = k; few += A[x] * N < 4; calm += k > 0; } c->few += few; c->calm += calm;
            for (int x = 0; x < n; x++) {
                float h = .15f * R[x] + .7f * G[x] + .15f * B[x] + LIFT525, g = log525(h), q_ = 1 / (O6[x] > .05f ? O6[x] : .05f), U = (O1[x] * g + O2[x]) * q_, V = (O3[x] * g + O4[x]) * q_, own = O5[x] * q_ * A[x] * N * h / (OTHER525 * h + NOISY525) - .56f; own = own > 0 ? own : 0; own = own < 1 ? own : 1; U = U > 0 ? U : 0;
                float mean = O7[x] * q_, light = (back525(mean > -10 ? mean : -10) - (LIFT525 + .001f)) * (1 / .003f); light = light > 0 ? light : 0; light = light < 1 ? light : 1;      /* the neighbourhood's light: nothing under 0.001 of white, everything from 0.004 on */
                U = U < MOST525 ? U : MOST525; V = V > 0 ? V : 0; V = V < MOST525 ? V : MOST525;
                int ok = (h > LIFT525 / 4) & (O6[x] > .05f) & (R[x] < tr) & (G[x] < tg) & (B[x] < tb) & (R[x] > -1) & (G[x] > -1) & (B[x] > -1); float k = ok ? K[x] * (1 - own) * light : 0.f, r = U * h - LIFT525, b = V * h - LIFT525, z = (1 - .15f * (U + V)) * (1 / .7f) * h - LIFT525;
                R[x] = k > 0 ? R[x] + k * (r - R[x]) : R[x]; G[x] = k > 0 ? G[x] + k * (z - G[x]) : G[x]; B[x] = k > 0 ? B[x] + k * (b - B[x]) : B[x]; A[x] = A[x] / more525(m, A[x] * N, K[x], light);
            }
            join525(q, n, R, G, B, A);
        }
    }
}
/** which pieces of a band have places with too few frames: every fourth pixel of every fourth row is looked at (GCam's own map is coarser) */
static int pieces525(const struct merged *m, int y0, int y1, unsigned char *need) {
    int n = (m->w + PIECE - 1) / PIECE, any = 0; half low = (half)(m->none / m->frames * .999f); for (int i = 0; i < n; i++) need[i] = 0;
    for (int y = y0; y < y1; y += 4) { const half *s = m->p + y * m->row + 3; for (int i = 0; i < n; i++) { if (need[i]) continue; int e = (i + 1) * PIECE; if (e > m->w) e = m->w; int no = 0; for (int x = i * PIECE; x < e; x += 4) no |= s[4L * x] < low; need[i] = no; any |= no; } }
    return any ? n : 0;
}
/** room for the sums around one border between two bands, in floats: 6 rows of cells */
static inline long gap525(int w) { return cells525(w) + 8; }
static inline long edge525(int w) { return 2L * FAR * SUMS * gap525(w); }
/** the sums of the 3 rows of cells over and under the i-th border (row 256 i), before anything is changed. t: ROWS525 rows of w + 48 */
static void border525(const struct merged *m, int i, float *edge, float *t) {
    float *o = edge + i * edge525(m->w); int j = i * (HIGH525 / CELL), ch = cells525(m->h); for (int k = -FAR; k < FAR; k++) if (j + k >= 0 && j + k < ch) sums525(m, j + k, 0, cells525(m->w), o + (k + FAR) * SUMS * gap525(m->w), gap525(m->w), t);
}
/** one band, the i-th of 256 rows. edge: what border525 gave for border 0 (the first row of the picture) to the last. t: room525 */
static void band525(const struct merged *m, int i, const float *edge, float *t, struct count525 *c) {
    unsigned char need[WIDE525 / PIECE]; int y0 = i * HIGH525, y1 = y0 + HIGH525; if (y1 > m->h) y1 = m->h; int n = pieces525(m, y0, y1, need), cw = cells525(m->w); long e = edge525(m->w), g = gap525(m->w);
    for (int k = 0; k < n; k++) if (need[k]) {
        int q = k; while (q < n && need[q]) q++; struct piece p = {m, y0, y1, k * (PIECE / CELL), q * (PIECE / CELL), cw, cells525(m->h), 0, edge + i * e, edge + (i + 1) * e, g}; if (p.b > cw) p.b = cw; p.wide = p.b - p.a + 2 * FAR + 8;
        p.s = t; p.f = p.s + RS * SUMS * p.wide; p.v = p.f + RF * FITS * p.wide; p.row = p.v + RA * FITS * p.wide; p.t = p.row + p.wide; piece525(&p, c); k = q;
    }
}
#endif
