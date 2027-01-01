/* X96_525 (own code): the last step of merge 1 for quad frames. What and why: res525.h. Class X96Res525.
 * GCam's library (libgcastartup.so, 9.6), in memory, the file stays as it is: one call comes through here, that of the last step (0x34966e0) at the end of the merge (0x348cdd4). It is handed the merged picture (x7: Halide's buffer, half floats: red,
 * green, blue, share of the frames), the frames (w3), the merge's settings (x1: from 0x18 on the two numbers of frames between which GCam goes over from its Bayer demosaic to the merged colours), the gains that take the white balance
 * out again (x4) and how clean the first frame is (s1). The sensor's pattern stands in the caller's frame (0xe8, there 0x164): 1 to 4 Bayer, 5 to 8 quad.
 *  - quad: other numbers of frames are handed over, which no place is under, and the picture gets the colour step; then GCam's own function with all other registers and the stack as they were.
 *  - Bayer, switched off, anything unknown: straight on to GCam's function, nothing changed.
 * The way in lies in 4 words of a block that never runs: GCam's complaint that the first number is not smaller than the second (0x3496b94 to 0x3496bd8), and those are 3 and 4, always.
 * No libc, no imports: memory straight from the kernel, the work goes to GCam's own threads (0x5a7fef0, as its last step does it). BL for BL may be exchanged while another core runs it. */
#include "res525.h"
typedef unsigned long u64; typedef unsigned int u32; typedef unsigned short u16; typedef unsigned char u8;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Res525_##n
#define OWN __attribute__((visibility("hidden"), used))
#define BL(from, to) (0x94000000 | (((to) - (from)) >> 2 & 0x3ffffff))
enum { LAST = 0x34966e0, SITE = 0x348cdd4, FREE = 0x3496bc8, PAR = 0x5a7fef0, SLOTS = 16, KEEP = 8 };
/* what must stand there: how the pattern is read and handed over, the arguments of the call, what the function takes out of the settings, the complaint and the way to it, the parallel loop and how the last step calls it */
static const u32 IS[][2] = {{0x348cb68, 0xf94077e8}, {0x348cb78, 0xb9416500}, {0x348cc54, 0xb9400260}, {0x348cc58, 0x94a9ae31}, {0x348cc78, 0x2a0003f3}, {0x348cd5c, 0xf94083e0}, {0x348cd6c, 0x9114c3e1}, {0x348cd70, 0x9125c3e4}, {0x348cd74, 0x910bf3e5},
    {0x348cd78, 0x910783e7}, {0x348cd7c, 0x2a1303e2}, {0x348cd80, 0x2a1c03e3}, {0x348cdd0, 0xa900d3e8}, {0x348cdd8, 0xaa0003f3}, {LAST, 0x6db733ed}, {LAST + 4, 0x6d012beb}, {0x349670c, 0xaa0103fb}, {0x3496714, 0xb9000fe2}, {0x3496740, 0x2a0303fa},
    {0x3496890, 0x2d430361}, {0x3496894, 0x1e212000}, {0x3496898, 0x540017ed}, {0x349689c, 0x1e213801}, {0x34968a8, 0x1e220342}, {0x34968c0, 0xaa1303fb}, {0x34968c8, 0x1e21180a}, {0x34968d8, 0x1e22882b}, {0x3496904, 0xa9414ff4}, {0x349696c, 0x94003b1a},
    {0x3496b90, 0xd65f03c0}, {0x3496b94, 0xb0fe8160}, {0x3496b98, 0x910e0400}, {FREE - 4, 0x90fe81e1}, {FREE, 0x91330421}, {FREE + 4, 0x910343e0}, {FREE + 8, 0x97af1abd}, {FREE + 12, 0x910343e0}, {FREE + 16, 0x94ab0a72}, {FREE + 20, 0xd10243ff},
    {PAR, 0xd10483ff}, {PAR + 4, 0xf9006bfd}, {0x5a7ff14, 0xb4000420}, {0x5a7ff30, 0x2a0303f8}, {0x5a7ff38, 0x2a0203f6}, {0x5a7ff3c, 0xaa0403f5}, {0x34a68a0, 0x94976594}, {0, 0}};
struct dim { int min, extent, stride; u32 flags; };
struct buf { u64 dev, iface; void *host; u64 flags; u8 code, bits; u16 lanes; int dims; struct dim *d; };      /* Halide's picture */
struct regs { u64 x[9], lr; float q[2][4]; };                                          /* as the gate stores them */
struct two { u64 set, to; };
typedef int job(void *ctx, int i, void *all); typedef int par(void *ctx, job *f, int from, int n, void *all);
static const float NEVER[16] = {[6] = -2, [7] = -1};                                   /* settings for GCam's last step: its demosaic ends at -2 to -1 frames. It reads these two only */
struct work { struct merged m; float *edge, *room; long each; volatile int busy[SLOTS], few, calm; };
struct photo { int w, h, frames, few, calm, us, why; };                                /* few, calm: thousandths of the picture; why: 0 done, 1 the picture is of another kind, 2 no memory, 3 GCam's loop said no */
static struct photo Q[KEEP]; static volatile int put_, got, full[KEEP]; static u64 lib; static volatile int on; static char text[256];

static inline u64 clock_(void) { u64 v; __asm__ volatile("mrs %0, cntvct_el0" : "=r"(v)); return v; }
static inline u64 rate(void) { u64 v; __asm__("mrs %0, cntfrq_el0" : "=r"(v)); return v ? v : 1; }
static __attribute__((noinline)) long sys(long n, long a, long b, long c, long d, long e, long f) {
    register long x8 __asm__("x8") = n, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c, x3 __asm__("x3") = d, x4 __asm__("x4") = e, x5 __asm__("x5") = f;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc"); return x0;
}
/** room for one thread; there are more places than GCam has threads, if not one waits */
static int take(struct work *w) { for (;;) { for (int i = 0; i < SLOTS; i++) if (!__atomic_exchange_n(&w->busy[i], 1, __ATOMIC_ACQUIRE)) return i; __asm__ volatile("yield"); } }
static void leave(struct work *w, int i) { __atomic_store_n(&w->busy[i], 0, __ATOMIC_RELEASE); }
static int borders(void *ctx, int i, void *all) { struct work *w = all; (void)ctx; int s = take(w); border525(&w->m, i, w->edge, w->room + s * w->each); leave(w, s); return 0; }
static int bands(void *ctx, int i, void *all) {
    struct work *w = all; (void)ctx; struct count525 c = {0, 0}; int s = take(w); band525(&w->m, i, w->edge, w->room + s * w->each, &c); leave(w, s);
    __atomic_fetch_add(&w->few, (int)c.few, __ATOMIC_RELAXED); __atomic_fetch_add(&w->calm, (int)c.calm, __ATOMIC_RELAXED); return 0;
}
static void step(const struct regs *r, struct photo *o) {
    const struct buf *b = (const struct buf *)r->x[7]; const float *g = (const float *)r->x[4]; void *ctx = (void *)r->x[0]; o->why = 1;
    if (!b || !b->host || b->bits != 16 || b->lanes != 1 || b->dims != 3 || !b->d || !g || o->frames < 2 || o->frames > 64) return; const struct dim *d = b->d;
    if (d[0].min || d[1].min || d[2].min || d[0].stride != 4 || d[2].stride != 1 || d[2].extent != 4 || d[0].extent < 64 || d[1].extent < 64 || d[0].extent > WIDE525 || d[1].extent > WIDE525 || d[1].stride < 4L * d[0].extent) return;
    struct work w; w.m = (struct merged){(half *)b->host, d[0].extent, d[1].extent, d[1].stride, (float)o->frames, {0, 0, 0}, grain525(r->q[1][0]), 0, 0}; limits525(&w.m); o->w = w.m.w; o->h = w.m.h; w.few = w.calm = 0;
    for (int c = 0; c < 3; c++) { if (!(g[c] > .02f && g[c] < 50)) return; w.m.top[c] = BURNT525 / g[c]; } for (int i = 0; i < SLOTS; i++) w.busy[i] = 0;
    int n = (w.m.h + HIGH525 - 1) / HIGH525; long e = (n + 1) * edge525(w.m.w), all; w.each = (room525(w.m.w) + 15) & ~15L; e = (e + 15) & ~15L; all = (e + SLOTS * w.each) * 4; long a = sys(222, 0, all, 3, 0x22, -1, 0); if (a < 0 && a > -4096) { o->why = 2; return; }
    w.edge = (float *)a; w.room = w.edge + e; par *loop = (par *)(lib + PAR); o->why = loop(ctx, borders, 0, n + 1, &w) || loop(ctx, bands, 0, n, &w) ? 3 : 0; sys(215, a, all, 0, 0, 0, 0);
    float k = 1000.f / ((float)w.m.w * w.m.h); o->few = (int)(w.few * k + .5f); o->calm = (int)(w.calm * k + .5f);
}
/** GCam is about to call its last step: r = its registers, sp = its stack. -> the settings for it, and where it is */
OWN struct two before525(const struct regs *r, const u8 *sp) {
    struct two t = {r->x[1], lib + LAST}; const u8 *m = *(const u8 *const *)(sp + 0xe8); if (!on || !m || ((u64)m & 3)) return t; int p = *(const int *)(m + 0x164); if (p < 5 || p > 8 || (int)r->x[2] != p - 4) return t;
    u64 t0 = clock_(); struct photo o = {0, 0, (int)r->x[3], 0, 0, 0, 0}; step(r, &o); o.us = (int)((clock_() - t0) * 1000 / (rate() / 1000)); int i = __atomic_fetch_add(&put_, 1, __ATOMIC_ACQ_REL) & (KEEP - 1); full[i] = 0; Q[i] = o; __atomic_store_n(&full[i], 1, __ATOMIC_RELEASE);
    t.set = (u64)NEVER; return t;
}
__asm__(".text\n\t.p2align 4\n\t.globl gate525\n\t.hidden gate525\ngate525:\n\tsub sp, sp, #112\n\tstp x0, x1, [sp]\n\tstp x2, x3, [sp, #16]\n\tstp x4, x5, [sp, #32]\n\tstp x6, x7, [sp, #48]\n\tstp x8, x30, [sp, #64]\n\tstp q0, q1, [sp, #80]\n"
    "\tmov x0, sp\n\tadd x1, sp, #112\n\tbl before525\n\tmov x16, x1\n\tstr x0, [sp, #8]\n"
    "\tldp q0, q1, [sp, #80]\n\tldp x8, x30, [sp, #64]\n\tldp x6, x7, [sp, #48]\n\tldp x4, x5, [sp, #32]\n\tldp x2, x3, [sp, #16]\n\tldp x0, x1, [sp], #112\n\tbr x16\n");
extern OWN void gate525(void);

static void word(u64 at, u32 v) { *(volatile u32 *)at = v; __asm__ volatile("dc cvau, %0\n\tdsb ish\n\tic ivau, %0\n\tdsb ish\n\tisb" :: "r"(at) : "memory"); }
/** the shutter was pressed. base: where GCam's library lies, yes: 1 on, 0 GCam's own way. -> 1 set now, 2 was set, less than 0: not the library we know, nothing changed */
JNI(int, on)(void *env, void *cls, u64 base, int yes) {
    (void)env; (void)cls; if (!base) return -100; if (lib) { on = yes; return 2; }
    for (int i = 0; IS[i][0]; i++) if (*(const u32 *)(base + IS[i][0]) != IS[i][1]) return -1 - i; if (*(const u32 *)(base + SITE) != BL(SITE, LAST)) return -60;
    if (sys(226, (long)((base + FREE) & ~0x3fffUL), 0x4000, 7, 0, 0, 0) || sys(226, (long)((base + SITE) & ~0x3fffUL), 0x4000, 7, 0, 0, 0)) return -61;
    lib = base; on = yes; u64 w = base + FREE, g = (u64)gate525; word(w + 8, (u32)g); word(w + 12, (u32)(g >> 32)); word(w + 4, 0xd61f0200); word(w, 0x58000050);      /* ldr x16, #8; br x16; address */
    word(base + SITE, BL(SITE, FREE)); return 1;
}

static char *say_(char *p, const char *s) { while (*s) *p++ = *s++; return p; }
static char *num(char *p, long n, int d) { char t[24]; int i = 0; if (n < 0) { *p++ = '-'; n = -n; } do { t[i++] = '0' + n % 10; n /= 10; if (d && i == d) t[i++] = '.'; } while (n || (d && i < d + 2)); while (i) *p++ = t[--i]; return p; }
/** the merges since the last question, one at a time, for the log. -> null: no more */
JNI(void *, say)(void *env, void *cls) {
    (void)cls; int i = got; if (i == __atomic_load_n(&put_, __ATOMIC_ACQUIRE)) return 0; if (put_ - i > KEEP) i = put_ - KEEP; if (!__atomic_load_n(&full[i & (KEEP - 1)], __ATOMIC_ACQUIRE)) return 0; struct photo o = Q[i & (KEEP - 1)]; got = i + 1; char *p = text;
    static const char *const WHY[4] = {"", "; colour as merged, the picture is of an unknown kind", "; colour as merged, no memory", "; GCam's threads said no"};
    p = num(p, o.frames, 0); p = say_(p, " frames"); if (o.w) { p = say_(p, ", "); p = num(p, o.w, 0); p = say_(p, " x "); p = num(p, o.h, 0); } if (o.why == 0 || o.why == 3) { p = say_(p, "; fewer than 4 fit (something moved) in "); p = num(p, o.few, 1); p = say_(p, " % of the photo; colour made new in "); p = num(p, o.calm, 1); p = say_(p, " %"); }
    p = say_(p, WHY[o.why & 3]); p = say_(p, ", "); p = num(p, o.us / 1000, 0); p = say_(p, " ms"); *p = 0; return (*(void *(***)(void *, const char *))env)[167](env, text);      /* NewStringUTF */
}
