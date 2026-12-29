/* X96_513: puts the colours of a raw 200 MP frame in order. libx96cell513.so, no imports.
 *
 * Both 200 MP sensors of the X300 Ultra (35 and 85 mm) give cells of 4 x 4 pixels of one colour (R G / G B), and one lens covers 2 x 2 pixels. In focus the four pixels behind a lens see the same light; out of focus each sees
 * the scene through another part of the main lens, shifted by up to 20 pixels, and towards the corners they get up to 20 % more or less of it. Their sum knows nothing of all that. So:
 *   1  each 2 x 2 becomes one value: a frame of 50 million lenses in cells of 2 x 2 of one colour, 12 bits deep
 *   2  the 16 places of a cell get the same mean (what is left after 1: up to 2.6 % on the 85 mm, for red)
 *   3  green at every lens: along the row and down the column the difference between green and the other colour of that line is smooth; the direction in which it is smoother counts more. Then red and blue as difference to green
 *      All this in the logarithm of the light (with 64 steps added, so that dark places stay as good as straight): colour is a ratio, so a coloured cloth with bright and dark threads keeps its colour in both
 *   4  back to 200 million pixels in the order R G / G B: green between the lenses with Lanczos 3, the colour differences straight
 * Room for the work is asked of the system itself (mmap), as Android counts a direct buffer as memory of Java, of which the app may have 512 MB. Own work; no code of others in here. */
typedef unsigned char u8; typedef unsigned short u16; typedef int i32; typedef unsigned int u32; typedef long i64;
#define R __restrict
#define M 24
#define NX 512
#define NY 64
#define TW (NX + 2 * M)
#define TH (NY + 2 * M)
#define RX 32
#define RY 24
#define PLANES 15
#define FULL 959.f
static struct { u8 *f; i64 rs; i32 w, h; u16 *u; float *acc, *gain; u8 *work; float wr, wb; } S;

static const float K9[9] = {0.000487707339f, 0.00879798058f, 0.0694521425f, 0.239920433f, 0.362683473f, 0.239920433f, 0.0694521425f, 0.00879798058f, 0.000487707339f};           /* gauss 1.1 */
static const float K15[15] = {0.000436407426f, 0.00221625978f, 0.00876547747f, 0.0269995714f, 0.0647686048f, 0.121003684f, 0.176059321f, 0.199501348f, 0.176059321f, 0.121003684f, 0.0647686048f, 0.0269995714f, 0.00876547747f, 0.00221625978f, 0.000436407426f};   /* gauss 2.0 */
static const float K11[11] = {0.00310794185f, 0.0147472135f, 0.0495076307f, 0.117587027f, 0.197593099f, 0.234914176f, 0.197593099f, 0.117587027f, 0.0495076307f, 0.0147472135f, 0.00310794185f};      /* gauss 1.7 */
static const float L6[6] = {0.00737827086f, -0.067997263f, 0.271010568f, 0.892770774f, -0.133274636f, 0.0301122854f};         /* lanczos 3 for a quarter lens before the middle: lenses -3 .. 2 */

/* 1: rows of lenses a .. b-1 of part k (256 rows). A pixel of 1020 and more is full: the lens gets the top bit */
static void bin(i32 k) {
    const i32 W = S.w / 2, H = S.h / 2; float *A = S.acc + k * RX * 32; for (i32 i = 0; i < RX * 32; i++) A[i] = 0;
    for (i32 j = k * 256; j < H && j < k * 256 + 256; j++) {
        const u16 *R a = (const u16 *)(S.f + (i64)(2 * j) * S.rs), *R b = (const u16 *)(S.f + (i64)(2 * j + 1) * S.rs); u16 *R u = S.u + (i64)j * W;
        for (i32 x = 0; x < W; x++) { u32 p = a[2 * x], q = a[2 * x + 1], r = b[2 * x], s = b[2 * x + 1], m = p > q ? p : q, n = r > s ? r : s; m = m > n ? m : n; u[x] = (u16)((p + q + r + s) | (m >= 1020 ? 0x8000u : 0u)); }
        for (i32 c = 0; c < RX; c++) { u32 s[4] = {0, 0, 0, 0}, n[4] = {0, 0, 0, 0}; const i32 e = c * 256 + 256 < W ? c * 256 + 256 : W;
            for (i32 x = c * 256; x < e; x++) { const u32 v = u[x], ok = v < 0x8000u; s[x & 3] += ok ? v : 0; n[x & 3] += ok; }
            for (i32 i = 0; i < 4; i++) { A[(c * 16 + (j & 3) * 4 + i) * 2] += (float)s[i] * (1 / 1024.f); A[(c * 16 + (j & 3) * 4 + i) * 2 + 1] += (float)n[i] * (1 / 256.f); } }                       /* in parts of 4 x 256 */
    }
}
static i32 col(i32 p) { return ((p >> 3) & 1) + ((p >> 1) & 1); }                        /* place 0 .. 15 of a cell of 4 x 4 lenses -> 0 red, 1 green, 2 blue */
/* 2: gain for each place: how far each part is off, then one smooth bowl (6 numbers) through all parts for each place, none with fewer than 40 parts to go by. Measured on the 85 mm: red up to 2.6 % in the corners; the 35 mm needs next to nothing */
static void gains(void) {
    double A[6][6 + 16]; for (i32 i = 0; i < 6; i++) for (i32 k = 0; k < 22; k++) A[i][k] = i == k ? 1 : 0; i32 n = 0;
#define BOWL(b, x, y) const double u_ = ((x) + .5) / RX * 2 - 1, v_ = ((y) + .5) / RY * 2 - 1, b[6] = {1, u_, v_, u_ * u_, u_ * v_, v_ * v_}
    for (i32 r = 0; r < RX * RY; r++) {
        float m[16], c[3] = {0, 0, 0}; i32 ok = 1; for (i32 p = 0; p < 16; p++) { const float *a = S.acc + (r * 16 + p) * 2; ok &= a[1] > 2; m[p] = a[1] > 0 ? a[0] / a[1] - 64 : 0; c[col(p)] += m[p]; }
        c[0] /= 4; c[1] /= 8; c[2] /= 4; for (i32 p = 0; p < 16; p++) ok &= m[p] > .9f * c[col(p)] && m[p] < 1.1f * c[col(p)]; if (!ok || c[0] < 3 || c[1] < 3 || c[2] < 3) continue;
        n++; const double w = c[1] < 50 ? c[1] * .02 : 1; BOWL(b, r % RX, r / RX); for (i32 i = 0; i < 6; i++) { for (i32 k = 0; k < 6; k++) A[i][k] += w * b[i] * b[k]; for (i32 p = 0; p < 16; p++) A[i][6 + p] += w * b[i] * (c[col(p)] / m[p] - 1); }
    }
    for (i32 i = 0; i < 6; i++) { const double d = 1 / A[i][i]; for (i32 k = i; k < 22; k++) A[i][k] *= d; for (i32 r = 0; r < 6; r++) if (r != i) { const double f = A[r][i]; for (i32 k = i; k < 22; k++) A[r][k] -= f * A[i][k]; } }          /* positive definite: no pivots needed */
    for (i32 r = 0; r < RX * RY; r++) { BOWL(b, r % RX, r / RX); for (i32 p = 0; p < 16; p++) { double q = 1; if (n >= 40) for (i32 i = 0; i < 6; i++) q += b[i] * A[i][6 + p]; S.gain[r * 16 + p] = (float)(q < .95 ? .95 : q > 1.05 ? 1.05 : q); } }
}
static void gain_at(float x, float y, float *o) {                                       /* x, y in lenses */
    x = x / 256 - .5f; y = y / 256 - .5f; x = x < 0 ? 0 : x > RX - 1 ? RX - 1 : x; y = y < 0 ? 0 : y > RY - 1 ? RY - 1 : y; i32 i = (i32)x, j = (i32)y; i = i > RX - 2 ? RX - 2 : i; j = j > RY - 2 ? RY - 2 : j; x -= i; y -= j;
    const float *a = S.gain + (j * RX + i) * 16, *b = a + RX * 16; for (i32 p = 0; p < 16; p++) o[p] = (a[p] * (1 - x) + a[p + 16] * x) * (1 - y) + (b[p] * (1 - x) + b[p + 16] * x) * y;
}

/* log2 (x > 0) and 2^x, right to 2e-6 and 4e-6; written so that the compiler does four at a time */
static inline float lg(float v) { union { float f; i32 i; } a; a.f = v; const i32 e = (a.i - 0x3f3504f3) >> 23; a.i -= e << 23; const float m = a.f - 1, z = m / (m + 2), q = z * z; return (float)e + z * (2.885390083f + q * (.961799002f + q * (.576584342f + q * .434259751f))); }
static inline float ex(float v) { v = v < -20 ? -20 : v > 20 ? 20 : v; const i32 e = (i32)(v + 64.5f) - 64; const float f = v - (float)e; union { float f; i32 i; } a; a.i = (e + 127) << 23; return a.f * (1 + f * (.693147181f + f * (.240226507f + f * (.0555033640f + f * (.00961822090f + f * .00134016660f))))); }
#ifndef ADD
#define ADD 64.f
#endif
typedef float line[TW];
/* one line of a low pass over lines (up and down), n taps, l: the line n / 2 before */
static void down(const float *R l, const float *R k, i32 n, float *R o) { for (i32 x = 0; x < TW; x++) o[x] = l[x] * k[0]; for (i32 i = 1; i < n; i++) { const float *R p = l + i * TW; const float q = k[i]; for (i32 x = 0; x < TW; x++) o[x] += p[x] * q; } }
static void along(const float *R l, const float *R k, i32 n, float *R o) { const i32 r = n / 2; for (i32 x = 0; x < r; x++) o[x] = o[TW - 1 - x] = 0; for (i32 x = r; x < TW - r; x++) o[x] = 0; for (i32 i = 0; i < n; i++) { const float q = k[i]; const float *R p = l + i - r; for (i32 x = r; x < TW - r; x++) o[x] += p[x] * q; } }
/* 1 / (what the taps on the places with (x >> 1 & 1) == on give), for x & 3 */
static void norm(const float *k, i32 n, i32 on, float *o) { for (i32 x = 0; x < 4; x++) { float s = 0; for (i32 i = 0; i < n; i++) if ((((x + i - n / 2 + 64) >> 1) & 1) == on) s += k[i]; o[x] = 1 / s; } }

/* 3, 4: lenses x0 .. x0+nx-1, y0 .. y0+ny-1. x0, y0 are multiples of 4 */
static void tile(i32 x0, i32 y0, i32 nx, i32 ny, u8 *room, u32 *seed) {
    const i32 W = S.w / 2, H = S.h / 2; line *P = (line *)room; line *X = P, *XG = X + TH, *XO = XG + TH, *DH = XO + TH, *KH = DH + TH, *DV = KH + TH, *KV = DV + TH, *SH = KV + TH, *SV = SH + TH, *G = SV + TH, *CR = G + TH, *CB = CR + TH, *T = CB + TH, *FL = T + TH;      /* 14 planes, the last one for single lines */
    float gn[16], wc[3] = {S.wr, 1, S.wb}, n9[2][4], nr[4], nb[4], mg[2][TW], mo[2][TW], nG[2][TW], nO[2][TW], t1[TW], t2[TW]; i32 xs[TW], anyfull = 0;
    gain_at(x0 + nx * .5f, y0 + ny * .5f, gn); norm(K9, 9, 0, n9[0]); norm(K9, 9, 1, n9[1]); norm(K11, 11, 0, nr); norm(K11, 11, 1, nb);
    for (i32 x = 0; x < TW; x++) { i32 s = x0 + x - M; xs[x] = s < 0 ? s & 3 : s >= W ? W - 4 + (s & 3) : s; for (i32 r = 0; r < 2; r++) { const i32 c = (x >> 1) & 1; mg[r][x] = c != r; mo[r][x] = c == r; nG[r][x] = n9[1 - r][x & 3]; nO[r][x] = n9[r][x & 3]; } }
    for (i32 y = 0; y < TH; y++) {
        i32 s = y0 + y - M; s = s < 0 ? s & 3 : s >= H ? H - 4 + (s & 3) : s; const u16 *u = S.u + (i64)s * W; const i32 r = (y >> 1) & 1; float g4[4]; for (i32 i = 0; i < 4; i++) { const i32 p = (y & 3) * 4 + i; g4[i] = .25f * gn[p] * wc[col(p)]; }
        i32 f = 0; if (x0 >= M && x0 + TW - M <= W) { const u16 *R q = u + x0 - M; for (i32 x = 0; x < TW; x++) { f |= q[x]; X[y][x] = (float)((i32)(q[x] & 0x7fff) - 256) * g4[x & 3]; } } else for (i32 x = 0; x < TW; x++) { const u32 v = u[xs[x]]; f |= (i32)v; X[y][x] = (float)((i32)(v & 0x7fff) - 256) * g4[x & 3]; }
        anyfull |= f & 0x8000; for (i32 x = 0; x < TW; x++) { const float v = X[y][x] + ADD; X[y][x] = lg(v < 1 ? 1 : v); } for (i32 x = 0; x < TW; x++) { XG[y][x] = X[y][x] * mg[r][x]; XO[y][x] = X[y][x] * mo[r][x]; }
    }
    for (i32 y = 0; y < TH; y++) {                                                        /* along the row */
        const i32 r = (y >> 1) & 1; along(XG[y], K9, 9, t1); along(XO[y], K9, 9, t2); float *R d = DH[y], *R k = KH[y]; for (i32 x = 0; x < TW; x++) d[x] = mg[r][x] * (X[y][x] - t2[x] * nO[r][x]) + mo[r][x] * (t1[x] * nG[r][x] - X[y][x]);
        along(d, K15, 15, k); for (i32 x = 0; x < TW; x++) { const float e = d[x] - k[x]; t1[x] = e < 0 ? -e : e; } for (i32 x = 2; x < TW - 2; x++) d[x] = t1[x - 2] + t1[x - 1] + t1[x] + t1[x + 1] + t1[x + 2];                       /* DH: now the error, 5 beside each other */
    }
    for (i32 y = 4; y < TH - 4; y++) {                                                    /* down the column: green where (y >> 1 & 1) != (x >> 1 & 1) */
        const i32 r = (y >> 1) & 1; down(XG[y - 4], K9, 9, t1); down(XO[y - 4], K9, 9, t2); float a[4], b[4]; for (i32 x = 0; x < 4; x++) { const i32 c = x >> 1; a[x] = n9[1 - c][y & 3]; b[x] = n9[c][y & 3]; }
        float *R d = DV[y]; for (i32 x = 0; x < TW; x++) d[x] = mg[r][x] * (X[y][x] - t2[x] * b[x & 3]) + mo[r][x] * (t1[x] * a[x & 3] - X[y][x]);
    }
    for (i32 y = 11; y < TH - 11; y++) down(DV[y - 7], K15, 15, KV[y]);
    for (i32 y = 11; y < TH - 11; y++) { for (i32 x = 0; x < TW; x++) { const float e = DV[y][x] - KV[y][x]; t1[x] = e < 0 ? -e : e; } float *R q = T[y]; q[0] = q[1] = q[TW - 2] = q[TW - 1] = 0; for (i32 x = 2; x < TW - 2; x++) q[x] = t1[x - 2] + t1[x - 1] + t1[x] + t1[x + 1] + t1[x + 2]; }
    for (i32 y = 13; y < TH - 13; y++) { static const float one[5] = {1, 1, 1, 1, 1}; down(DH[y - 2], one, 5, SH[y]); down(T[y - 2], one, 5, SV[y]); }
    for (i32 y = 13; y < TH - 13; y++) { const i32 r = (y >> 1) & 1; for (i32 x = 0; x < TW; x++) { const float a = SH[y][x] + .002f, b = SV[y][x] + .002f, a3 = a * a * a, b3 = b * b * b; G[y][x] = X[y][x] + mo[r][x] * (KH[y][x] * b3 + KV[y][x] * a3) / (a3 + b3); } }
    for (i32 y = 13; y < TH - 13; y++) { const i32 r = (y >> 1) & 1; for (i32 x = 0; x < TW; x++) t1[x] = (X[y][x] - G[y][x]) * mo[r][x]; along(t1, K11, 11, T[y]); for (i32 x = 0; x < TW; x++) T[y][x] *= r ? nb[x & 3] : nr[x & 3]; }                      /* a row has red or blue, never both */
    for (i32 y = 18; y < TH - 18; y++) for (i32 c = 0; c < 2; c++) { float *R o = c ? CB[y] : CR[y]; for (i32 x = 0; x < TW; x++) o[x] = 0; for (i32 i = 0; i < 11; i++) { const i32 q = y + i - 5; if (((q >> 1) & 1) != c) continue; const float k = K11[i] * (c ? nb : nr)[y & 3]; const float *R p = T[q]; for (i32 x = 0; x < TW; x++) o[x] += p[x] * k; } }
    /* 4 */
    u8 *near[3] = {(u8 *)SH[0], (u8 *)SH[0] + TH * TW, (u8 *)SH[0] + 2 * TH * TW};                      /* a full lens of this colour within 2 */
    if (anyfull) { for (i32 i = 0; i < 3 * TH * TW; i++) near[0][i] = 0;
        for (i32 y = 0; y < TH; y++) { i32 s = y0 + y - M; if (s < 0 || s >= H) continue; const u16 *u = S.u + (i64)s * W; for (i32 x = 0; x < TW; x++) if (u[xs[x]] & 0x8000) { u8 *n = near[((y >> 1) & 1) + ((x >> 1) & 1)]; for (i32 j = y < 2 ? 0 : y - 2; j <= y + 2 && j < TH; j++) for (i32 i = x < 2 ? 0 : x - 2; i <= x + 2 && i < TW; i++) n[j * TW + i] = 1; } } }
    float *g0 = FL[0], *c0 = FL[1], *o0 = FL[2], *o1 = FL[3];
    for (i32 j = 0; j < ny; j++) for (i32 v = 0; v < 2; v++) {
        const i32 y = j + M; float k[6]; for (i32 i = 0; i < 6; i++) k[i] = L6[v ? 5 - i : i]; down(G[y - 3 + v], k, 6, g0); line *C = v ? CB : CR; { const float *R p = C[y], *R q = C[v ? y + 1 : y - 1]; for (i32 x = 0; x < TW; x++) c0[x] = .75f * p[x] + .25f * q[x]; }
        for (i32 x = M; x < M + nx; x++) o0[x] = g0[x - 3] * L6[0] + g0[x - 2] * L6[1] + g0[x - 1] * L6[2] + g0[x] * L6[3] + g0[x + 1] * L6[4] + g0[x + 2] * L6[5];
        for (i32 x = M; x < M + nx; x++) o1[x] = g0[x + 3] * L6[0] + g0[x + 2] * L6[1] + g0[x + 1] * L6[2] + g0[x] * L6[3] + g0[x - 1] * L6[4] + g0[x - 2] * L6[5];
        if (v == 0) { const float q = 1 / S.wr; for (i32 x = M; x < M + nx; x++) o0[x] = (ex(o0[x] + .75f * c0[x] + .25f * c0[x - 1]) - ADD) * q; for (i32 x = M; x < M + nx; x++) o1[x] = ex(o1[x]) - ADD; } else { const float q = 1 / S.wb; for (i32 x = M; x < M + nx; x++) o1[x] = (ex(o1[x] + .75f * c0[x] + .25f * c0[x + 1]) - ADD) * q; for (i32 x = M; x < M + nx; x++) o0[x] = ex(o0[x]) - ADD; }
        if (anyfull) { const u8 *a = near[v ? 1 : 0] + y * TW, *b = near[v ? 2 : 1] + y * TW; for (i32 x = M; x < M + nx; x++) { if (a[x] && o0[x] > .9f * FULL) o0[x] = FULL; if (b[x] && o1[x] > .9f * FULL) o1[x] = FULL; } }
        u16 *R o = (u16 *)(S.f + (i64)(2 * (y0 + j) + v) * S.rs) + 2 * x0; u32 s = *seed = *seed * 1664525u + 1013904223u; const float *R a = o0 + M, *R b = o1 + M;
        for (i32 x = 0; x < nx; x++) {                                                    /* a value between two steps becomes the lower or the upper one, by chance: over a few pixels nothing is lost */
            u32 h = (s ^ (u32)x * 0x9E3779B1u) * 0x85EBCA6Bu; h ^= h >> 15; h *= 0xC2B2AE35u; h ^= h >> 13; const float p = (float)(i32)(h & 0xffff) * (1 / 65536.f), q = (float)(i32)(h >> 16) * (1 / 65536.f); float m = a[x] + 64 + p, n = b[x] + 64 + q;
            m = m < 0 ? 0 : m > 1023 ? 1023 : m; n = n < 0 ? 0 : n > 1023 ? 1023 : n; o[2 * x] = (u16)(i32)m; o[2 * x + 1] = (u16)(i32)n;
        }
    }
}
static void band(i32 k, u8 *room) { const i32 W = S.w / 2, H = S.h / 2, y = k * NY; u32 seed = (u32)k * 0x9E3779B1u + 77; for (i32 x = 0; x < W; x += NX) tile(x, y, W - x < NX ? W - x : NX, H - y < NY ? H - y : NY, room, &seed); }

/* which order: the mean of the green places against the others, if it were cells of 4 x 4 and if it were R G / G B: 4, 1, or 0 (no difference to be seen) */
static i32 order(const u8 *f, i64 rs, i32 w, i32 h) {
    i64 a[2] = {0, 0}, b[2] = {0, 0}; for (i32 n = 0; n < 512; n++) { const i32 y0 = (i32)((i64)n * 7159 % (h / 8)) * 8, x0 = (i32)((i64)n * 10687 % (w / 8 - 8)) * 8; for (i32 y = 0; y < 8; y++) { const u16 *p = (const u16 *)(f + (i64)(y0 + y) * rs) + x0; for (i32 x = 0; x < 64; x++) { const i32 v = p[x]; a[(x >> 2 ^ y >> 2) & 1] += v; b[(x ^ y) & 1] += v; } } }
    const float n = 512 * 8 * 32; float c = (float)(a[1] - a[0]) / n, d = (float)(b[1] - b[0]) / n; c = c < 0 ? -c : c; d = d < 0 ? -d : d; return c > .4f && c > 3 * d ? 4 : d > .4f && d > 3 * c ? 1 : 0;
}

/* what: 0 order, 1 bin part k (0 .. 23), 2 gains, 3 sort part k (0 .. 95) with the room of thread t */
static i32 step(i32 what, i32 k, i32 t) { switch (what) { case 0: return order(S.f, S.rs, S.w, S.h); case 1: if (k * 256 < S.h / 2) bin(k); return 0; case 2: gains(); return 0; case 3: if (k * NY < S.h / 2) band(k, S.work + (i64)t * (PLANES * TH * TW * 4)); return 0; } return -1; }
/* bytes: the values of the lenses, then the means and gains, then a room for each thread */
static i64 need(i32 w, i32 h, i32 threads) { return (i64)(w / 2) * (h / 2) * 2 + 64 + RX * RY * 32 * 4 + RX * RY * 16 * 4 + 64 + (i64)threads * (PLANES * TH * TW * 4); }
static i32 set(u8 *f, i64 rs, i32 w, i32 h, u8 *room, i64 size, i32 threads, float red, float blue) {
    if (!f || !room || w & 7 || h & 7 || rs < 2 * w || w > 2 * 256 * RX || h > 2 * 256 * RY || size < need(w, h, threads) || !(red > .5f && red < 6 && blue > .5f && blue < 6)) return -1;
    S.f = f; S.rs = rs; S.w = w; S.h = h; S.wr = red; S.wb = blue; S.u = (u16 *)room; u8 *p = room + (i64)(w / 2) * (h / 2) * 2; p += -(i64)p & 63; S.acc = (float *)p; S.gain = S.acc + RX * RY * 32; p = (u8 *)(S.gain + RX * RY * 16); p += -(i64)p & 63; S.work = p; return 0;
}

#ifdef __aarch64__
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Cell513_##n
static i64 call(i64 n, i64 a, i64 b, i64 c, i64 d, i64 e, i64 f) { register i64 x8 __asm__("x8") = n, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c, x3 __asm__("x3") = d, x4 __asm__("x4") = e, x5 __asm__("x5") = f; __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc"); return x0; }
static void *direct(void *env, void *room, i64 n) { if (!room) return 0; void **t = *(void ***)env, *b = ((void *(*)(void *, void *))t[230])(env, room); return b && ((i64 (*)(void *, void *))t[231])(env, room) >= n ? b : 0; }
static u8 *room; static i64 size;
/** a frame, w x h pixels of 16 bits, rs bytes a row, in a direct buffer; white balance. 0: ready, step() can follow; end() in any case */
JNI(i32, start)(void *env, void *cls, void *frame, i32 rs, i32 w, i32 h, i32 threads, float red, float blue) {
    (void)cls; if (room || w < 1024 || h < 1024 || threads < 1 || threads > 8) return 1; u8 *f = direct(env, frame, (i64)rs * (h - 1) + 2 * w); if (!f) return 2;
    size = need(w, h, threads); const i64 m = call(222, 0, size, 3, 0x22, -1, 0); if (m < 0 && m > -4096) return 3; room = (u8 *)m; return set(f, rs, w, h, room, size, threads, red, blue) ? 4 : 0;
}
JNI(i32, step)(void *env, void *cls, i32 what, i32 k, i32 t) { (void)env; (void)cls; return S.f ? step(what, k, t) : -1; }
JNI(void, end)(void *env, void *cls) { (void)env; (void)cls; S.f = 0; if (room) call(215, (i64)room, size, 0, 0, 0, 0); room = 0; }
#endif
