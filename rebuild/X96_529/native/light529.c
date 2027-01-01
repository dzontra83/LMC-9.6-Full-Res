/* X96_529: light523.c, and bit 8 of on(): a softer end for things only a little over white (light529.h). */
/* X96_523, after 521 and 522 (own code): lamps, the sun and bright windows without burnt patches, in GR3 too, the sun as Ray and RawR draw it; what is done and why: light523.h. Class X96Light521 (as in 521).
 * GCam's library (libgcastartup.so, 9.6) gets six calls in its finish led through here, in memory; the file stays as it is. Its finish exists twice, for pictures of 16 bit integers (GR1, SR) and of half floats (GR3, HDR+ Enhanced):
 *   colour step of the small picture   0x4bb6fd8 at 0x4696184, 0x4bbb0d4 at 0x469d0f0    before it: its input (small RAW picture), lens shading, colour matrix and gains are kept
 *   haze step after the tone mapping   0x46a3bd4 at 0x46981fc, at 0x469f054              before it: the picture is kept; after it: what the step did, as a table
 *   shadow levels, the last tone step  0x46caa8c at 0x46aa5d8, 0x46e745c at 0x46ac8b8    after it: soften()
 * All of them run one after the other in one thread per photo; several photos at once have a place of their own (by thread). Every call goes on to GCam's function with the same registers and the same stack.
 * No libc, no imports: memory straight from the kernel. BL for BL may be exchanged while another core runs it. */
#include "light529.h"
typedef unsigned long u64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Light521_##n
#define OWN __attribute__((visibility("hidden"), used))
#define BL(from, to) (0x94000000 | (((to) - (from)) >> 2 & 0x3ffffff))
enum { FREE = 0x5a88190,                                                               /* words 23 to 26 of the block that never runs ("Overriding final short TET", a developer switch; 484 and 490 use words 0 to 20 and look at 21) */
    CCM = 0x4bb6fd8, CCMF = 0x4bbb0d4, HAZE = 0x46a3bd4, LEVEL = 0x46caa8c, LEVELF = 0x46e745c };
static const u32 SITE[6][2] = {{0x4696184, CCM}, {0x469d0f0, CCMF}, {0x46981fc, HAZE}, {0x469f054, HAZE}, {0x46aa5d8, LEVEL}, {0x46ac8b8, LEVELF}};
/* what must stand there: the way in of the five functions, what is around the six calls, the free words and the branch over them */
static const u32 IS[][2] = {{CCM, 0x6db63bef}, {CCM + 4, 0x6d0133ed}, {CCMF, 0x6db63bef}, {CCMF + 4, 0x6d0133ed}, {HAZE, 0x6db923e9}, {HAZE + 4, 0xa9017bfd}, {LEVEL, 0x6db63bef}, {LEVEL + 4, 0x6d0133ed},
    {LEVELF, 0x6db63bef}, {LEVELF + 4, 0x6d0133ed}, {0x4696170, 0x910e4263}, {0x469d0dc, 0x910e4263}, {0x4696178, 0x910ac0e7}, {0x469617c, 0x2a1a03e4}, {0x4696180, 0xa90027e8}, {0x4696188, 0xaa0003f8}, {0x469d0e4, 0x910a40e7}, {0x469d0e8, 0x2a1a03e4},
    {0x469d0ec, 0xa90023e9}, {0x469d0f4, 0xaa0003f8}, {0x46981f0, 0x911703e2}, {0x46981f4, 0x913f43e3}, {0x46981f8, 0x913243e5}, {0x4698200, 0xf907a3e0}, {0x469f048, 0x9116c3e2}, {0x469f04c, 0x913f03e3},
    {0x469f050, 0x913203e5}, {0x469f058, 0xf9079be0}, {0x46aa5cc, 0xf90237ea}, {0x46aa5d0, 0xf9024bff}, {0x46aa5d4, 0xf9023be8}, {0x46aa5dc, 0x945c10a8}, {0x46ac8ac, 0xf90237ea}, {0x46ac8b0, 0xf9024bff},
    {0x46ac8b4, 0xf9023be8}, {0x46ac8bc, 0x945c07f0}, {FREE, 0x9a890182}, {FREE + 4, 0x9a8a0163}, {FREE + 8, 0x9411c5eb}, {FREE + 12, 0x3941e3e8}, {0x5a88130, 0x5400040d}, {0, 0}};

struct dim { int min, extent, stride; u32 flags; };
struct buf { u64 dev, iface; void *host; u64 flags; unsigned char code, bits; u16 lanes; int dims; struct dim *d; };      /* Halide's picture */
struct regs { u64 x[9], lr; float q[8][4]; };                                          /* as the gate stores them */
struct place { u64 who, lr, since; int kind, have; struct buf *v, *lin; float gain, share; struct tone *t; u64 size; };
enum { SETS = 566, WAYS = 4, STEPS = 18, POINT = 8 };
static u32 sets[SETS];                                                                 /* GCam's settings of the finish as they were for the last photo (0x8d8 bytes): with them the same finish can be run on a desk */
static int seen[WAYS * STEPS * POINT];                                                 /* the light of the last photo from its brightest place outwards, right, down, left, up, 18 places each: two values of 16 bits in each int: RAW (3), GCam's linear picture (3), before the haze step (3), finished by GCam (3), by us (3), distance */
static struct place P[4]; static u64 lib; static volatile int on;
static volatile int said[32];                                                          /* the last photo, for the log: number of photos, width, height, values cut, cells, places at the RAW limit, peak x 1000, gain x 1000, microseconds, RAW picture used: how far it goes x 1000 (GR3 over 1000) or 0, changed, places over white in millionths;
                                                                                          since the last press: 12 the calls that came here (a bit each), 13 why a photo was left out (NO, STRANGE, ..); 14: places spread again (GR3), 15: dark places whose colour faded, in millionths;
                                                                                          16: how much of a sun was in the photo x 1000 (by day), 17: how far its surroundings were calmed x 1000, 18, 19: where it is, thousandths of width and height */
enum { NO = 1, STRANGE, ALONE, EMPTY, TWICE, OTHER, ORDER, HAZEBAD, ENDBAD };           /* no place free; RAW picture of another kind; no colour step in this thread before; nothing kept; a call under way; size or kind differs; no haze step before; haze step, shadow step failed */

static inline u64 me(void) { u64 v; __asm__("mrs %0, tpidr_el0" : "=r"(v)); return v; }
static inline u64 clock_(void) { u64 v; __asm__ volatile("mrs %0, cntvct_el0" : "=r"(v)); return v; }
static inline u64 rate(void) { u64 v; __asm__("mrs %0, cntfrq_el0" : "=r"(v)); return v ? v : 1; }
static __attribute__((noinline)) long sys(long n, long a, long b, long c, long d, long e, long f) {
    register long x8 __asm__("x8") = n, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c, x3 __asm__("x3") = d, x4 __asm__("x4") = e, x5 __asm__("x5") = f;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc"); return x0;
}
static void drop(struct place *p) { if (p->t) sys(215, (long)p->t, (long)p->size, 0, 0, 0, 0); p->t = 0; p->size = 0; p->have = 0; }
static struct place *mine(void) { u64 m = me(); for (int i = 0; i < 4; i++) if (__atomic_load_n(&P[i].who, __ATOMIC_ACQUIRE) == m) return P + i; return 0; }
/** a place for this thread; one that a thread left behind (a photo given up) is taken over after 30 seconds, never one with a call under way */
static struct place *claim(void) {
    u64 m = me(), now = clock_(); struct place *p = mine();
    for (int k = 0; !p && k < 2; k++) for (int i = 0; i < 4 && !p; i++) { u64 w = __atomic_load_n(&P[i].who, __ATOMIC_ACQUIRE); if (k == 0 ? w == 0 : w != 0 && !P[i].kind && now - P[i].since > 30 * rate()) if (__atomic_compare_exchange_n(&P[i].who, &w, m, 0, __ATOMIC_ACQ_REL, __ATOMIC_RELAXED)) p = P + i; }
    if (p) p->since = now; return p;
}
static void leave(struct place *p) { drop(p); p->kind = 0; __atomic_store_n(&p->who, 0, __ATOMIC_RELEASE); }
/** Halide's picture as three planes: 16 bits, width x height x 3 */
static int planes(const struct buf *b, int code, pic *q) {
    if (!b || !b->host || b->code != code || b->bits != 16 || b->lanes != 1 || b->dims != 3 || !b->d || b->d[2].extent != 3) return 0; int w = b->d[0].extent, h = b->d[1].extent; if (w < 64 || h < 48 || w > WIDE || h > WIDE) return 0;
    *q = (pic){w, h, b->d[0].stride, b->d[1].stride, b->d[2].stride, (i16 *)b->host}; return 1;
}
static int room(struct place *p, int w, int h) {
    u64 one = ((u64)w * h * 6 + 63) & ~63UL, head = (sizeof(struct tone) + 63) & ~63UL, all = (head + 2 * one + 0x3fff) & ~0x3fffUL; if (p->t && p->size == all) return 1; drop(p);
    long a = sys(222, 0, (long)all, 3, 0x22, -1, 0); if (a < 0 && a > -4096) return 0; p->t = (struct tone *)a; p->size = all; p->t->u = (i16 *)(a + head); p->t->r = (i16 *)(a + head + one); return 1;
}
static void keep(i16 *o, const pic *q) { for (int c = 0; c < 3; c++) for (int y = 0; y < q->h; y++) { const i16 *a = q->p + (long)y * q->sy + (long)c * q->sc; int s = q->sx, w = q->w; if (s == 1) for (int x = 0; x < w; x++) o[x] = a[x]; else for (int x = 0; x < w; x++) o[x] = a[(long)x * s]; o += w; } }
static void keephalf(i16 *o, const pic *q) { for (int c = 0; c < 3; c++) for (int y = 0; y < q->h; y++) { const __fp16 *a = (const __fp16 *)q->p + (long)y * q->sy + (long)c * q->sc; int s = q->sx, w = q->w; for (int x = 0; x < w; x++) { float v = a[(long)x * s] * 16383.f; o[x] = v > 32767 ? 32767 : v > 0 ? (i16)v : 0; } o += w; } }

/** the middle of the largest bright place of the RAW picture */
static void bright(struct tone *t, int *X, int *Y) {
    int w = t->w, h = t->h, W = w / 16, H = h / 16; long n = (long)w * h; if (W > GW) W = GW; if (H > GH) H = GH; float *g = t->g; for (int j = 0; j < H; j++) for (int i = 0; i < W; i++) { int q = 0; for (int b = 2; b < 16; b += 4) for (int a = 2; a < 16; a += 4) { long z = (long)(j * 16 + b) * w + i * 16 + a; q += t->r[z] + 2 * t->r[n + z] + t->r[2 * n + z]; } g[(long)j * W + i] = q; }
    for (int s = 0; s < 2; s++) { smooth(g, W, H, 2, 0); smooth(g, W, H, 2, 1); } float x, y; middle(g, W, H, .97f, &x, &y); *X = (int)((x + .5f) * 16); *Y = (int)((y + .5f) * 16); if (*X > w - 1) *X = w - 1; if (*Y > h - 1) *Y = h - 1;
}
/** the values there and around it for the log. what: 0 before our step, 1 after it */
static void look(struct tone *t, const pic *v, const pic *l, int X, int Y, int what) {
    static const short D[STEPS] = {0, 3, 6, 10, 15, 20, 26, 33, 41, 50, 62, 76, 95, 120, 160, 220, 320, 500}; static const signed char WAY[WAYS][2] = {{1, 0}, {0, 1}, {-1, 0}, {0, -1}}; long n = (long)t->w * t->h;
    for (int k = 0; k < WAYS; k++) for (int s = 0; s < STEPS; s++) {
        int x = X + WAY[k][0] * D[s], y = Y + WAY[k][1] * D[s], *o = seen + (k * STEPS + s) * POINT; unsigned short a[16]; if (x < 0 || y < 0 || x >= t->w || y >= t->h) { for (int i = 0; i < POINT; i++) o[i] = 0; continue; } long z = (long)y * t->w + x;
        for (int c = 0; c < 3; c++) { long i = (long)x * v->sx + (long)y * v->sy + (long)c * v->sc; if (what) a[12 + c] = (unsigned short)v->p[i]; else { a[c] = (unsigned short)t->r[c * n + z]; a[3 + c] = (unsigned short)l->p[(long)x * l->sx + (long)y * l->sy + (long)c * l->sc]; a[6 + c] = (unsigned short)t->u[c * n + z]; a[9 + c] = (unsigned short)v->p[i]; } } a[15] = (unsigned short)(D[s] + 1);
        for (int i = what ? 6 : 0; i < (what ? POINT : 6); i++) o[i] = a[2 * i] | a[2 * i + 1] << 16;
    }
}
/** before the colour step: x1 small RAW picture, x2 lens shading {place, .., +16 width, +24 step, +40 height, +48 step, +64 colours, +72 step}, x3 colour matrix (row by row), x5 gains */
static void rawpicture(const struct regs *r, int half) {
    pic q; struct buf *g = (struct buf *)r->x[5]; const long *m = (const long *)r->x[2]; const float *k = (const float *)r->x[3]; struct place *p = claim(); if (!p) { said[13] = NO; return; } p->have = 0;
    if (!planes((struct buf *)r->x[1], half ? 2 : 0, &q) || !room(p, q.w, q.h)) { said[13] = STRANGE; return; } struct tone *t = p->t; t->w = q.w; t->h = q.h; t->raw = 0; p->have = 1; p->share = 0;
    t->bento = 1; if (half) { float B = r->q[0][0], z = B * r->q[1][0]; if (B > 1 && B <= 64 && z > .99f && z < 1.01f) t->bento = B; }      /* s0: how far the RAW goes over the white of the main frame (GR3), s1: 1 / s0 */
    if (!m || !m[0] || !k || !g || !g->host || g->code != 2 || g->bits != (half ? 16 : 32) || g->dims != 1 || g->d[0].extent != 3) return; long sw = m[2], sh = m[5]; if (sw < 2 || sh < 2 || sw > 64 || sh > 64 || m[8] < 3) return;
    for (int c = 0; c < 3; c++) { t->gain[c] = half ? ((const __fp16 *)g->host)[(long)c * g->d[0].stride] : ((const float *)g->host)[(long)c * g->d[0].stride]; if (!(t->gain[c] > .2f && t->gain[c] < 20)) return; }
    t->grain = 6.5f; { u64 a = r->x[3] - 0x390; const float *const *z = (const float *const *)(a + 0x20), *e = z[0]; long i = (long)z[1] - (long)e; float white = (float)*(const int *)(a + 0x270) - *(const float *)a, q; if (!(a & 7)) for (int j = 0; j < SETS; j++) sets[j] = ((const u32 *)a)[j];      /* GCam's settings: black at 0, noise model (read) at 0x20, white at 0x270 */
        if (e && !((u64)e & 3) && i >= 12 && i <= 64 && !(i & 3) && white > 1000 && white < 70000) { q = e[1]; if (q > 0 && q < 1e6f) t->grain = root(q) / white * t->gain[1] * 32766; } }
    for (int i = 0; i < 9; i++) t->ccm[i] = k[i]; t->sw = (int)sw; t->sh = (int)sh; for (long y = 0; y < sh; y++) for (long x = 0; x < sw; x++) for (long c = 0; c < 3; c++) { float v = ((const float *)m[0])[y * m[6] + x * m[3] + c * m[9]]; if (!(v > 0 && v < 100)) return; t->shade[(y * sw + x) * 3 + c] = v; }
    if (half) keephalf(t->r, &q); else keep(t->r, &q); t->raw = 1; p->share = 1;
}
/** before a function of GCam: r = its registers, may be changed. -> where it is */
OWN u64 before521(struct regs *r) {
    extern OWN void after521(void); u64 at = r->lr - 4 - lib, to = 0; int k = -1; for (int i = 0; i < 6; i++) if (SITE[i][0] == at) { k = i; to = lib + SITE[i][1]; } if (!on || k < 0) return to; u64 t0 = clock_(); __atomic_fetch_or(&said[12], 1 << k, __ATOMIC_RELAXED);
    if (k < 2) { rawpicture(r, k); struct place *p = mine(); if (p) p->lr = clock_() - t0; return to; }                       /* lr: the time taken so far, until a call is under way */
    struct place *p = mine(); if (!p || !p->have || !p->t || p->kind) { said[13] = !p ? ALONE : p->kind ? TWICE : EMPTY; return to; } pic q; struct buf *v = (struct buf *)r->x[k < 4 ? 3 : 4]; if (!planes(v, 0, &q) || q.w != p->t->w || q.h != p->t->h) { said[13] = OTHER; leave(p); return to; }
    if (k < 4) { keep(p->t->u, &q); p->have = 2; p->kind = 1; } else { if (p->have != 3) { said[13] = ORDER; leave(p); return to; } p->lin = (struct buf *)r->x[1]; p->gain = r->q[5][0]; p->kind = 2; }
    p->v = v; p->since = clock_() - t0 + p->lr; p->lr = r->lr; r->lr = (u64)after521; return to;                             /* since: the time taken so far */
}
/** after it: result = what it gave. -> where the call came from */
OWN u64 done521(u64 result) {
    struct place *p = mine(); u64 back = p->lr, t0 = clock_(), took = p->since; struct tone *t = p->t; pic v, l; int was = p->kind; p->kind = 0; p->since = t0;
    if (was == 1) { if (result != 1 || !planes(p->v, 0, &v)) { said[13] = HAZEBAD; leave(p); return back; } curve(t, &v); p->have = 3; p->lr = took + clock_() - t0; return back; }
    if ((int)result == 0 && planes(p->v, 0, &v) && planes(p->lin, 1, &l)) {
        t->knee = .3f; t->bend = .8f; t->pale = 1; t->air = on & 4 ? .25f : 0; t->day = !(on & 4); t->soft = (on & 12) == 12 ? .4f : 0; int X, Y; bright(t, &X, &Y); look(t, &v, &l, X, Y, 0); int ch = soften(t, &v, &l, p->gain), dark = on & 2 && t->raw && t->fits ? quiet(t, &v) : 0; look(t, &v, &l, X, Y, 1); took += clock_() - t0;
        said[1] = t->w; said[2] = t->h; said[3] = t->cut; said[4] = t->cells; said[5] = t->burnt; said[6] = (int)(t->peak * 1000); said[7] = (int)(p->gain * 1000); said[8] = (int)(took * 1000 / (rate() / 1000)); said[9] = t->raw && t->fits ? (int)(t->bento * 1000 + .5f) : 0; said[10] = ch; said[11] = (int)((long)t->places * 1000000 / ((long)t->w * t->h)); said[14] = (int)((long)t->spread * 1000000 / ((long)t->w * t->h)); said[15] = (int)((long)dark * 1000000 / ((long)t->w * t->h)); said[16] = (int)(t->sun * 1000); said[17] = (int)(t->calm * 1000); said[18] = t->sunx * 1000 / t->w; said[19] = t->suny * 1000 / t->h; said[20] = X; said[21] = Y; __atomic_fetch_add(&said[0], 1, __ATOMIC_RELEASE);
    } else said[13] = ENDBAD;
    leave(p); return back;
}
/* gate521: the call in GCam's library came here (x30: behind it). after521: GCam's function came back to us, the stack stands as at the call */
__asm__(".text\n\t.p2align 4\n\t.globl gate521\n\t.hidden gate521\ngate521:\n\tsub sp, sp, #208\n\tstp x0, x1, [sp]\n\tstp x2, x3, [sp, #16]\n\tstp x4, x5, [sp, #32]\n\tstp x6, x7, [sp, #48]\n\tstp x8, x30, [sp, #64]\n"
    "\tstp q0, q1, [sp, #80]\n\tstp q2, q3, [sp, #112]\n\tstp q4, q5, [sp, #144]\n\tstp q6, q7, [sp, #176]\n\tmov x0, sp\n\tbl before521\n\tmov x16, x0\n"
    "\tldp q6, q7, [sp, #176]\n\tldp q4, q5, [sp, #144]\n\tldp q2, q3, [sp, #112]\n\tldp q0, q1, [sp, #80]\n\tldp x8, x30, [sp, #64]\n\tldp x6, x7, [sp, #48]\n\tldp x4, x5, [sp, #32]\n\tldp x2, x3, [sp, #16]\n\tldp x0, x1, [sp], #208\n\tbr x16\n"
    "\t.p2align 4\n\t.globl after521\n\t.hidden after521\nafter521:\n\tstp x0, x1, [sp, #-32]!\n\tstr q0, [sp, #16]\n\tbl done521\n\tmov x30, x0\n\tldr q0, [sp, #16]\n\tldp x0, x1, [sp], #32\n\tret\n");
extern OWN void gate521(void);

static void word(u64 at, u32 v) { *(volatile u32 *)at = v; __asm__ volatile("dc cvau, %0\n\tdsb ish\n\tic ivau, %0\n\tdsb ish\n\tisb" :: "r"(at) : "memory"); }
/** base: where GCam's library lies. yes: 1 the light, + 4 evening or indoors, + 2 the dark places too (then only), + 8 a softer end (then only). -> 1: done, 2: was done, less than 0: not the library we know (nothing is changed) */
JNI(int, on)(void *env, void *cls, long base, int yes) {
    (void)env; (void)cls; if (!base) return -100; u32 *w = (u32 *)(base + FREE); said[12] = said[13] = 0;
    if (lib != (u64)base) {
        for (int i = 0; i < 6; i++) if (*(u32 *)(base + SITE[i][0]) != BL(SITE[i][0], SITE[i][1])) return -1 - i;
        for (int i = 0; IS[i][0]; i++) if (*(u32 *)(base + IS[i][0]) != IS[i][1]) return -10 - i;
        for (int i = 0; i < 6; i++) if (sys(226, (long)((base + SITE[i][0]) & ~0x3fffUL), 0x4000, 7, 0, 0, 0)) return -30 - i; if (sys(226, (long)((base + FREE) & ~0x3fffUL), 0x4000, 7, 0, 0, 0)) return -36;
        lib = base; u64 g = (u64)gate521; word((u64)(w + 2), (u32)g); word((u64)(w + 3), (u32)(g >> 32)); word((u64)(w + 1), 0xd61f0200); word((u64)w, 0x58000050);      /* ldr x16, #8; br x16; address */
        for (int i = 0; i < 6; i++) word(base + SITE[i][0], BL(SITE[i][0], FREE)); on = yes; return 1;
    }
    on = yes; return 2;
}
JNI(int, said)(void *env, void *cls, int what) { (void)env; (void)cls; if (what >= 0 && what < 32) return said[what]; if (what >= 64 && what < 64 + SETS) return (int)sets[what - 64]; if (what >= 1024 && what < 1024 + WAYS * STEPS * POINT) return seen[what - 1024]; return 0; }
