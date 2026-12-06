/* Xenius defringe (own code): purple / green fringe removal on GCam's final YUV (8-bit, chroma at half resolution,
   interleaved 2 channels: NV12 or NV21 - the hue test is symmetric in U/V so the order does not matter).
   At chroma resolution: luma contrast (max - min of the 2x2-averaged luma over a (2R+1)^2 window) marks the band
   along strong edges next to highlights (local max luma 150..200 ramp); inside it, chroma whose hue is purple / magenta (U > 0 and V > 0) or green (U < 0 and V < 0)
   is pulled towards grey. Strength 1: purple x0.7, green x0.35; 2: purple + green full; 3: as 2 with a wider band
   (contrast threshold 12..40 instead of 18..56). X96_117: strength >= 2 first pulls chroma to its 5x5 median in the band.
   Returns the processed chroma pixel count, < 0 = skipped. Needs q_mmap(). */
#ifndef DF_R
#define DF_R 3                       /* window radius in chroma px (3 = 6 full-res px either side) */
#endif
#define DF_T0 18                     /* luma contrast where the band starts (8-bit) */
#define DF_T1 56                     /* full strength */
#define DF_MAXC (4096 * 3072)        /* chroma pixels (50 MP) */
static unsigned char* df_y; static unsigned char* df_a; static unsigned char* df_b; static unsigned char* df_m;
#define DF_H0 150                    /* fringes come from highlights: local max luma ramp 150..200 */
#define DF_H1 200

static int df_run(unsigned char* ly, int lw, int lh, int lxs, int lys,
                  unsigned char* cp, int cw, int ch, int cxs, int cys, int ccs, int strength) {
    if (strength <= 0 || !ly || !cp || cw <= 2 * DF_R + 2 || ch <= 2 * DF_R + 2) return -1;
    if ((i64)cw * ch > DF_MAXC || lw < 2 * cw - 1 || lh < 2 * ch - 1) return -2;
    if (!df_y) { df_y = (unsigned char*)q_mmap(DF_MAXC); df_a = (unsigned char*)q_mmap(DF_MAXC); df_b = (unsigned char*)q_mmap(DF_MAXC); df_m = (unsigned char*)q_mmap(DF_MAXC); }
    if (!df_y || !df_a || !df_b || !df_m) return -3;
    /* 1: luma at chroma resolution */
    for (int y = 0; y < ch; ++y) {
        int y0 = 2 * y, y1 = 2 * y + 1 < lh ? 2 * y + 1 : 2 * y;
        unsigned char* r0 = ly + (i64)y0 * lys; unsigned char* r1 = ly + (i64)y1 * lys; unsigned char* o = df_y + (i64)y * cw;
        for (int x = 0; x < cw; ++x) {
            int x0 = 2 * x * lxs, x1 = (2 * x + 1 < lw ? 2 * x + 1 : 2 * x) * lxs;
            o[x] = (unsigned char)((r0[x0] + r0[x1] + r1[x0] + r1[x1] + 2) >> 2);
        }
    }
    /* 2: horizontal max -> a, min -> b */
    for (int y = 0; y < ch; ++y) {
        unsigned char* s = df_y + (i64)y * cw; unsigned char* A = df_a + (i64)y * cw; unsigned char* B = df_b + (i64)y * cw;
        for (int x = 0; x < cw; ++x) {
            int lo = x - DF_R < 0 ? 0 : x - DF_R, hi = x + DF_R >= cw ? cw - 1 : x + DF_R, mx = 0, mn = 255;
            for (int k = lo; k <= hi; ++k) { int v = s[k]; if (v > mx) mx = v; if (v < mn) mn = v; }
            A[x] = (unsigned char)mx; B[x] = (unsigned char)mn;
        }
    }
    /* 3: vertical max / min -> contrast in df_y (luma no longer needed) */
    for (int x = 0; x < cw; ++x) {
        for (int y = 0; y < ch; ++y) {
            int lo = y - DF_R < 0 ? 0 : y - DF_R, hi = y + DF_R >= ch ? ch - 1 : y + DF_R, mx = 0, mn = 255;
            for (int k = lo; k <= hi; ++k) { int a = df_a[(i64)k * cw + x], b = df_b[(i64)k * cw + x]; if (a > mx) mx = a; if (b < mn) mn = b; }
            df_y[(i64)y * cw + x] = (unsigned char)(mx - mn); df_m[(i64)y * cw + x] = (unsigned char)mx;
        }
    }
    /* 4: chroma */
    int kp = strength == 1 ? 180 : 256, kg = strength == 1 ? 90 : 256;
    int t0 = strength >= 3 ? 12 : DF_T0, t1 = strength >= 3 ? 40 : DF_T1;
    i64 n = 0;
    /* X96_117: strength >= 2: chroma copy (df_a = U, df_b = V) for a 5x5 median pull inside the band (false colour /
       red-blue fringes on fine high-contrast detail are not purple, so the hue test alone leaves them) */
    if (strength >= 2)
        for (int y = 0; y < ch; ++y) {
            unsigned char* row = cp + (i64)y * cys;
            for (int x = 0; x < cw; ++x) { df_a[(i64)y * cw + x] = row[(i64)x * cxs]; df_b[(i64)y * cw + x] = row[(i64)x * cxs + ccs]; }
        }
    for (int y = 0; y < ch; ++y) {
        unsigned char* row = cp + (i64)y * cys; unsigned char* E = df_y + (i64)y * cw;
        for (int x = 0; x < cw; ++x) {
            int e = E[x]; if (e <= t0) continue;
            int hm = df_m[(i64)y * cw + x]; if (hm <= DF_H0) continue;
            int z = e >= t1 ? 256 : (e - t0) * 256 / (t1 - t0);
            if (hm < DF_H1) z = z * (hm - DF_H0) / (DF_H1 - DF_H0);
            unsigned char* c = row + (i64)x * cxs; int u = c[0] - 128, v = c[ccs] - 128, h;
            if (strength >= 2 && x >= 2 && y >= 2 && x < cw - 2 && y < ch - 2) {
                unsigned char su[25], sv[25]; int k = 0;
                for (int dy = -2; dy <= 2; ++dy) for (int dx = -2; dx <= 2; ++dx) { i64 o = (i64)(y + dy) * cw + x + dx; su[k] = df_a[o]; sv[k] = df_b[o]; ++k; }
                for (int i = 1; i < 25; ++i) { unsigned char t = su[i]; int j = i; while (j > 0 && su[j - 1] > t) { su[j] = su[j - 1]; --j; } su[j] = t; }
                for (int i = 1; i < 25; ++i) { unsigned char t = sv[i]; int j = i; while (j > 0 && sv[j - 1] > t) { sv[j] = sv[j - 1]; --j; } sv[j] = t; }
                int mu = su[12] - 128, mv = sv[12] - 128;
                u += (mu - u) * z >> 8; v += (mv - v) * z >> 8;
                c[0] = (unsigned char)(128 + u); c[ccs] = (unsigned char)(128 + v); ++n;
            }
            if (u > 0 && v > 0) { int m = u < v ? u : v; h = (m >= 4 ? 256 : m * 256 / 4) * kp >> 8;   /* X96_117: full from 4 (was 10): weak pink fringes too */ }
            else if (u < 0 && v < 0) { int m = u > v ? -u : -v; h = (m >= 4 ? 256 : m * 256 / 4) * kg >> 8; }
            else continue;
            int f = 256 - (z * h >> 8);                /* 256 = keep, 0 = grey */
            c[0] = (unsigned char)(128 + (u * f >> 8)); c[ccs] = (unsigned char)(128 + (v * f >> 8)); ++n;
        }
    }
    return (int)(n > 0x7fffffff ? 0x7fffffff : n);
}
