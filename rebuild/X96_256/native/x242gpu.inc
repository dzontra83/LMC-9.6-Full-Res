/* X96_242: GPU night denoise of GCam's final 8-bit RGB (included at the end of x217gl.c). Original code.
 * Replaces X96_212's CPU chroma NR (same algorithm, in float on the GPU) and adds a luma non-local-means pass the CPU
 * could not afford (x242_nr.glsl). Own EGL context (ES 3.1, EGL_IMG_context_priority LOW when offered, surfaceless or
 * a 1x1 pbuffer), kept between shots; the thread's current context is saved and restored around every call. EGL / GL
 * entry points come from libgcastartup.so's GOT, else eglGetProcAddress (the GOT's) - no new imports, the lib stays
 * freestanding. Hooked imports (glShaderSource, glDispatchCompute) are called through their saved originals.
 * Flow: CPU noise estimate (luma sigma per 32-level bin) -> per 512-row strip: upload, 4x4 low-res means -> CPU noise
 * floors of the low-res planes (same as X96_212) -> 5 a-trous passes -> per strip (4-row halo): luma, NLM + chroma +
 * highlight fix, read back, write into the image. Any failure before the first write returns < 0 and the caller runs the
 * CPU path; a later failure returns the pixels written so far (-1000 - stage marks it in x242_st).
 * X96_255: the CPU sigma / WB-grid measurement runs while the GPU does the low-res passes, and the per-strip pass is
 * pipelined: the strip's read-back goes into a pixel-pack buffer and is written into the image while the GPU works on the
 * next strip (the next strip's top halo is uploaded after that write, as before: same output).
 * x242_st: 0 rc, 1 ms, 2 strips, 3 luma Q8, 4 chroma Q8, 5..12 sigma x100 per bin, 13 context (1 surfaceless, 2 pbuffer),
 * 14 priority granted, 15 failed stage, 16 GL error, 17 neutral pull x100 (X96_244), 18 white-balance shift x100, 19 / 20 cast (B-Y)/Y (R-Y)/Y x1000, 21 share used x1000 (X96_247),
 * X96_255 ms: 24 noise floors, 25 context, 26 low-res means (upload), 27 a-trous + sigma + WB grid, 28 strips total,
 * 29 of which upload, 30 waiting for the GPU, 31 writing back; X96_256: 32 gentler bright-area luma NR on (1) / off (0) */
#include "x242_glsl.h"
typedef void *X242P;
int x242_st[33];
#ifdef X96_HOSTTEST
int x242_test_brightoff;
#endif
static struct {
    int init, kind, prio; X242P dpy, ctx, surf, prog[4];
    X242P (*gcd)(void); X242P (*gcc)(void); X242P (*gcs)(int); X242P (*gd)(X242P); unsigned (*ei)(X242P, int *, int *);
    unsigned (*ecf)(X242P, const int *, X242P *, int, int *); X242P (*ecx)(X242P, X242P, X242P, const int *);
    unsigned (*emc)(X242P, X242P, X242P, X242P); const char *(*eqs)(X242P, int); X242P (*eps)(X242P, X242P, const int *);
    unsigned (*eqc)(X242P, X242P, int, int *);
    GLuint (*csh)(GLenum); PFN_SS ss; void (*cc)(GLuint); PFN_GSIV giv; PFN_GSIL gil; GLuint (*cpr)(void); void (*ash)(GLuint, GLuint);
    void (*lnk)(GLuint); void (*gpiv)(GLuint, GLenum, GLint *); void (*dsh)(GLuint); void (*use)(GLuint); GLint (*gul)(GLuint, const char *);
    void (*u1i)(GLint, GLint); void (*u2i)(GLint, GLint, GLint); void (*u4i)(GLint, GLint, GLint, GLint, GLint); void (*u2f)(GLint, float, float);
    void (*u4f)(GLint, float, float, float, float); void (*u3f)(GLint, float, float, float); void (*u1fv)(GLint, GLsizei, const float *);
    void (*gtx)(GLsizei, GLuint *); void (*dtx)(GLsizei, const GLuint *); void (*btx)(GLenum, GLuint); void (*tst)(GLenum, GLsizei, GLenum, GLsizei, GLsizei);
    void (*tsi)(GLenum, GLint, GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, const void *); void (*tpi)(GLenum, GLenum, GLint); void (*atx)(GLenum);
    void (*bit)(GLuint, GLuint, GLint, unsigned char, GLint, GLenum, GLenum); void (*dc)(GLuint, GLuint, GLuint); void (*mb)(unsigned);
    void (*gfb)(GLsizei, GLuint *); void (*dfb)(GLsizei, const GLuint *); void (*bfb)(GLenum, GLuint); void (*ftx)(GLenum, GLenum, GLenum, GLuint, GLint);
    void (*rp)(GLint, GLint, GLsizei, GLsizei, GLenum, GLenum, void *); void (*psi)(GLenum, GLint); GLenum (*ge)(void); void (*fin)(void);
    void (*gbf)(GLsizei, GLuint *); void (*dbf)(GLsizei, const GLuint *); void (*bbf)(GLenum, GLuint); void (*bfd)(GLenum, long, const void *, GLenum);
    void *(*mbr)(GLenum, long, long, unsigned); unsigned char (*ubf)(GLenum);   /* X96_255: pixel-pack buffers */
} X;
#ifdef X96_HOSTTEST
static void *(*x242_res)(const char *);
void x242_test_set(void *(*res)(const char *)) { x242_res = res; X.init = 0; }
static void *x242_fn(const char *nm) { return x242_res ? x242_res(nm) : 0; }
static long long x242_now(void) { return 0; }
static long long x242_us(void) { return 0; }
#else
static u64x x242_base;
static void *x242_fn(const char *nm) {
    if (!x242_base) return 0;
    u64x *s = x239_slot(x242_base, nm);
    if (s && *s) return (void *)*s;
    if (!x239_gpa) { u64x *g = x239_slot(x242_base, "eglGetProcAddress"); x239_gpa = g && *g ? (PFN_GPA)(void *)*g : 0; }
    return x239_gpa ? x239_gpa(nm) : 0;
}
static long long x242_now(void) { long ts[2] = {0, 0}; x217_sc(113, 1, (long)ts, 0, 0, 0, 0); return (long long)ts[0] * 1000 + ts[1] / 1000000; }
static long long x242_us(void) { long ts[2] = {0, 0}; x217_sc(113, 1, (long)ts, 0, 0, 0, 0); return (long long)ts[0] * 1000000 + ts[1] / 1000; }
#endif
#define X242_F(f, nm) if (!(*(void **)&X.f = x242_fn(nm))) return -(100 + __LINE__ % 1000)
static int x242_resolve(void) {
#ifndef X96_HOSTTEST
    if (!x242_base) x242_base = x217_base();
    if (!x242_base) return -2;
#endif
    X242_F(gcd, "eglGetCurrentDisplay"); X242_F(gcc, "eglGetCurrentContext"); X242_F(gcs, "eglGetCurrentSurface");
    X242_F(gd, "eglGetDisplay"); X242_F(ei, "eglInitialize"); X242_F(ecf, "eglChooseConfig"); X242_F(emc, "eglMakeCurrent");
    X242_F(eqs, "eglQueryString"); X242_F(eps, "eglCreatePbufferSurface");
    *(void **)&X.eqc = x242_fn("eglQueryContext");
    if (x235_ecc) *(void **)&X.ecx = (void *)x235_ecc; else { X242_F(ecx, "eglCreateContext"); }   /* never through our 235 hook */
    X242_F(csh, "glCreateShader");
    if (x217_ss) X.ss = x217_ss; else { X242_F(ss, "glShaderSource"); }                          /* 217 hook: use the original */
    if (x217_cs) X.cc = x217_cs; else { X242_F(cc, "glCompileShader"); }
    X242_F(giv, "glGetShaderiv"); X242_F(gil, "glGetShaderInfoLog"); X242_F(cpr, "glCreateProgram"); X242_F(ash, "glAttachShader");
    X242_F(lnk, "glLinkProgram"); X242_F(gpiv, "glGetProgramiv"); X242_F(dsh, "glDeleteShader"); X242_F(use, "glUseProgram");
    X242_F(gul, "glGetUniformLocation"); X242_F(u1i, "glUniform1i"); X242_F(u2i, "glUniform2i"); X242_F(u4i, "glUniform4i");
    X242_F(u2f, "glUniform2f"); X242_F(u3f, "glUniform3f"); X242_F(u4f, "glUniform4f"); X242_F(u1fv, "glUniform1fv"); X242_F(gtx, "glGenTextures");
    X242_F(dtx, "glDeleteTextures"); X242_F(btx, "glBindTexture"); X242_F(tst, "glTexStorage2D"); X242_F(tsi, "glTexSubImage2D");
    X242_F(tpi, "glTexParameteri"); X242_F(atx, "glActiveTexture"); X242_F(bit, "glBindImageTexture");
    if (x239_dc) X.dc = x239_dc; else { X242_F(dc, "glDispatchCompute"); }                       /* 239 hook: original */
    X242_F(mb, "glMemoryBarrier"); X242_F(gfb, "glGenFramebuffers"); X242_F(dfb, "glDeleteFramebuffers"); X242_F(bfb, "glBindFramebuffer");
    X242_F(ftx, "glFramebufferTexture2D"); X242_F(rp, "glReadPixels"); X242_F(psi, "glPixelStorei"); X242_F(ge, "glGetError"); X242_F(fin, "glFinish");
    X242_F(gbf, "glGenBuffers"); X242_F(dbf, "glDeleteBuffers"); X242_F(bbf, "glBindBuffer"); X242_F(bfd, "glBufferData");
    X242_F(mbr, "glMapBufferRange"); X242_F(ubf, "glUnmapBuffer");
    return 1;
}
static int x242_has(const char *ex, const char *w) { return ex && x217_find(ex, x217_len(ex), w) >= 0; }
static GLuint x242_prog(int pass) {
    static char hd[64]; const char *v = "#version 310 es\n#define X242_PASS ";
    int n = 0; while (v[n]) { hd[n] = v[n]; n++; } hd[n++] = (char)('0' + pass); hd[n++] = '\n'; hd[n] = 0;
    const char *src[2] = {hd, x242_nr_glsl};
    GLuint s = X.csh(0x91B9); X.ss(s, 2, src, 0); X.cc(s);
    GLint ok = 0; X.giv(s, 0x8B81, &ok);
    if (!ok) { X.gil(s, sizeof(x217_log) - 1, 0, x217_log); X.dsh(s); return 0; }
    GLuint p = X.cpr(); X.ash(p, s); X.lnk(p); X.dsh(s); X.gpiv(p, 0x8B82, &ok);
    return ok ? p : 0;
}
/* make our context current (saving the thread's); 0 ok */
static X242P x242_sd, x242_sc_, x242_sdr, x242_srd;
static int x242_enter(void) {
    if (!X.init) {
        int r = x242_resolve(); if (r < 0) return r;
        X.dpy = X.gd(0); if (!X.dpy) return -3;
        int ma = 0, mi = 0; if (!X.ei(X.dpy, &ma, &mi)) return -4;
        const char *ex = X.eqs(X.dpy, 0x3055);
        int surfl = x242_has(ex, "EGL_KHR_surfaceless_context");
        int ca[] = {0x3040, 0x40, 0x3033, surfl ? 0 : 1, 0x3038};          /* ES3 renderable; pbuffer unless surfaceless */
        X242P cfg = 0; int nc = 0;
        if (!X.ecf(X.dpy, ca, &cfg, 1, &nc) || nc < 1) return -5;
        int at[8] = {0x3098, 3, 0x30FB, 1, 0x3038, 0, 0, 0};
        int pr = 0x3103;                                                                  /* LOW */
#ifndef X96_HOSTTEST
        /* X96_255: Download/x96_nrprio255_on.txt (read when the context is made, i.e. once per camera start) -> MEDIUM */
        if (x217_sc(48, -100, (long)"/storage/emulated/0/Download/x96_nrprio255_on.txt", 0, 0, 0, 0) == 0) pr = 0x3102;
#endif
        if (x242_has(ex, "EGL_IMG_context_priority")) { at[4] = 0x3100; at[5] = pr; at[6] = 0x3038; }
        X.ctx = X.ecx(X.dpy, cfg, 0, at);
        if (!X.ctx && at[4] == 0x3100) { at[4] = 0x3038; X.ctx = X.ecx(X.dpy, cfg, 0, at); }
        if (!X.ctx) return -6;
        int pv = 0; if (X.eqc) X.eqc(X.dpy, X.ctx, 0x3100, &pv);
        if (!surfl) { int pa[] = {0x3057, 1, 0x3056, 1, 0x3038}; X.surf = X.eps(X.dpy, cfg, pa); if (!X.surf) return -7; }
        X.kind = surfl ? 1 : 2; X.prio = pv;
        X.init = 1;
    }
    x242_sd = X.gcd(); x242_sc_ = X.gcc(); x242_sdr = X.gcs(0x3059); x242_srd = X.gcs(0x305A);
    x242_st[13] = X.kind; x242_st[14] = X.prio;
    if (!X.emc(X.dpy, X.surf, X.surf, X.ctx)) return -8;
    if (!X.prog[0]) for (int k = 0; k < 4; k++) if (!(X.prog[k] = (X242P)(u64x)x242_prog(k + 1))) return -(10 + k);
    return 0;
}
static void x242_leave(void) {
    if (x242_sc_) X.emc(x242_sd, x242_sdr, x242_srd, x242_sc_);
    else X.emc(X.dpy, 0, 0, 0);
}
/* luma noise sigma per 32-level bin, x100: |Y - mean of its 4 neighbours| on every 4th pixel, flattest half of each
 * bin (by a 4-px gradient), median * 1.4826 / sqrt(1.25); empty bins take the nearest measured one, floor 0.3. */
static void x242_sig(const unsigned char *p, int w, int h, int xs, int ys, int cs, float *sig) {
    static unsigned hg[8][512], he[8][256];
    for (int b = 0; b < 8; b++) { for (int i = 0; i < 512; i++) hg[b][i] = 0; for (int i = 0; i < 256; i++) he[b][i] = 0; }
#define X242Y(x, y) ((77 * p[(u64x)(y) * ys + (u64x)(x) * xs] + 150 * p[(u64x)(y) * ys + (u64x)(x) * xs + cs] + 29 * p[(u64x)(y) * ys + (u64x)(x) * xs + 2 * cs]))
    for (int pass = 0; pass < 2; pass++) {
        int med[8];
        if (pass) for (int b = 0; b < 8; b++) {
            unsigned t = 0, a = 0; for (int i = 0; i < 512; i++) t += hg[b][i];
            med[b] = 511; for (int i = 0; i < 512; i++) { a += hg[b][i]; if (2 * a >= t) { med[b] = i; break; } }
        }
        for (int y = 4; y + 4 < h; y += 4) for (int x = 4; x + 4 < w; x += 4) {
            int c = X242Y(x, y), b = c >> 13; if (b > 7) b = 7;
            int gy = X242Y(x, y + 4) - X242Y(x, y - 4), gx = X242Y(x + 4, y) - X242Y(x - 4, y);
            int g = ((gy < 0 ? -gy : gy) + (gx < 0 ? -gx : gx)) >> 8; if (g > 511) g = 511;
            if (!pass) { hg[b][g]++; continue; }
            if (g > med[b]) continue;
            int e = 4 * c - X242Y(x - 1, y) - X242Y(x + 1, y) - X242Y(x, y - 1) - X242Y(x, y + 1);   /* x1024 */
            e = (e < 0 ? -e : e) >> 7; if (e > 255) e = 255;                                       /* x8 levels */
            he[b][e]++;
        }
    }
#undef X242Y
    int have = 0;
    for (int b = 0; b < 8; b++) {
        unsigned t = 0, a = 0; for (int i = 0; i < 256; i++) t += he[b][i];
        sig[b] = 0;
        if (t < 200) continue;
        for (int i = 0; i < 256; i++) { a += he[b][i]; if (2 * a >= t) { sig[b] = ((float)i + 0.5f) / 8.0f * 1.4826f / 1.1180f; break; } }
        have = 1;
    }
    for (int b = 0; b < 8; b++) {
        if (sig[b] > 0) continue;
        float v = 1.0f; int bd = 99;
        if (have) for (int k = 0; k < 8; k++) { int d = k > b ? k - b : b - k; if (sig[k] > 0 && d < bd) { bd = d; v = sig[k]; } }
        sig[b] = v;
    }
    for (int b = 0; b < 8; b++) if (sig[b] < 0.3f) sig[b] = 0.3f;
}
/* X96_248: local white balance. The 247 global shift turned the dim areas lit by a second, cooler light and the near
 * black ones purple (owner 20:07-20:09: dark cabinet, ceiling, left marble). Now the cast is measured per tile: median
 * ln(B/G) and ln(R/G) over every 4th pixel with luma 6..200 (X96_249: was 12) and |ln| < 0.9, tiles of T px (512, larger
 * if the frame needs more than 32 x 32), a tile counts with >= 5 % of its samples; the grid is smoothed (normalised
 * Gaussian, sigma 1 tile; X96_249: was 1.5) with empty tiles filled from their neighbours and, failing that, from the weighted global mean.
 * Ratios against G (not against luma as in 247) also catch a magenta cast (R and B both above G).
 * Out: gu/gv grid values (ln B/G, ln R/G), *gw x *gh, *tile; global means x1000 in *cu *cv; returns share x1000
 * (0 = no measurement). X96_249: owner 20:42 (strong best, a little pink left on the dim left marble, luma ~10): those
 * pixels were below the old floor, so their tiles took the warm wall's correction from the neighbours. */
#define X248_G 32
static int x248_grid(const unsigned char *p, int w, int h, int xs, int ys, int cs, float *gu, float *gv, int *gw_, int *gh_, int *tile, int *cu, int *cv, int *used, int *bright) {
    static float lg[256]; static int lgi;
    if (!lgi) {                                                                         /* no libm here: ln by halving + atanh series */
        for (int i = 0; i < 256; i++) {
            double x = i < 1 ? 0.5 : (double)i, e = 0; while (x > 1.5) { x *= 0.5; e += 1; } while (x < 0.75) { x *= 2; e -= 1; }
            double z = (x - 1) / (x + 1), z2 = z * z, t = z, sm = 0; for (int k = 1; k < 30; k += 2) { sm += t / k; t *= z2; }
            lg[i] = (float)(100.0 * (2 * sm + e * 0.69314718055994531));
        }
        lgi = 1;
    }
    int T = 512; while ((w + T - 1) / T > X248_G || (h + T - 1) / T > X248_G) T += 128;
    int gw = (w + T - 1) / T, gh = (h + T - 1) / T, nt = gw * gh;
    u64x hb = (u64x)nt * 2 * 181 * sizeof(unsigned);
    unsigned *hist = (unsigned *)x217_alloc(hb), tot = 0, n = 0, nb = 0;
    *bright = 0;
    if (!hist) return 0;
    for (u64x i = 0; i < (u64x)nt * 2 * 181; i++) hist[i] = 0;
    static unsigned tn[X248_G * X248_G], ts[X248_G * X248_G];
    for (int i = 0; i < nt; i++) tn[i] = ts[i] = 0;
    for (int y = 2; y < h; y += 4) {
        const unsigned char *q = p + (u64x)y * ys + 2 * (u64x)xs; int ty = y / T;
        for (int x = 2; x < w; x += 4, q += 4 * (u64x)xs) {
            int R = q[0], G = q[cs], B = q[2 * cs], t = ty * gw + x / T; ts[t]++; tot++;
            int Y = (77 * R + 150 * G + 29 * B + 128) >> 8;
            if (Y >= 200) nb++;                                                            /* X96_250 light-source test */
            if (Y < 6 || Y > 200) continue;
            float u = lg[B] - lg[G], v = lg[R] - lg[G];
            if (u <= -90.0f || u >= 90.0f || v <= -90.0f || v >= 90.0f) continue;
            unsigned *hh = hist + (u64x)t * 362;
            hh[(int)(u + 90.5f)]++; hh[181 + (int)(v + 90.5f)]++; tn[t]++; n++;
        }
    }
    static float cu_[X248_G * X248_G], cv_[X248_G * X248_G], wt[X248_G * X248_G];
    double su = 0, sv = 0, sw = 0; int k = 0; float wmax = 0;
    for (int t = 0; t < nt; t++) {
        cu_[t] = cv_[t] = wt[t] = 0;
        if (!ts[t] || tn[t] * 20 < ts[t]) continue;
        unsigned *hh = hist + (u64x)t * 362, a = 0;
        for (int i = 0; i < 181; i++) { a += hh[i]; if (2 * a >= tn[t]) { cu_[t] = (i - 90) / 100.0f; break; } }
        a = 0; for (int i = 0; i < 181; i++) { a += hh[181 + i]; if (2 * a >= tn[t]) { cv_[t] = (i - 90) / 100.0f; break; } }
        wt[t] = (float)tn[t]; su += cu_[t] * wt[t]; sv += cv_[t] * wt[t]; sw += wt[t]; k++;
        if (wt[t] > wmax) wmax = wt[t];
    }
    x217_free(hist, hb);
    *bright = tot ? (int)((u64x)nb * 10000 / tot) : 0;
    *gw_ = gw; *gh_ = gh; *tile = T; *used = k; *cu = *cv = 0;
    int share = tot ? (int)((u64x)n * 1000 / tot) : 0;
    if (!k || n * 20 < tot) return 0;                                                  /* < 5 % of the frame: off */
    float mu = (float)(su / sw), mv = (float)(sv / sw), pr = 1e-6f * wmax;
    *cu = (int)(mu * 1000.0f + (mu < 0 ? -0.5f : 0.5f)); *cv = (int)(mv * 1000.0f + (mv < 0 ? -0.5f : 0.5f));
    static const float kw[9] = { 0.0003355f, 0.0111090f, 0.1353353f, 0.6065307f, 1.0f, 0.6065307f, 0.1353353f, 0.0111090f, 0.0003355f };   /* exp(-i^2 / 2) */
    static float t1[3][X248_G * X248_G];                                             /* separable, clamp at the edges */
    for (int y = 0; y < gh; y++) for (int x = 0; x < gw; x++) {
        float a = 0, b = 0, c = 0;
        for (int i = -4; i <= 4; i++) { int xx = x + i < 0 ? 0 : x + i >= gw ? gw - 1 : x + i, t = y * gw + xx; a += kw[i + 4] * cu_[t] * wt[t]; b += kw[i + 4] * cv_[t] * wt[t]; c += kw[i + 4] * wt[t]; }
        t1[0][y * gw + x] = a; t1[1][y * gw + x] = b; t1[2][y * gw + x] = c;
    }
    for (int y = 0; y < gh; y++) for (int x = 0; x < gw; x++) {
        float a = 0, b = 0, c = 0;
        for (int i = -4; i <= 4; i++) { int yy = y + i < 0 ? 0 : y + i >= gh ? gh - 1 : y + i, t = yy * gw + x; a += kw[i + 4] * t1[0][t]; b += kw[i + 4] * t1[1][t]; c += kw[i + 4] * t1[2][t]; }
        gu[y * gw + x] = (a + pr * mu) / (c + pr); gv[y * gw + x] = (b + pr * mv) / (c + pr);
    }
    return share > 0 ? share : 1;
}
/* X96_212 noise floors of the low-res planes on the CPU: median |difference| of horizontal neighbour 4x4 cells (every
 * 2nd cell, every 2nd row), Y and |U| + |V|, in 8-bit units (the CPU path's x4 values / 4). */
static void x242_floors(const unsigned char *p, int w, int h, int xs, int ys, int cs, float *ny, float *nc) {
    static unsigned hy[1024], hc[1024]; for (int i = 0; i < 1024; i++) hy[i] = hc[i] = 0;
    int lw = w / 4, lh = h / 4; unsigned cnt = 0;
    for (int ly = 0; ly < lh; ly += 2) for (int lx = 0; lx + 1 < lw; lx += 2) {
        int v[2][3];
        for (int k = 0; k < 2; k++) {
            int sy = 0, su = 0, sv = 0;
            for (int j = 0; j < 4; j++) {
                const unsigned char *r = p + (u64x)(4 * ly + j) * ys + (u64x)(4 * (lx + k)) * xs;
                for (int i = 0; i < 4; i++, r += xs) { int R = r[0], G = r[cs], B = r[2 * cs], y = (77 * R + 150 * G + 29 * B + 128) >> 8; sy += y; su += B - y; sv += R - y; }
            }
            v[k][0] = sy >> 2; v[k][1] = su >> 2; v[k][2] = sv >> 2;                            /* x4 */
        }
        int d = v[1][0] - v[0][0], e = (v[1][1] - v[0][1] < 0 ? v[0][1] - v[1][1] : v[1][1] - v[0][1]) + (v[1][2] - v[0][2] < 0 ? v[0][2] - v[1][2] : v[1][2] - v[0][2]);
        if (d < 0) d = -d;
        hy[d > 1023 ? 1023 : d]++; hc[e > 1023 ? 1023 : e]++; cnt++;
    }
    unsigned a = 0; *ny = 0; for (int i = 0; i < 1024; i++) { a += hy[i]; if (2 * a >= cnt) { *ny = i / 4.0f; break; } }
    a = 0; *nc = 0; for (int i = 0; i < 1024; i++) { a += hc[i]; if (2 * a >= cnt) { *nc = i / 4.0f; break; } }
}
static GLuint x242_tex(int w, int h, GLenum ifmt, int lin) {
    GLuint t = 0; X.gtx(1, &t); X.btx(0x0DE1, t); X.tst(0x0DE1, 1, ifmt, w, h);
    GLint f = lin ? 0x2601 : 0x2600;
    X.tpi(0x0DE1, 0x2801, f); X.tpi(0x0DE1, 0x2800, f); X.tpi(0x0DE1, 0x2802, 0x812F); X.tpi(0x0DE1, 0x2803, 0x812F);
    return t;
}
static void x242_bind(GLuint pr, int unit, const char *nm, GLuint t) { X.atx(0x84C0 + unit); X.btx(0x0DE1, t); X.u1i(X.gul(pr, nm), unit); }
#define X242_STRIP 512
/* upload rows [y0, y0 + n) as RGB8 into texture t at row ty (repacked through tmp unless the buffer is plain RGB) */
static void x242_up(GLuint t, const unsigned char *p, int w, int y0, int n, int ty, int xs, int ys, int cs, unsigned char *tmp) {
    if (n <= 0) return;
    X.btx(0x0DE1, t); X.psi(0x0CF5, 1);
    if (xs == 3 && cs == 1 && ys % 3 == 0) { X.psi(0x0CF2, ys / 3); X.tsi(0x0DE1, 0, 0, ty, w, n, 0x1907, 0x1401, p + (u64x)y0 * ys); X.psi(0x0CF2, 0); return; }
    for (int y = 0; y < n; y++) {
        const unsigned char *r = p + (u64x)(y0 + y) * ys; unsigned char *o = tmp + (u64x)y * w * 3;
        for (int x = 0; x < w; x++, r += xs, o += 3) { o[0] = r[0]; o[1] = r[cs]; o[2] = r[2 * cs]; }
    }
    X.tsi(0x0DE1, 0, 0, ty, w, n, 0x1907, 0x1401, tmp);
}
/* X96_255: write a read-back strip (RGBA8, w * 4 per row) into rows [y0, y0 + n) of the image; returns pixels changed */
static int x242_wb(unsigned char *p, int w, int y0, int n, int xs, int ys, int cs, const unsigned char *src) {
    int changed = 0;
    for (int y = 0; y < n; y++) {
        unsigned char *r = p + (u64x)(y0 + y) * ys; const unsigned char *o = src + (u64x)y * w * 4;
        for (int x = 0; x < w; x++, r += xs, o += 4)
            if (r[0] != o[0] || r[cs] != o[1] || r[2 * cs] != o[2]) { r[0] = o[0]; r[cs] = o[1]; r[2 * cs] = o[2]; changed++; }
    }
    return changed;
}
/* returns pixels changed (>= 0); < 0 = nothing written (caller runs the CPU path); -1000 - stage after a partial write */
int x242_run(unsigned char *p, int w, int h, int xs, int ys, int cs, int strength, int luma, int flags, int wpu, int wpv) {
    for (int i = 0; i < 33; i++) x242_st[i] = 0;
    long long t0 = x242_now(), u = x242_us(), tup = 0, twait = 0, twb = 0;
    if ((w & 3) || (h & 3) || w < 64 || h < 64) return x242_st[0] = -1;
    int lw = w / 4, lh = h / 4, wrote = 0, changed = 0, stage = 0;
    float sig[8], ny, nc;
    x242_floors(p, w, h, xs, ys, cs, &ny, &nc);
    x242_st[24] = (int)((x242_us() - u) / 1000); u = x242_us();
    float wck = ((flags >> 16) & 255) / 100.0f;                                          /* X96_247 / 248 */
    static float wgu[X248_G * X248_G], wgv[X248_G * X248_G], wgp[X248_G * X248_G * 2];
    int wgw = 1, wgh = 1, wT = 512;
    u64x tb = (u64x)w * (X242_STRIP + 8) * 4;
    unsigned char *tmp = (unsigned char *)x217_alloc(tb);
    if (!tmp) return x242_st[0] = -9;
    int rc = x242_enter();
    if (rc < 0) { x217_free(tmp, tb); x242_st[15] = rc; return x242_st[0] = rc; }
    x242_st[25] = (int)((x242_us() - u) / 1000); u = x242_us();
    while (X.ge()) { }
    GLuint P1 = (GLuint)(u64x)X.prog[0], P2 = (GLuint)(u64x)X.prog[1], P3 = (GLuint)(u64x)X.prog[2], P4 = (GLuint)(u64x)X.prog[3];
    GLuint lo = x242_tex(lw, lh, 0x881A, 1), a1 = x242_tex(lw, lh, 0x881A, 1), a2 = x242_tex(lw, lh, 0x881A, 1), fb = 0, wg = 0, pb[2] = {0, 0};
    X.gfb(1, &fb); X.bfb(0x8D40, fb);
    if (!(wpu || wpv)) flags &= ~(32 | 64);                                              /* X96_244: no white point -> no pull */
    int do_c = (flags & 1) != 0, fl = flags & (2 | 8);
    if (!do_c) fl &= ~8;
#ifndef X96_HOSTTEST
    /* X96_256: gentler luma NR on bright areas unless Download/x96_nrbright256_off.txt exists */
    if (x217_sc(48, -100, (long)"/storage/emulated/0/Download/x96_nrbright256_off.txt", 0, 0, 0, 0) != 0) fl |= 16;
#else
    if (!x242_test_brightoff) fl |= 16;
#endif
    x242_st[32] = (fl & 16) ? 1 : 0;
    float cs_ = do_c ? strength / 256.0f : 0.0f, T = (flags & 8) ? 8.0f : 8.0f * strength / 256.0f, ls = luma / 256.0f;
    /* 1: low-res means */
    stage = 1;
    for (int y0 = 0; y0 < h; y0 += X242_STRIP) {
        int sh = h - y0 < X242_STRIP ? h - y0 : X242_STRIP;
        GLuint st = x242_tex(w, sh, 0x8051, 0);                                               /* RGB8 */
        x242_up(st, p, w, y0, sh, 0, xs, ys, cs, tmp);
        X.use(P1); x242_bind(P1, 0, "src", st); X.bit(0, lo, 0, 0, 0, 0x88B9, 0x881A);
        X.u2i(X.gul(P1, "lo_off"), 0, y0 / 4); X.u2i(X.gul(P1, "lo_size"), lw, lh);
        X.dc((GLuint)(lw + 15) / 16, (GLuint)(sh / 4 + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        X.dtx(1, &st);
        if ((x242_st[16] = (int)X.ge())) goto fail;
    }
    x242_st[26] = (int)((x242_us() - u) / 1000); u = x242_us();
    /* 2: five a-trous passes lo -> a1 -> a2 -> a1 -> a2 -> a1; the CPU measures luma sigma and the WB grid meanwhile */
    stage = 2;
    X.use(P2); X.u2f(X.gul(P2, "noise_yc"), ny, nc);
    for (int k = 0; k < 5; k++) {
        GLuint s = k == 0 ? lo : (k & 1) ? a1 : a2, d = (k & 1) ? a2 : a1;
        x242_bind(P2, 0, "lsrc", s); X.bit(0, d, 0, 0, 0, 0x88B9, 0x881A); X.u1i(X.gul(P2, "step_px"), 1 << k);
        X.dc((GLuint)(lw + 15) / 16, (GLuint)(lh + 15) / 16, 1); X.mb(0xFFFFFFFFu);
    }
    x242_sig(p, w, h, xs, ys, cs, sig);
    if (wck > 0) {
        int cu, cv, used = 0, bright = 0;
        x242_st[21] = x248_grid(p, w, h, xs, ys, cs, wgu, wgv, &wgw, &wgh, &wT, &cu, &cv, &used, &bright);
        if (!x242_st[21]) wck = 0;
        /* X96_250: the automatic (no-marker) shift only for really dark frames without a light source: off when more than
         * 0.05 % of the samples reach luma 200 (owner 21:02; dark tile shots 0.000 %, lamp / lit-wall shots 1.8-3.9 %) */
        if ((flags & 128) && bright > 5) wck = 0;
        x242_st[23] = bright;
        x242_st[19] = cu; x242_st[20] = cv; x242_st[22] = used;
        for (int i = 0; i < wgw * wgh; i++) { wgp[2 * i] = wgu[i]; wgp[2 * i + 1] = wgv[i]; }
    }
    X.atx(0x84C0); wg = x242_tex(wgw, wgh, 0x822F, 1);                                    /* X96_248: RG16F cast grid */
    if (wck > 0) { X.psi(0x0CF5, 4); X.tsi(0x0DE1, 0, 0, 0, wgw, wgh, 0x8227, 0x1406, wgp); }
    X.fin();
    if ((x242_st[16] = (int)X.ge())) goto fail;
    x242_st[27] = (int)((x242_us() - u) / 1000); u = x242_us();
    /* 3 + 4 per strip, pipelined through two pixel-pack buffers */
    stage = 3;
    X.gbf(2, pb);
    for (int i = 0; i < 2; i++) { X.bbf(0x88EB, pb[i]); X.bfd(0x88EB, (long)w * X242_STRIP * 4, 0, 0x88E1); }
    X.bbf(0x88EB, 0);
    if ((x242_st[16] = (int)X.ge())) goto fail;
    int pk = -1, py0 = 0, psh = 0;                                                         /* strip whose read-back is pending */
    for (int y0 = 0, k = 0; y0 < h; y0 += X242_STRIP, k++) {
        int sh = h - y0 < X242_STRIP ? h - y0 : X242_STRIP, top = y0 < 4 ? y0 : 4, bot = h - y0 - sh < 4 ? h - y0 - sh : 4, rows = top + sh + bot;
        GLuint st = x242_tex(w, rows, 0x8051, 0), yl = x242_tex(w, rows, 0x822E, 0), ds = x242_tex(w, sh, 0x8058, 0);
        long long a = x242_us();
        x242_up(st, p, w, y0, sh + bot, top, xs, ys, cs, tmp);                              /* own rows + bottom halo: not written yet */
        tup += x242_us() - a;
        if (pk >= 0) {                                                                       /* previous strip into the image first: */
            a = x242_us(); X.bbf(0x88EB, pb[pk & 1]);                                        /* its last rows are this strip's top halo */
            const unsigned char *m = (const unsigned char *)X.mbr(0x88EB, 0, (long)w * psh * 4, 1);
            long long b = x242_us(); twait += b - a;
            if (!m) { X.bbf(0x88EB, 0); X.dtx(1, &st); X.dtx(1, &yl); X.dtx(1, &ds); x242_st[16] = (int)X.ge(); if (!x242_st[16]) x242_st[16] = -1; goto fail; }
            changed += x242_wb(p, w, py0, psh, xs, ys, cs, m);
            X.ubf(0x88EB); X.bbf(0x88EB, 0); wrote = 1; x242_st[2]++; pk = -1;
            twb += x242_us() - b;
        }
        a = x242_us(); x242_up(st, p, w, y0 - top, top, 0, xs, ys, cs, tmp); tup += x242_us() - a;
        X.use(P3); x242_bind(P3, 0, "src", st); X.bit(0, yl, 0, 0, 0, 0x88B9, 0x822E);
        X.dc((GLuint)(w + 15) / 16, (GLuint)(rows + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        X.use(P4); x242_bind(P4, 0, "src", st); x242_bind(P4, 1, "ylum", yl); x242_bind(P4, 2, "lden", a1); x242_bind(P4, 3, "lorg", lo); x242_bind(P4, 4, "wbg", wg);
        X.bit(0, ds, 0, 0, 0, 0x88B9, 0x8058);
        X.u4i(X.gul(P4, "geo"), top, sh, y0, fl); X.u4f(X.gul(P4, "str"), ls, cs_, T, 1.0f); X.u1fv(X.gul(P4, "sig"), 8, sig);
        X.u3f(X.gul(P4, "neut"), wpu / 1000.0f, wpv / 1000.0f, (flags & 64) ? 0.75f : (flags & 32) ? 0.5f : 0.0f);   /* X96_244 */
        X.u3f(X.gul(P4, "wbc"), (float)wT, 0.0f, wck);   /* X96_248: tile px, -, shift */
        X.dc((GLuint)(w + 15) / 16, (GLuint)(sh + 15) / 16, 1); X.mb(0xFFFFFFFFu);
        X.ftx(0x8D40, 0x8CE0, 0x0DE1, ds, 0); X.psi(0x0D05, 4);
        X.bbf(0x88EB, pb[k & 1]); X.rp(0, 0, w, sh, 0x1908, 0x1401, (void *)0); X.bbf(0x88EB, 0);
        X.dtx(1, &st); X.dtx(1, &yl); X.dtx(1, &ds);
        if ((x242_st[16] = (int)X.ge())) goto fail;
        pk = k; py0 = y0; psh = sh;
    }
    if (pk >= 0) {
        long long a = x242_us(); X.bbf(0x88EB, pb[pk & 1]);
        const unsigned char *m = (const unsigned char *)X.mbr(0x88EB, 0, (long)w * psh * 4, 1);
        long long b = x242_us(); twait += b - a;
        if (!m) { X.bbf(0x88EB, 0); x242_st[16] = (int)X.ge(); if (!x242_st[16]) x242_st[16] = -1; goto fail; }
        changed += x242_wb(p, w, py0, psh, xs, ys, cs, m);
        X.ubf(0x88EB); X.bbf(0x88EB, 0); wrote = 1; x242_st[2]++;
        twb += x242_us() - b;
    }
    x242_st[28] = (int)((x242_us() - u) / 1000); x242_st[29] = (int)(tup / 1000); x242_st[30] = (int)(twait / 1000); x242_st[31] = (int)(twb / 1000);
    X.bfb(0x8D40, 0); X.dfb(1, &fb); X.dtx(1, &lo); X.dtx(1, &a1); X.dtx(1, &a2); X.dtx(1, &wg); X.dbf(2, pb);
    x242_leave(); x217_free(tmp, tb);
    x242_st[17] = (flags & 64) ? 75 : (flags & 32) ? 50 : 0; x242_st[18] = (int)(wck * 100.0f + 0.5f);
    x242_st[1] = (int)(x242_now() - t0); x242_st[3] = luma; x242_st[4] = do_c ? strength : 0;
    for (int b = 0; b < 8; b++) x242_st[5 + b] = (int)(sig[b] * 100.0f + 0.5f);
    return x242_st[0] = changed;
fail:
    X.bbf(0x88EB, 0); X.bfb(0x8D40, 0); X.dfb(1, &fb); X.dtx(1, &lo); X.dtx(1, &a1); X.dtx(1, &a2); if (wg) X.dtx(1, &wg); if (pb[0]) X.dbf(2, pb);
    x242_leave(); x217_free(tmp, tb);
    x242_st[15] = stage;
    return x242_st[0] = wrote ? -1000 - stage : -20 - stage;
}
