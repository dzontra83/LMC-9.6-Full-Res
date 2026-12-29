/* X96_511 (own code): the blur taken out of the finished 200 MP picture of the 35 and the 85 mm (class X96Big511). It is fine507.h, for rows of 16320 pixels, with weights of its own.
 * Measured on his 200 MP photos of 29 Dec: an edge takes 2.9 to 3.9 pixels on the 35 mm and 3.6 to 4.4 on the 85 mm (a pixel is half as wide as at 50 MP), and vivo's camera, which puts the colours of the sensor in order itself, wipes weak textures
 * nearly out: bricks and sheet metal have 0.43 of the contrast they have in his 50 MP photos, at 4 to 6 pixels a period. So here the two bands of fineness get up to twice their contrast back, and places with weak texture count from half a level on.
 *  - The finest there is, a pattern that changes from one row or column to the next, stays exactly as strong as it was (1 2 1 is blind to it).
 *  - Only brightness is touched, all three colours by the same factor: colours stay.
 *  - look(): how much grain this photo has at which brightness, and how sharp it is already. Places with no more than grain in them stay as they are, a photo that is sharp already gets less.
 *  - Right beside an edge the grain would grow with it: what is added counts less the closer it is to the size of the grain (core).
 *  - No halos: a pixel hardly goes past the darkest and the brightest one next to it.
 * The picture is changed in place, in tiles, two halves at the same time; the rows a tile still needs are kept as brightness only. Room comes from the caller. */
/* weights of the two bands (0.7 to 1.3 and 1.3 to 2.4 px) at the centre, half way out, in the corner */
static const float LENS[2][3][2] = {{{2.75f, -1.0f}, {2.75f, -1.0f}, {2.9f, -.75f}},                       /* 35 mm */
                                    {{2.19f, -.42f}, {2.19f, -.42f}, {3.82f, -1.07f}}};                  /* 85 mm */
/* what counts as texture: energy of the middle band, v is that of the grain. Three times the grain in a clean photo; nine times (as at 50 MP) in one with much of it, where a weak texture cannot be told from grain any more */
#define GATE(v) fmax_(LEAST, (v) * (3 + 6 * fmin_(fmax_(((v) - .3f) / .7f, 0), 1)))
#define LEAST .5f
#define HIGH 64                                                                /* only edges as high as this tell how sharp the photo is: grain has none */

/** brightness of picture row y (at the edges the last row and column go on) */
static void row(int y, u16 *restrict o) {
    const u8 *restrict s = F.p + (i64)cl(y, F.h) * F.ys; const int w = F.w; u16 *restrict q = o + M;
    for (int x = 0; x < w; x++) q[x] = (u16)(54 * s[3 * x] + 183 * s[3 * x + 1] + 19 * s[3 * x + 2]);
    for (int i = 0; i < M; i++) { o[i] = q[0]; q[w + i] = q[w - 1]; }
}

/** n taps to each side, rows y0 to y1 of the result, columns x0 to x1; first along the rows, then across them */
#define GAUSS(NAME, N, SUMH, SUMV) \
static void NAME(plane s, plane o, plane t, int y0, int y1, int x0, int x1) { \
    for (int y = y0 - N; y < y1 + N; y++) { const float *restrict a = s[y]; float *restrict q = t[y]; for (int x = x0; x < x1; x++) q[x] = SUMH; } \
    for (int y = y0; y < y1; y++) { float *restrict q = o[y]; const float *restrict r0 = t[y], *restrict r1 = t[y - 1], *restrict r2 = t[y + 1]; (void)r0; (void)r1; (void)r2; for (int x = x0; x < x1; x++) q[x] = SUMV; } }
#define H1(k, i) (k * (a[x - i] + a[x + i]))
#define V1(k, i) (k * (t[y - i][x] + t[y + i][x]))
GAUSS(g07, 1, 0.5f * a[x] + H1(0.25f, 1), 0.5f * r0[x] + 0.25f * (r1[x] + r2[x]))
GAUSS(g11, 3, 0.3645287f * a[x] + H1(0.2403122f, 1) + H1(0.06885058f, 2) + H1(0.008572894f, 3),
      0.3645287f * r0[x] + 0.2403122f * (r1[x] + r2[x]) + V1(0.06885058f, 2) + V1(0.008572894f, 3))
GAUSS(g20, 6, 0.1979729f * a[x] + H1(0.1750865f, 1) + H1(0.1211137f, 2) + H1(0.0655281f, 3) + H1(0.02773037f, 4) + H1(0.009178623f, 5) + H1(0.002376255f, 6),
      0.1979729f * r0[x] + 0.1750865f * (r1[x] + r2[x]) + V1(0.1211137f, 2) + V1(0.0655281f, 3) + V1(0.02773037f, 4) + V1(0.009178623f, 5) + V1(0.002376255f, 6))

/** the tile in g -> smoothed a (0.7), b (1.3), c (2.4 px); nr x nc without margins, m rows and columns more on each side */
static void smooth(half_t *k, int nr, int nc, int m) {
    g07(k->g, k->a, k->t, M - m - 9, M + nr + m + 9, M - m - 9, M + nc + m + 9); g11(k->a, k->b, k->t, M - m - 6, M + nr + m + 6, M - m - 6, M + nc + m + 6); g20(k->b, k->c, k->t, M - m, M + nr + m, M - m, M + nc + m);
}

static int lg(float v) { union { float f; u32 i; } u = {v < 1e-6f ? 1e-6f : v}; const float e = (float)((int)(u.i >> 23) - 127), f = (float)(u.i & 0x7fffff) / 8388608.f; return (int)(4 * (e + f * (1.33f - .33f * f)) + 80) - 40; }   /* 4 log2(v) + 40 */
static float un(float b) { float e = (b - 40) / 4, o = 1; while (e >= 1) { o *= 2; e--; } while (e < 0) { o *= .5f; e++; } return o * (1 + e * (.6565f + .3435f * e)); }

/** an edge in v (one step apart: d): both sides calm within 5 pixels. How steep it is against its height tells how sharp it is: 0.45 as sharp as can be, 0.30 soft */
static inline void steep(const float *v, int d, int e, u32 *h) {
    const float s = v[d] - v[-d], a = s < 0 ? -s : s; if (a < 20) return; const float c = v[e] - v[-e]; if (c > .35f * a || c < -.35f * a) return;
    for (int i = -2; i <= 2; i++) { const float b = v[(i + 1) * d] - v[(i - 1) * d]; if (b > a || b < -a) return; }
    float lo = v[0], hi = lo; for (int i = -5; i <= 5; i++) { lo = fmin_(lo, v[i * d]); hi = fmax_(hi, v[i * d]); } const float r = hi - lo, p = v[-5 * d] - v[-4 * d], q = v[5 * d] - v[4 * d];
    if (r > HIGH && (p < 0 ? -p : p) + (q < 0 ? -q : q) < .15f * r) h[cl((int)(200 * a / r), 2 * BINS)]++;                /* a is twice the slope: 400 times slope / height */
}

/** every fifteenth part of the picture: grain and sharpness */
static void look(int half) {
    half_t *k = &F.room->half[half]; const int a = half ? F.mid : 0, e = half ? F.h : F.mid, W = 256; int n = 0;
    for (int y0 = a + 40; y0 + TH + 40 <= e; y0 += 3 * TH) for (int x0 = 64 + (y0 / 3 / TH % 2) * 640; x0 + W + 64 <= F.w; x0 += 1280) {
        for (int y = 0; y < SH; y++) { const u8 *restrict s = F.p + (i64)(y0 - M + y) * F.ys + 3 * (x0 - M); float *restrict q = k->g[y]; for (int x = 0; x < W + 2 * M; x++) q[x] = (54 * s[3 * x] + 183 * s[3 * x + 1] + 19 * s[3 * x + 2]) * (1 / 256.f); }
        smooth(k, TH, W, 0);
        for (int y = M; y < M + TH; y += 8) for (int x = M; x < M + W; x += 8) {
            float l = 0, v = 0; for (int j = 0; j < 8; j++) for (int i = 0; i < 8; i++) { const float d = k->a[y + j][x + i] - k->c[y + j][x + i]; l += k->c[y + j][x + i]; v += d * d; } l /= 64; n++;
            if (l >= 8) grain[half][cl((int)(l / 32), BANDS)][cl(lg(v / 64), BINS)]++;                              /* black is cut off, there is no grain to be seen */
        }
        for (int y = M; y < M + TH; y += 2) for (int x = M; x < M + W; x++) steep(&k->g[y][x], 1, SW, edge[half]);
        for (int y = M; y < M + TH; y++) for (int x = M; x < M + W; x += 2) steep(&k->g[y][x], SW, 1, edge[half]);
    }
    F.seen[half] = n;
}

static float share(const u32 *h, int bins, float q) { u32 n = 0, s = 0; for (int i = 0; i < bins; i++) n += h[i]; if (!n) return -1; for (int i = 0; i < bins; i++) { if (s + h[i] > q * n) return i + (q * n - s) / h[i]; s += h[i]; } return bins; }
static float slope(float x, float a, float b) { x = (x - a) / (b - a); return x < 0 ? 0 : x > 1 ? 1 : x; }

/** -> strength in 1000ths, 0: nothing to do; also keeps the rows round the middle, both halves need them */
static int decide(void) {
    float g[BANDS], best = 1e9f; u32 e[2 * BINS], ne = 0; const u32 few = (u32)(F.seen[0] + F.seen[1]) / 50 + 60;
    for (int b = 0; b < BANDS; b++) { u32 h[BINS], n = 0; for (int i = 0; i < BINS; i++) n += h[i] = grain[0][b][i] + grain[1][b][i]; g[b] = n < few ? -1 : 1.45f * un(share(h, BINS, .15f)); if (g[b] >= 0 && g[b] < best) best = g[b]; }
    if (best > 1e8f) best = .15f; best = fmax_(best, .06f); float last = best; for (int b = 0; b < BANDS; b++) { if (g[b] < 0) g[b] = last; g[b] = fmin_(g[b], 9 * best); last = g[b]; }
    for (int b = 0; b <= BANDS; b++) { const float v = b == 0 ? g[0] : b == BANDS ? g[BANDS - 1] : .5f * (g[b - 1] + g[b]); F.gate[b] = GATE(v); }
    for (int i = 0; i < 2 * BINS; i++) ne += e[i] = edge[0][i] + edge[1][i];
    const float n = __builtin_sqrtf(best), s = ne < 100 ? 0 : share(e, 2 * BINS, .8f) / 400; F.noise = (int)(100 * n + .5f); F.sharp = (int)(1000 * s);
    F.t = s <= 0 ? 1 : slope(s, .42f, .345f);                                                          /* the steepest fifth of the edges: his photos 0.28 to 0.34 */
    for (int i = 0; i < 2 * M; i++) row(F.mid - M + i, F.room->keep[i]);
    return F.t < .05f ? 0 : (int)(1000 * F.t);
}

/** rows of this half, from the top down -> pixels looked at more closely (the others are calm and stay) */
static int work(int half) {
    room_t *r = F.room; half_t *k = &r->half[half]; const int from = half ? F.mid : 0, to = half ? F.h : F.mid, w = F.w; int n = 0; const float hx = .5f * w, hy = .5f * F.h, far = __builtin_sqrtf(hx * hx + hy * hy); const float (*W)[2] = LENS[F.lens];
    for (int y0 = from; y0 < to; y0 += TH) {
        const int nr = to - y0 < TH ? to - y0 : TH;
        /* brightness of the rows from M above to M below: those above come from the strip before (the picture has changed there), those of the other half from what was kept */
        for (int i = 0; i < nr + 2 * M; i++) {
            const int y = y0 - M + i; u16 *o = k->y[i];
            if (y0 > from && i < 2 * M) { for (int x = 0; x < w + 2 * M; x++) o[x] = k->y[i + TH][x]; continue; }
            if (half ? y < F.mid : y >= F.mid) { const u16 *q = r->keep[y - F.mid + M]; for (int x = 0; x < w + 2 * M; x++) o[x] = q[x]; continue; }
            row(y, o);
        }
        for (int x0 = 0; x0 < w; x0 += TW) {
            const int nc = w - x0 < TW ? w - x0 : TW;
            for (int y = 0; y < nr + 2 * M; y++) { const u16 *restrict s = k->y[y] + x0; float *restrict q = k->g[y]; for (int x = 0; x < nc + 2 * M; x++) q[x] = s[x] * (1 / 256.f); }
            smooth(k, nr, nc, 4);
            /* activity: how much the middle band moves within 9 x 9 pixels */
            float top = 0;
            for (int y = M - 4; y < M + nr + 4; y++) { const float *restrict a = k->a[y], *restrict c = k->c[y]; float *restrict q = k->t[y], e[SW]; for (int x = M - 4; x < M + nc + 4; x++) { const float d = a[x] - c[x]; e[x] = d * d; }
                for (int x = M; x < M + nc; x++) q[x] = e[x - 4] + e[x - 3] + e[x - 2] + e[x - 1] + e[x] + e[x + 1] + e[x + 2] + e[x + 3] + e[x + 4]; }
            for (int y = M; y < M + nr; y++) { float *restrict q = k->d[y]; for (int x = M; x < M + nc; x++) q[x] = (k->t[y - 4][x] + k->t[y - 3][x] + k->t[y - 2][x] + k->t[y - 1][x] + k->t[y][x] + k->t[y + 1][x] + k->t[y + 2][x] + k->t[y + 3][x] + k->t[y + 4][x]) * (1 / 81.f); for (int x = M; x < M + nc; x++) top = fmax_(top, q[x]); }
            if (top < .06f * LEAST) continue;                   /* a calm tile: nothing to sharpen */
            for (int y = 0; y < nr; y++) {
                const float *restrict g = k->g[y + M] + M, *restrict gu = k->g[y + M - 1] + M, *restrict gd = k->g[y + M + 1] + M, *restrict a = k->a[y + M] + M, *restrict b = k->b[y + M] + M, *restrict c = k->c[y + M] + M, *restrict d = k->d[y + M] + M; u8 *restrict s = F.p + (i64)(y0 + y) * F.ys + 3 * x0;
                const float fy = y0 + y + .5f - hy;
                for (int x = 0; x < nc; x += 16) {
                    /* the weights go with the distance from the centre; what counts as grain goes with brightness; both for 16 pixels at once */
                    const float fx = x0 + x + 8 - hx, u = 2 * __builtin_sqrtf(fx * fx + fy * fy) / far; const int z = u >= 1; const float f = u - z, l = c[x + 8 < nc ? x + 8 : nc - 1] * (1 / 32.f); const int lb = cl((int)l, BANDS); const float lf = l - lb, gate = F.gate[lb] + lf * (F.gate[lb + 1] - F.gate[lb]);
                    const int m = nc - x < 16 ? nc - x : 16; float most = 0; for (int i = 0; i < m; i++) most = fmax_(most, d[x + i]);
                    if (most < .08f * gate) continue;                     /* calm: not one of them changes */
                    n += m; const float w1 = F.t * (W[z][0] + f * (W[z + 1][0] - W[z][0])), w2 = F.t * (W[z][1] + f * (W[z + 1][1] - W[z][1])), core = .09f * gate * w1 * w1; float K[16], R[16], G[16], B[16];
                    for (int i = 0; i < m; i++) {
                        const int j = x + i; const float q = d[j] / (d[j] + gate), e = w1 * (a[j] - b[j]) + w2 * (b[j] - c[j]), o = g[j] + e * (q * q * (3 - 2 * q)) * (e * e / (e * e + core));
                        const float h0 = fmax_(fmax_(gu[j - 1], gu[j]), gu[j + 1]), h1 = fmax_(fmax_(g[j - 1], g[j]), g[j + 1]), h2 = fmax_(fmax_(gd[j - 1], gd[j]), gd[j + 1]), hi = fmax_(fmax_(h0, h1), h2);
                        const float l0 = fmin_(fmin_(gu[j - 1], gu[j]), gu[j + 1]), l1 = fmin_(fmin_(g[j - 1], g[j]), g[j + 1]), l2 = fmin_(fmin_(gd[j - 1], gd[j]), gd[j + 1]), lo = fmin_(fmin_(l0, l1), l2);
                        const float L = .25f * (hi - lo) + .01f, up = fmax_(o - hi, 0), dn = fmax_(lo - o, 0), v = fmin_(fmax_(o, lo), hi) + L * up / (L + up) - L * dn / (L + dn);
                        K[i] = (v + 14.f) / (g[j] + 14.f);
                    }
                    u8 *restrict p = s + 3 * x;
                    for (int i = 0; i < m; i++) { R[i] = p[3 * i]; G[i] = p[3 * i + 1]; B[i] = p[3 * i + 2]; }
                    for (int i = 0; i < m; i++) { R[i] = (R[i] + 14) * K[i] - 14; G[i] = (G[i] + 14) * K[i] - 14; B[i] = (B[i] + 14) * K[i] - 14; }
                    for (int i = 0; i < m; i++) { p[3 * i] = (u8)(int)(fmin_(fmax_(R[i], 0), 255) + .5f); p[3 * i + 1] = (u8)(int)(fmin_(fmax_(G[i], 0), 255) + .5f); p[3 * i + 2] = (u8)(int)(fmin_(fmax_(B[i], 0), 255) + .5f); }
                }
            }
        }
    }
    return n;
}
