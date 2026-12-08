/* X96_122 (own code): defringe + highlight stretch on GCam 9.6's final RGB image (InterleavedImageU8, the photo path:
   Linl.<init> from Link.a - log 8c5c9fa1; the YuvImage callbacks of X96_093 / X96_120 never fire on 9.6).
   Same rules as df_run / hs_run, worked at half resolution for the edge map and the chroma median:
   1 half-res luma -> 2/3 edge contrast and local max (df_y, df_m) -> 4 half-res U / V (df_a, df_b) ->
   5 per 2x2 cell in the band: chroma pulled to its 5x5 median (strength >= 2), then purple / green pulled to grey ->
   6 highlight stretch (luma p99.9 150..239 -> 245, soft knee 128, gain <= 1.35), RGB scaled by Y'/Y.
   Full range BT.601 in 8 bits. Returns cells changed; hs_last as N.h(). */
static inline int rf_y(int r, int g, int b) { return (77 * r + 150 * g + 29 * b + 128) >> 8; }
static inline unsigned char rf_c(int v) { return (unsigned char)(v < 0 ? 0 : v > 255 ? 255 : v); }
#include "tint268.h"                  /* X96_268 */
static int rgb_run(unsigned char* p, int w, int h, int xs, int ys, int cs, int nc, int strength) {
    hs_last = 0; rf_tint_last = 0;
    if (!p || w < 32 || h < 32 || nc < 3 || xs < 3 * cs) return -1;
    if (strength & 256) rf_tint(p, w, h, xs, ys, cs);   /* X96_268: bit 8 = green tint removal (helper: unless x96_tint268_off.txt) */
    strength &= 255;
    int cw = w / 2, ch = h / 2;
    if ((i64)cw * ch > DF_MAXC) return -2;
    if (!df_y) { df_y = (unsigned char*)q_mmap(DF_MAXC); df_a = (unsigned char*)q_mmap(DF_MAXC); df_b = (unsigned char*)q_mmap(DF_MAXC); df_m = (unsigned char*)q_mmap(DF_MAXC); }
    if (!df_y || !df_a || !df_b || !df_m) return -3;
    #define PX(x, y) (p + (i64)(y) * ys + (i64)(x) * xs)
    i64 n = 0;
    if (strength > 0) {
        for (int y = 0; y < ch; ++y) for (int x = 0; x < cw; ++x) {
            int s = 0; for (int k = 0; k < 4; ++k) { unsigned char* q = PX(2 * x + (k & 1), 2 * y + (k >> 1)); s += rf_y(q[0], q[cs], q[2 * cs]); }
            df_y[(i64)y * cw + x] = (unsigned char)((s + 2) >> 2);
        }
        for (int y = 0; y < ch; ++y) {
            unsigned char* s = df_y + (i64)y * cw; unsigned char* A = df_a + (i64)y * cw; unsigned char* B = df_b + (i64)y * cw;
            for (int x = 0; x < cw; ++x) {
                int lo = x - DF_R < 0 ? 0 : x - DF_R, hi = x + DF_R >= cw ? cw - 1 : x + DF_R, mx = 0, mn = 255;
                for (int k = lo; k <= hi; ++k) { int v = s[k]; if (v > mx) mx = v; if (v < mn) mn = v; }
                A[x] = (unsigned char)mx; B[x] = (unsigned char)mn;
            }
        }
        for (int x = 0; x < cw; ++x) for (int y = 0; y < ch; ++y) {
            int lo = y - DF_R < 0 ? 0 : y - DF_R, hi = y + DF_R >= ch ? ch - 1 : y + DF_R, mx = 0, mn = 255;
            for (int k = lo; k <= hi; ++k) { int a = df_a[(i64)k * cw + x], b = df_b[(i64)k * cw + x]; if (a > mx) mx = a; if (b < mn) mn = b; }
            df_y[(i64)y * cw + x] = (unsigned char)(mx - mn); df_m[(i64)y * cw + x] = (unsigned char)mx;
        }
        for (int y = 0; y < ch; ++y) for (int x = 0; x < cw; ++x) {
            int su = 0, sv = 0;
            for (int k = 0; k < 4; ++k) { unsigned char* q = PX(2 * x + (k & 1), 2 * y + (k >> 1)); int Y = rf_y(q[0], q[cs], q[2 * cs]); su += ((q[2 * cs] - Y) * 144) >> 8; sv += ((q[0] - Y) * 183) >> 8; }
            df_a[(i64)y * cw + x] = rf_c(128 + (su >> 2)); df_b[(i64)y * cw + x] = rf_c(128 + (sv >> 2));
        }
        int kp = strength == 1 ? 180 : 256, kg = strength == 1 ? 90 : 256;
        int t0 = strength >= 3 ? 12 : DF_T0, t1 = strength >= 3 ? 40 : DF_T1;
        for (int y = 0; y < ch; ++y) for (int x = 0; x < cw; ++x) {
            int e = df_y[(i64)y * cw + x]; if (e <= t0) continue;
            int hm = df_m[(i64)y * cw + x]; if (hm <= DF_H0) continue;
            int z = e >= t1 ? 256 : (e - t0) * 256 / (t1 - t0);
            if (hm < DF_H1) z = z * (hm - DF_H0) / (DF_H1 - DF_H0);
            int mu = 0, mv = 0, med = 0;
            if (strength >= 2 && x >= 2 && y >= 2 && x < cw - 2 && y < ch - 2) {
                unsigned char su[25], sv[25]; int k = 0;
                for (int dy = -2; dy <= 2; ++dy) for (int dx = -2; dx <= 2; ++dx) { i64 o = (i64)(y + dy) * cw + x + dx; su[k] = df_a[o]; sv[k] = df_b[o]; ++k; }
                for (int i = 1; i < 25; ++i) { unsigned char t = su[i]; int j = i; while (j > 0 && su[j - 1] > t) { su[j] = su[j - 1]; --j; } su[j] = t; }
                for (int i = 1; i < 25; ++i) { unsigned char t = sv[i]; int j = i; while (j > 0 && sv[j - 1] > t) { sv[j] = sv[j - 1]; --j; } sv[j] = t; }
                mu = su[12] - 128; mv = sv[12] - 128; med = 1;
            }
            for (int k = 0; k < 4; ++k) {
                unsigned char* q = PX(2 * x + (k & 1), 2 * y + (k >> 1));
                int Y = rf_y(q[0], q[cs], q[2 * cs]), u = ((q[2 * cs] - Y) * 144) >> 8, v = ((q[0] - Y) * 183) >> 8;
                if (med) { u += (mu - u) * z >> 8; v += (mv - v) * z >> 8; }
                int hh = 0;
                if (u > 0 && v > 0) { int m = u < v ? u : v; hh = (m >= 4 ? 256 : m * 256 / 4) * kp >> 8; }
                else if (u < 0 && v < 0) { int m = u > v ? -u : -v; hh = (m >= 4 ? 256 : m * 256 / 4) * kg >> 8; }
                if (hh) { int f = 256 - (z * hh >> 8); u = u * f >> 8; v = v * f >> 8; }
                q[0] = rf_c(Y + ((v * 359) >> 8)); q[2 * cs] = rf_c(Y + ((u * 454) >> 8)); q[cs] = rf_c(Y - ((u * 88 + v * 183) >> 8));
            }
            ++n;
        }
    }
    /* 6: highlight stretch */
    unsigned hist[256]; for (int i = 0; i < 256; ++i) hist[i] = 0;
    unsigned tot = 0;
    for (int y = 0; y < h; y += 4) for (int x = 0; x < w; x += 4) { unsigned char* q = PX(x, y); ++hist[rf_y(q[0], q[cs], q[2 * cs])]; ++tot; }
    unsigned lim = tot / 1000, acc = 0; int pp = 255;
    while (pp > 0 && acc + hist[pp] <= lim) { acc += hist[pp]; --pp; }
    if (pp < 150 || pp >= 240) { hs_last = pp * 1000; return (int)n; }
    const int K = 128, W = 48, T = 245;
    double g1 = (double)(T - pp) / (double)(pp - K - W / 2); if (g1 > 0.35) g1 = 0.35;
    unsigned short gl[256];                       /* gain x256 per luma */
    int newp = pp;
    for (int v = 0; v < 256; ++v) {
        double f = v;
        if (v > K + W) f = v + g1 * (W / 2.0 + (v - K - W)); else if (v > K) f = v + g1 * (double)(v - K) * (v - K) / (2.0 * W);
        gl[v] = (unsigned short)(v ? (int)(f * 256.0 / v + 0.5) : 256);
        if (v == pp) newp = (int)(f + 0.5) > 255 ? 255 : (int)(f + 0.5);
    }
    for (int y = 0; y < h; ++y) for (int x = 0; x < w; ++x) {
        unsigned char* q = PX(x, y); int Y = rf_y(q[0], q[cs], q[2 * cs]); int gg = gl[Y]; if (gg == 256) continue;
        q[0] = rf_c((q[0] * gg + 128) >> 8); q[cs] = rf_c((q[cs] * gg + 128) >> 8); q[2 * cs] = rf_c((q[2 * cs] * gg + 128) >> 8);
    }
    hs_last = pp * 1000 + newp;
    #undef PX
    return (int)n;
}
