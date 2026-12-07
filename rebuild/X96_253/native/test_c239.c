/* Host test for X96_239 (large off-screen draws split into scissored strips with glFlush between them): strip cover,
 * scissor state put back, default framebuffer / transform feedback / small targets / off pass through, existing
 * scissor intersected, counters. Build: cc -DX96_HOSTTEST test_c239.c x217gl.c */
#include <stdio.h>
#include <string.h>
typedef unsigned GLenum; typedef int GLint; typedef int GLsizei;
void x239_test_set(void *da, void *de, void *giv, void *ise, void *en, void *dis, void *sci, void *fl);
void x239_test_da(GLenum m, GLint f, GLsizei c);
void x239_test_de(GLenum m, GLsizei c, GLenum t, const void *i);
extern int x217_st[32]; extern int x239_on; extern long x239_px;
static GLint fbo = 5, tf, vp[4], sbox[4] = {1, 2, 3, 4}; static int scon, draws, flushes, seq[4096], nseq;
static unsigned char cover[6144][64];       /* rows x (cols / 128) */
static void giv(GLenum p, GLint *v) {
    if (p == 0x8CA6) *v = fbo; else if (p == 0x8E24) *v = tf;
    else if (p == 0x0BA2) memcpy(v, vp, sizeof vp); else if (p == 0x0C10) memcpy(v, sbox, sizeof sbox);
}
static unsigned char ise(GLenum p) { return p == 0x0C11 ? (unsigned char)scon : 0; }
static void en(GLenum p) { if (p == 0x0C11) scon = 1; }
static void dis(GLenum p) { if (p == 0x0C11) scon = 0; }
static void sci(GLint x, GLint y, GLsizei w, GLsizei h) { sbox[0] = x; sbox[1] = y; sbox[2] = w; sbox[3] = h; }
static void fl(void) { flushes++; if (nseq < 4096) seq[nseq++] = 'F'; }
static void paint(void) {                    /* what a full-viewport draw touches under the current scissor */
    long x0 = vp[0], y0 = vp[1], x1 = vp[0] + vp[2], y1 = vp[1] + vp[3];
    if (scon) { if (sbox[0] > x0) x0 = sbox[0]; if (sbox[1] > y0) y0 = sbox[1]; if (sbox[0] + sbox[2] < x1) x1 = sbox[0] + sbox[2]; if (sbox[1] + sbox[3] < y1) y1 = sbox[1] + sbox[3]; }
    for (long y = y0; y < y1; y++) for (long x = x0; x < x1; x += 128) cover[y][x / 128]++;
}
static void da(GLenum m, GLint f, GLsizei c) { (void)m; (void)f; (void)c; draws++; if (nseq < 4096) seq[nseq++] = 'D'; paint(); }
static void de(GLenum m, GLsizei c, GLenum t, const void *i) { (void)m; (void)c; (void)t; (void)i; draws++; paint(); }
static void reset(void) { memset(cover, 0, sizeof cover); draws = flushes = nseq = 0; }
static int check_once(long x0, long y0, long x1, long y1) {
    for (long y = 0; y < 6144; y++) for (long x = 0; x < 8192; x += 128) {
        int in = y >= y0 && y < y1 && x >= x0 && x < x1;
        if (cover[y][x / 128] != in) return 0;
    }
    return 1;
}
int main(void) {
    x239_test_set((void *)da, (void *)de, (void *)giv, (void *)ise, (void *)en, (void *)dis, (void *)sci, (void *)fl);
    vp[0] = 0; vp[1] = 0; vp[2] = 8192; vp[3] = 6144;
    x239_on = 0; reset(); x239_test_da(4, 0, 3);
    if (draws != 1 || flushes || !check_once(0, 0, 8192, 6144)) { puts("off must pass through"); return 1; }
    x239_on = 1; x239_px = 2097152; reset(); scon = 0; sbox[0] = 1; sbox[1] = 2; sbox[2] = 3; sbox[3] = 4;
    x239_test_da(4, 0, 3);
    if (draws != 24 || flushes != 23 || !check_once(0, 0, 8192, 6144)) { printf("50 MP: draws %d flushes %d\n", draws, flushes); return 2; }
    for (int i = 0; i < nseq; i++) if (seq[i] != (i % 2 ? 'F' : 'D')) { puts("flush must sit between strips"); return 3; }
    if (scon || sbox[0] != 1 || sbox[1] != 2 || sbox[2] != 3 || sbox[3] != 4) { puts("scissor state not put back"); return 4; }
    if (x217_st[26] != 1 || x217_st[27] != 1 || x217_st[28] != 24 || x217_st[30] != 49152) { puts("counters"); return 5; }
    reset(); vp[2] = 4096; vp[3] = 3072; x239_test_de(4, 6, 0x1403, 0);   /* 12.6 Mpx -> 6 strips */
    if (draws != 6 || !check_once(0, 0, 4096, 3072)) { printf("12 Mpx: draws %d\n", draws); return 6; }
    reset(); scon = 1; sbox[0] = 128; sbox[1] = 1000; sbox[2] = 3072; sbox[3] = 2000; x239_test_da(4, 0, 3);
    if (draws < 2 || !check_once(128, 1000, 3200, 3000) || !scon || sbox[0] != 128 || sbox[1] != 1000 || sbox[2] != 3072 || sbox[3] != 2000) { puts("existing scissor"); return 7; }
    scon = 0; reset(); vp[2] = 1920; vp[3] = 1440; x239_test_da(4, 0, 3);
    if (draws != 1 || flushes) { puts("small target must pass through"); return 8; }
    vp[2] = 8192; vp[3] = 6144; fbo = 0; reset(); x239_test_da(4, 0, 3);
    if (draws != 1 || flushes) { puts("default framebuffer must pass through"); return 9; }
    fbo = 5; tf = 1; reset(); x239_test_da(4, 0, 3);
    if (draws != 1 || flushes) { puts("transform feedback must pass through"); return 10; }
    tf = 0; x239_px = 4 * 262144; reset(); x239_test_da(4, 0, 3);
    if (draws != 48 || !check_once(0, 0, 8192, 6144)) { printf("1 Mpx strips: draws %d\n", draws); return 11; }
    vp[1] = 7; vp[3] = 6137; x239_px = 2097152; reset(); x239_test_da(4, 0, 3);
    if (!check_once(0, 7, 8192, 6144)) { puts("odd viewport"); return 12; }
    printf("test_c239 OK: large=%d split=%d strips=%d maxKpx=%d\n", x217_st[26], x217_st[27], x217_st[28], x217_st[30]);
    return 0;
}
