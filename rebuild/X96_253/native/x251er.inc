/* X96_251: ER remosaic of the 50 MP quad RAW on the GPU (included at the end of x217gl.c, after x242gpu.inc).
 * GPL-3.0: a port of libtbin's quad.c mode 0 (QSC, pass A, M, C) by Ed (RawR) - see LICENSE-RAWR.
 * Called by libtbin (rebuilt from the X96_136 sources + the X96_251 hook), which finds the exported x251_er_gpu through
 * /proc/self/maps and this lib's dynamic symbol table. Own EGL context (separate from X96_242's night denoise, so the two
 * can run at the same time on different threads), ES 3.2 when offered, else 3.1 + OES_gpu_shader5 for 'precise'.
 * The thread's current context is saved and restored. Function pointers come from X96_242's resolver (x242_resolve).
 * Work in bands of X251_B output rows with halos (rows are independent across bands; bit-exact with the CPU on Mesa,
 * tools/er_gpu/er_band.py and native/test_x251.py):
 *   source / corrected rows [y0 - 16, y1 + 16), green rows [y0 - 10, y1 + 10), moment block rows (y0 >> 1) - 4 ..
 *   ((y1 - 1) >> 1) + 4, output rows [y0, y1) read back straight into dst (rgba32ui = 8 pixels per texel).
 * src: original quad RAW (u16, rsw pixels per row), qt: [3][4][24][32] inverse gains of this shot (q_qtab),
 * tb: 16 tap counts + 1024 x (dbx, dby, sp bits, 0) (q_taps), dst: dsw pixels per row (multiple of 8).
 * Returns 0, or < 0 (nothing usable written: the caller runs the CPU passes). x251_st: 0 rc, 1 ms, 2 bands, 3 ES minor,
 * 4 failed stage, 5 GL error, 6 calls, 7 compile log length. X96_253: src == 0 -> warm-up only (EGL context + programs). */
#include "x251_glsl.h"
int x251_st[8];
static struct {
    int init, minor; X242P ctx, surf; GLuint prog[4];
    void (*gbf)(GLsizei, GLuint *); void (*bbf)(GLenum, GLuint); void (*bfd)(GLenum, long, const void *, GLenum);
    void (*bbb)(GLenum, GLuint, GLuint); void (*dbf)(GLsizei, const GLuint *);
} XE;
static X242P x251_sd, x251_sc, x251_sdr, x251_srd;
/* X96_253 rev 3: textures / buffers / framebuffer kept between frames (same width): the first frame of a shot used to pay
   for allocating ~120 MB of GPU memory; freed and made again only when the width changes or on an error.
   Rev 4: bands of 256 rows (X251_B), so the kept textures take ~32 MB instead of ~120 MB (the owner's camera was
   killed when a second ER shot started while the first was still processing) */
static struct { int w; GLuint ts, tc, tg, tm, to, bq, bt, fb; } XR;
static void x251_free(void) {
    if (!XR.w) return;
    X.bfb(0x8D40, 0); X.dfb(1, &XR.fb); XE.dbf(1, &XR.bq); XE.dbf(1, &XR.bt);
    X.dtx(1, &XR.ts); X.dtx(1, &XR.tc); X.dtx(1, &XR.tg); X.dtx(1, &XR.tm); X.dtx(1, &XR.to); XR.w = 0;
}
static volatile int x251_busy;
static void x251_leave_(void);
static GLuint x251_prog(int pass) {
    static const char v2[] = "#version 320 es\n#define ER_PASS ", v1[] = "#version 310 es\n#define ER_PASS ";
    static char hd[64]; const char *v = XE.minor >= 2 ? v2 : v1;
    int n = 0; while (v[n]) { hd[n] = v[n]; n++; } hd[n++] = (char)('0' + pass); hd[n++] = '\n'; hd[n] = 0;
    const char *src[2] = {hd, x251_er_glsl};
    GLuint s = X.csh(0x91B9); X.ss(s, 2, src, 0); X.cc(s);
    GLint ok = 0; X.giv(s, 0x8B81, &ok);
    if (!ok) { X.gil(s, sizeof(x217_log) - 1, 0, x217_log); x251_st[7] = x217_len(x217_log); X.dsh(s); return 0; }
    GLuint p = X.cpr(); X.ash(p, s); X.lnk(p); X.dsh(s); X.gpiv(p, 0x8B82, &ok);
    return ok ? p : 0;
}
static int x251_enter(void) {
    if (!XE.init) {
        if (!X.csh) { int r = x242_resolve(); if (r < 0) return r; }
#define X251_F(f, nm) if (!(*(void **)&XE.f = x242_fn(nm))) return -(200 + __LINE__ % 1000)
        X251_F(gbf, "glGenBuffers"); X251_F(bbf, "glBindBuffer"); X251_F(bfd, "glBufferData"); X251_F(bbb, "glBindBufferBase");
        X251_F(dbf, "glDeleteBuffers");
#undef X251_F
        X242P dpy = X.gd(0); if (!dpy) return -3;
        int ma = 0, mi = 0; if (!X.ei(dpy, &ma, &mi)) return -4;
        if (!X.dpy) X.dpy = dpy;
        const char *ex = X.eqs(X.dpy, 0x3055);
        int surfl = x242_has(ex, "EGL_KHR_surfaceless_context");
        int ca[] = {0x3040, 0x40, 0x3033, surfl ? 0 : 1, 0x3038};
        X242P cfg = 0; int nc = 0;
        if (!X.ecf(X.dpy, ca, &cfg, 1, &nc) || nc < 1) return -5;
        int at[] = {0x3098, 3, 0x30FB, 2, 0x3038};
        XE.ctx = X.ecx(X.dpy, cfg, 0, at); XE.minor = 2;
        if (!XE.ctx) { at[3] = 1; XE.ctx = X.ecx(X.dpy, cfg, 0, at); XE.minor = 1; }
        if (!XE.ctx) return -6;
        if (!surfl) { int pa[] = {0x3057, 1, 0x3056, 1, 0x3038}; XE.surf = X.eps(X.dpy, cfg, pa); if (!XE.surf) return -7; }
        XE.init = 1;
    }
    x251_sd = X.gcd(); x251_sc = X.gcc(); x251_sdr = X.gcs(0x3059); x251_srd = X.gcs(0x305A);
    if (!X.emc(X.dpy, XE.surf, XE.surf, XE.ctx)) return -8;
    if (!XE.prog[0]) for (int k = 0; k < 4; k++) if (!(XE.prog[k] = x251_prog(k + 1))) { XE.prog[0] = 0; x251_leave_(); return -(10 + k); }
    return 0;
}
static void x251_leave_(void) {
    if (x251_sc) X.emc(x251_sd, x251_sdr, x251_srd, x251_sc);
    else X.emc(X.dpy, 0, 0, 0);
}
#ifndef X251_B
#define X251_B 256
#endif
__attribute__((visibility("default"))) int x251_er_gpu(const unsigned short *src, int rsw, int w, int h, int black,
                                                       const float *qt, const int *tb, unsigned short *dst, int dsw) {
    int z = 0;
    if (!__atomic_compare_exchange_n(&x251_busy, &z, 1, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST)) return x251_st[0] = -1;
    x251_st[6]++; x251_st[4] = 0; x251_st[5] = 0; x251_st[2] = 0;
    long long t0 = x242_now();
    if (!src) {                                    /* X96_253 rev 3: warm-up = the whole pipeline once on a blank 8160 x 64 strip:
                                                      context, programs, the band textures at full size, first dispatches */
        static unsigned short ws[8160 * 64], wd[8160 * 64]; static float wq[3 * 4 * 24 * 32]; static int wt[16 + 1024 * 4];
        for (int i = 0; i < 3 * 4 * 24 * 32; i++) wq[i] = 1.f;
        src = ws; rsw = 8160; w = 8160; h = 64; black = 64; qt = wq; tb = wt; dst = wd; dsw = 8160;
    }
    if (w < 64 || h < 64 || (w & 7) || (h & 3) || (dsw & 7) || rsw < w || dsw < w) { x251_busy = 0; return x251_st[0] = -2; }
    int rc = x251_enter();
    if (rc < 0) { x251_busy = 0; x251_st[4] = rc; return x251_st[0] = rc; }
    x251_st[3] = XE.minor;
    const int B = X251_B, H = h, W = w, bh = (h + 1) / 2, mw = ((w + 1) / 2 + 1) / 2;
    int stage = 0;
    if (XR.w != W) {
        x251_free();
        XR.ts = x242_tex(W, B + 32, 0x8234, 0); XR.tc = x242_tex(W, B + 32, 0x8236, 0); XR.tg = x242_tex(W, B + 20, 0x8236, 0);
        XR.tm = x242_tex(mw, B / 2 + 10, 0x8814, 0); XR.to = x242_tex(W / 8, B, 0x8D70, 0);
        XE.gbf(1, &XR.bq); XE.gbf(1, &XR.bt); X.gfb(1, &XR.fb); XR.w = W;
    }
    GLuint ts = XR.ts, tc = XR.tc, tg = XR.tg, tm = XR.tm, to = XR.to, bq = XR.bq, bt = XR.bt, fb = XR.fb;
    XE.bbf(0x90D2, bq); XE.bfd(0x90D2, 3 * 4 * 24 * 32 * 4, qt, 0x88E4);
    XE.bbf(0x90D2, bt); XE.bfd(0x90D2, (16 + 1024 * 4) * 4, tb, 0x88E4);
    X.bfb(0x8D40, fb); X.ftx(0x8D40, 0x8CE0, 0x0DE1, to, 0);
    if ((x251_st[5] = (int)X.ge())) { stage = 1; goto fail; }
    GLuint P1 = XE.prog[0], P2 = XE.prog[1], P3 = XE.prog[2], P4 = XE.prog[3];
    for (int y0 = 0; y0 < H; y0 += B) {
        int y1 = y0 + B < H ? y0 + B : H;
        int s0 = y0 - 16 > 0 ? y0 - 16 : 0, s1 = y1 + 16 < H ? y1 + 16 : H;
        int g0 = y0 - 10 > 0 ? y0 - 10 : 0, g1 = y1 + 10 < H ? y1 + 10 : H;
        int m0 = (y0 >> 1) - 4 > 0 ? (y0 >> 1) - 4 : 0, m1 = ((y1 - 1) >> 1) + 5 < bh ? ((y1 - 1) >> 1) + 5 : bh;
        X.btx(0x0DE1, ts); X.psi(0x0CF5, 2); X.psi(0x0CF2, rsw);
        X.tsi(0x0DE1, 0, 0, 0, W, s1 - s0, 0x8D94, 0x1403, src + (long long)s0 * rsw); X.psi(0x0CF2, 0);
        X.use(P1); X.u4i(X.gul(P1, "geo"), W, H, black, 0); X.u4i(X.gul(P1, "band"), s0, s1 - s0, s0, 0); x242_bind(P1, 0, "src", ts);
        XE.bbb(0x90D2, 1, bq); X.bit(0, tc, 0, 0, 0, 0x88B9, 0x8236);
        X.dc((GLuint)(W + 15) / 16, (GLuint)(s1 - s0 + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        X.use(P2); X.u4i(X.gul(P2, "geo"), W, H, black, 0); X.u4i(X.gul(P2, "band"), g0 / 2, (g1 - g0 + 1) / 2, s0, g0); x242_bind(P2, 0, "src", tc);
        X.bit(0, tg, 0, 0, 0, 0x88B9, 0x8236);
        X.dc((GLuint)((W + 1) / 2 + 15) / 16, (GLuint)((g1 - g0 + 1) / 2 + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        X.use(P3); X.u4i(X.gul(P3, "geo"), W, H, black, 0); X.u4i(X.gul(P3, "band"), m0, m1 - m0, s0, g0);
        x242_bind(P3, 0, "src", tc); x242_bind(P3, 1, "grn", tg); X.bit(0, tm, 0, 0, 0, 0x88B9, 0x8814);
        X.dc((GLuint)((W + 1) / 2 + 15) / 16, (GLuint)(m1 - m0 + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        X.use(P4); X.u4i(X.gul(P4, "geo"), W, H, black, 0); X.u4i(X.gul(P4, "band"), y0, y1 - y0, s0, g0); X.u1i(X.gul(P4, "oym"), m0);
        x242_bind(P4, 0, "src", tc); x242_bind(P4, 1, "grn", tg); x242_bind(P4, 2, "mom", tm); XE.bbb(0x90D2, 1, bt);
        X.bit(0, to, 0, 0, 0, 0x88B9, 0x8D70);
        X.dc((GLuint)(W / 8 + 15) / 16, (GLuint)(y1 - y0 + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        if ((x251_st[5] = (int)X.ge())) { stage = 2; goto fail; }
        X.psi(0x0D02, dsw / 8); X.psi(0x0D05, 4);
        X.rp(0, 0, W / 8, y1 - y0, 0x8D99, 0x1405, dst + (long long)y0 * dsw); X.psi(0x0D02, 0);
        if ((x251_st[5] = (int)X.ge())) { stage = 3; goto fail; }
        x251_st[2]++;
    }
    X.bfb(0x8D40, 0);
    x251_leave_();
    x251_st[1] = (int)(x242_now() - t0); x251_busy = 0;
    return x251_st[0] = 0;
fail:
    x251_free();
    x251_leave_();
    x251_st[4] = stage; x251_st[1] = (int)(x242_now() - t0); x251_busy = 0;
    return x251_st[0] = -20 - stage;
}
/* stats for libtbin's log line: i 0..7 */
__attribute__((visibility("default"))) int x251_er_stat(int i) { return i >= 0 && i < 8 ? x251_st[i] : 0; }
