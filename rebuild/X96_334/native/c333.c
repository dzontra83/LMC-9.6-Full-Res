/* X96_333: lamp plateau fix on GCam's final 8-bit RGB (InterleavedImageU8), in place. Original code.
 * Owner 2026-12-12: wall-lamp spots in 12 MP (DCG and normal) are clipped in the RAW and GCam renders the clipped area
 * as one flat patch below white with a lavender cast (HDR+e: 86k px at 216/204/221 - G lowest by 13..18).
 * 1 histogram of luma Y = (77R + 150G + 29B + 128) >> 8 of near-neutral / lavender pixels (colour weight >= 1/2, see
 *   x333_cw), every 2nd pixel / row.
 * 2 plateau P = the top of a clipped patch: a cliff in that histogram (see below). Checked on all 60 owner JPEGs of
 *   2026-12-12: fires on the clipped wall lamps / tubes, not on rooms, streets, billboards or traffic lights.
 * 3 pixels with Y > P - 56: weight w = smoothstep((Y - (P - 56)) / 56) x colour weight (x256);
 *   every channel moves towards the pixel's max channel by w (neutral), then up towards 255 by w^2 (white, soft edge).
 *   Coloured pixels (colour weight 0) and everything darker than P - 56 are untouched.
 * Integer only, no allocation, no libc. Returns pixels changed (>= 0), 0 when no plateau, -1 on bad geometry.
 * JNI: Java_X96Cfa187_c is redirected to wrap333: flags bit 24 runs this pass; the remaining flags go to the 212 code. */
typedef unsigned char u8;
#define X333_BIT (1 << 24)
static inline int x333_mx(int a, int b, int c) { int m = a > b ? a : b; return m > c ? m : c; }
static inline int x333_mn(int a, int b, int c) { int m = a < b ? a : b; return m < c ? m : c; }
/* colour weight (x256): near-neutral (max - min <= 24) 256, fading to 0 at 48; the clipped-highlight lavender family
 * (G lowest, |R - B| <= 32) is accepted up to max - min 64, fading to 0 at 96 (owner 173552736: core 211/183/232). */
static inline int x333_cw(int R, int G, int B) {
    int c = x333_mx(R, G, B) - x333_mn(R, G, B), d = R - B; if (d < 0) d = -d;
    int lo = 24, hi = 48;
    if (G <= R && G <= B && d <= 32) { lo = 64; hi = 96; }
    return c <= lo ? 256 : c >= hi ? 0 : (hi - c) * 256 / (hi - lo);
}
static int x333_run(u8 *p, int w, int h, int xs, int ys, int cs) {
    if (!p || w < 64 || h < 64 || cs < 1 || xs < 3 * cs || ys < w * xs) return -1;
    unsigned hist[256]; unsigned n = 0;
    for (int i = 0; i < 256; i++) hist[i] = 0;
    for (int y = 0; y < h; y += 2) {
        u8 *r = p + (long)y * ys;
        for (int x = 0; x < w; x += 2, r += 2 * xs) {
            int R = r[0], G = r[cs], B = r[2 * cs]; n++;
            if (x333_cw(R, G, B) >= 128) hist[(77 * R + 150 * G + 29 * B + 128) >> 8]++;
        }
    }
    /* clipped plateau = the highest level 170..245 where: the 10 levels up to it hold >= 0.1 % of the samples,
     * the 12 levels from +3 above hold <= 1/8 of that (a cliff: nothing brighter), the top level itself still holds
     * >= 1/20 of the band's mean, and either the band is >= 2.5x the 10 levels below it (a bump) or the 4 top levels'
     * mean is >= 1.5x the mean of the 8 levels below them (a spike on a halo; owner 19:51 tele ZSL: 1.90, storage-room
     * wall 1.28) - not a fading tail. */
    int P = 0;
    for (int top = 245; top >= 170 && !P; top--) {
        unsigned band = 0, above = 0, below = 0, hi4 = 0, lo8 = 0;
        for (int v = top - 9; v <= top; v++) band += hist[v];
        for (int v = top + 3; v < top + 15 && v < 256; v++) above += hist[v];
        for (int v = top - 19; v < top - 9; v++) below += hist[v];
        for (int v = top - 3; v <= top; v++) hi4 += hist[v];
        for (int v = top - 11; v < top - 3; v++) lo8 += hist[v];
        if ((unsigned long long)band * 1000 >= n && above * 8 <= band && hist[top] * 200 >= band &&
            (band * 10 >= below * 25 || hi4 * 2 * 10 >= lo8 * 15)) P = top;
    }
    if (!P) return 0;
    int lo = P - 56, changed = 0;
    for (int y = 0; y < h; y++) {
        u8 *r = p + (long)y * ys;
        for (int x = 0; x < w; x++, r += xs) {
            int R = r[0], G = r[cs], B = r[2 * cs], mx = x333_mx(R, G, B);
            int Y = (77 * R + 150 * G + 29 * B + 128) >> 8;
            if (Y <= lo) continue;
            int cw = x333_cw(R, G, B); if (!cw) continue;
            int t = (Y - lo) * 256 / 56; if (t > 256) t = 256;
            int wt = (((t * t * (768 - 2 * t)) >> 16) * cw) >> 8;
            int L = ((255 - mx) * wt * wt) >> 16;
            int R2 = R + (((mx - R) * wt) >> 8) + L, G2 = G + (((mx - G) * wt) >> 8) + L, B2 = B + (((mx - B) * wt) >> 8) + L;
            if (R2 > 255) R2 = 255; if (G2 > 255) G2 = 255; if (B2 > 255) B2 = 255;
            if (R2 != R || G2 != G || B2 != B) { r[0] = (u8)R2; r[cs] = (u8)G2; r[2 * cs] = (u8)B2; changed++; }
        }
    }
    return changed;
}
#ifndef X333_HOST
extern int old_c(void *, void *, long long, int, int, int, int, int, int, int);
__attribute__((visibility("default"), section(".text.entry")))
int wrap333(void *env, void *cls, long long addr, int w, int h, int xs, int ys, int cs, int strength, int flags) {
    if (!(flags & X333_BIT)) return old_c(env, cls, addr, w, h, xs, ys, cs, strength, flags);
    int n = x333_run((u8 *)(__UINTPTR_TYPE__)addr, w, h, xs, ys, cs);
    flags &= ~X333_BIT;
    if (!flags) return n;
    int m = old_c(env, cls, addr, w, h, xs, ys, cs, strength, flags);
    return m < 0 ? m : m + (n > 0 ? n : 0);
}
#else
int x333_host(u8 *p, int w, int h, int xs, int ys, int cs) { return x333_run(p, w, h, xs, ys, cs); }
#endif
