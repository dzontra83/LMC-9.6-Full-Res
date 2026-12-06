/* X96_245 host test: highlight stretch with shoulder vs X96_119 (libtbin, X96_136 source logic re-stated here). */
#include <stdio.h>
#include <stdlib.h>
int x245_hs(unsigned char *ly, int lw, int lh, int lxs, int lys);
static int old119(unsigned char *ly, int n, int p) {   /* X96_119 curve, for comparison: clipped count */
    const int k = 128, w = 48, T = 245; double g1 = (double)(T - p) / (double)(p - k - w / 2); if (g1 > 0.35) g1 = 0.35;
    int clip = 0;
    for (int i = 0; i < n; i++) { int v = ly[i]; double f = v; if (v > k + w) f = v + g1 * (w / 2.0 + (v - k - w)); else if (v > k) f = v + g1 * (double)(v - k) * (v - k) / (2.0 * w); if (f >= 254.5) clip++; }
    return clip;
}
int main(void) {
    int W = 512, H = 512, n = W * H, fails = 0; unsigned char *a = malloc(n), *b = malloc(n);
    for (int i = 0; i < n; i++) { int v = 60 + (i * 7919) % 160; a[i] = (unsigned char)v; }        /* mid tones 60..219 */
    for (int i = 0; i < 150; i++) a[(i * 1031) % n] = (unsigned char)(221 + i % 35);                 /* "lamp": 221..255 */
    for (int i = 0; i < n; i++) b[i] = a[i];
    x245_hs(b, W, H, 1, W);
    int clip_in = 0, clip_new = 0, mono = 1, same_mid = 1;
    for (int i = 0; i < n; i++) { clip_in += a[i] >= 255; clip_new += b[i] >= 255; }
    for (int i = 0; i < n; i++) for (int j = 0; j < 1; j++) {}
    int lut[256]; for (int v = 0; v < 256; v++) lut[v] = -1;
    for (int i = 0; i < n; i++) { if (lut[a[i]] >= 0 && lut[a[i]] != b[i]) mono = 0; lut[a[i]] = b[i]; }
    int last = -1; for (int v = 0; v < 256; v++) if (lut[v] >= 0) { if (lut[v] < last) mono = 0; last = lut[v]; }
    for (int v = 0; v <= 128; v++) if (lut[v] >= 0 && lut[v] != v) same_mid = 0;
    int old = old119(a, n, 0);
    extern int Java_X96Cfa187_v(void *, void *); int st = Java_X96Cfa187_v(0, 0);
    printf("p99.9*1000+new = %d; clipped px: input %d, X96_119-style %s, X96_245 %d; monotonic %d; <=128 untouched %d\n", st, clip_in, "(see below)", clip_new, mono, same_mid);
    (void)old;
    int p = st / 1000, np = st % 1000;
    if (!(p >= 150 && p < 240 && np >= 240 && np <= 246)) { printf("FAIL p99.9 lift\n"); fails++; }
    if (clip_new > clip_in) { printf("FAIL new clipping\n"); fails++; }
    if (!mono || !same_mid) { printf("FAIL curve\n"); fails++; }
    /* 221..255 distinct inputs keep distinct outputs at the top (no flat clip) */
    int distinct = 0; for (int v = p + 1; v < 256; v++) if (lut[v] >= 0 && lut[v - 1] >= 0 && lut[v] != lut[v - 1]) distinct++;
    printf("levels above p99.9 kept distinct: %d of %d\n", distinct, 255 - p);
    if (distinct < (254 - np) - 1) { printf("FAIL shoulder detail\n"); fails++; }
    /* not applied when p99.9 >= 240 */
    for (int i = 0; i < n; i++) b[i] = a[i] < 200 ? a[i] + 45 : 255; x245_hs(b, W, H, 1, W);
    if (Java_X96Cfa187_v(0, 0) % 1000 != 0) { printf("FAIL bright scene changed\n"); fails++; }
    printf(fails ? "%d FAILED\n" : "X96_245 shoulder host test PASS\n", fails);
    return fails != 0;
}
