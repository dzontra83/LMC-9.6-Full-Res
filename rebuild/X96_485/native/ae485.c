/* X96_485 (484 with one difference, in 3.), added to libx96cfa187.so behind X96Cfa187.d. GCam's library (libgcastartup.so, 9.6) gets a few small changes in memory, the file stays as it is:
 *  1. ShotParams_base_frame_override_index_set leaves the value alone when it is given a negative one. GCam writes "no choice" (-1, which a new ShotParams has anyway) right before
 *     every photo, over the choice made by X96Dark483.shot().
 *  2. Before GCam looks at that value for the reference frame (two versions of that code), it is taken back when the photo got no dark frames of ours: then GCam chooses as ever.
 *  3. The two calls of "finalise the exposure" (0x5a8784c) in its exposure measurement come through here. Plan / viewfinder: the result is noted. Reference frame of a photo: when that is
 *     one of our dark frames (its lower exposure limit lies in lo .. hi), the measured brightness of the room is not taken for less than X96Dark483 asks for (0.9 of the plan's): on very dark
 *     frames GCam finds far too little. A brighter one stays (484 took the plan's in any case). Every limit after that is GCam's own.
 * Code is written word by word with the instruction cache kept in step; BL for BL may be exchanged while another core runs it. */
typedef unsigned int u32; typedef unsigned long u64;
typedef void step(float keep, void *a, void *b, void *c, float *range, void *log, float *r);        /* r: ideal short 0, final short 1, ideal long 11, final long 12, ideal portrait 22 */
#define OWN __attribute__((visibility("hidden")))
struct state { float lo, hi, want, was; int used; u32 runs; step *gcam; float run[4][4]; int leave, pad; void *before; };
extern OWN struct state x484;                                                                       /* free end of the data page, zero at the start (ae485.ld) */
extern OWN int old_d(void *env, void *cls, int i);
enum { PLAN = 0x5a870d8, BASE = 0x5a871f4, FINAL = 0x5a8784c, ZSL = 0x3308cac, OTHER = 0x33077cc, BEFORE = 0x5f00b84, FREE = 0x5a88134, SET = 0x32af674 };  /* FREE: "Overriding final short TET", a developer switch that no phone has: 31 words that never run */
#define BL(from, to) (0x94000000 | (((to) - (from)) >> 2 & 0x3ffffff))
static const u32 IS[][2] = {{PLAN, BL(PLAN, FINAL)}, {BASE, BL(BASE, FINAL)}, {FINAL, 0xd10543ff}, {FREE - 4, 0x5400040d}, {FREE, 0x90003569}, {FREE + 60, 0x3941e3e8}, {FREE + 64, 0xf9400b49},
    {ZSL, BL(ZSL, BEFORE)}, {ZSL + 4, 0xb94156c0}, {OTHER, BL(OTHER, BEFORE)}, {OTHER + 4, 0xb9415720},
    {SET, 0xb4000042}, {SET + 4, 0xb9015444}, {SET + 8, 0xd65f03c0}, {SET + 12, 0xb9415440}, {SET + 16, 0xd65f03c0}};

static void plan(float keep, void *a, void *b, void *c, float *range, void *log, float *r) {
    x484.gcam(keep, a, b, c, range, log, r);
    float *o = x484.run[__atomic_fetch_add(&x484.runs, 1, __ATOMIC_RELAXED) & 3]; o[0] = r[0]; o[1] = r[1]; o[2] = r[11]; o[3] = r[12];
}
static void base(float keep, void *a, void *b, void *c, float *range, void *log, float *r) {
    if (range[0] >= x484.lo && range[0] < x484.hi) { float w = x484.want, m = r[11]; x484.was = m; if (m < w) { r[22] *= w / m; r[11] = w; } x484.used++; }
    x484.gcam(keep, a, b, c, range, log, r);
}
/* the settings of the photo are in x22 / x25 there, our choice in them at 0x154; x484.leave at 96, x484.before at 104 */
__asm__(".text\n\t.p2align 2\nzsl484:\tadrp x16, x484\n\tadd x17, x22, #0x154\n\tb 1f\nother484:\tadrp x16, x484\n\tadd x17, x25, #0x154\n1:\tadd x16, x16, :lo12:x484\n\tldr w9, [x16, #96]\n\tcbz w9, 2f\n\tstr wzr, [x16, #96]\n"
    "\tldr w9, [x17]\n\tcmp w9, #1\n\tb.ne 2f\n\tmov w9, #-1\n\tstr w9, [x17]\n2:\tldr x16, [x16, #104]\n\tbr x16\n");
extern OWN void zsl484(void), other484(void); _Static_assert(__builtin_offsetof(struct state, leave) == 96 && __builtin_offsetof(struct state, before) == 104, "state");
static __attribute__((noinline)) void word(u64 at, u32 v) { *(volatile u32 *)at = v; __asm__ volatile("dc cvau, %0\n\tdsb ish\n\tic ivau, %0\n\tdsb ish\n\tisb" :: "r"(at) : "memory"); }
static __attribute__((noinline)) long rwx(u64 at) {                                                 /* mprotect: one 16 KB page, or four of 4 KB */
    register long n __asm__("x8") = 226, a __asm__("x0") = (long)(at & ~0x3fffUL), l __asm__("x1") = 0x4000, m __asm__("x2") = 7;
    __asm__ volatile("svc #0" : "+r"(a) : "r"(n), "r"(l), "r"(m) : "memory", "cc"); return a;
}
static __attribute__((noinline)) void way(u64 h, void *f) { word(h, 0x58000050); word(h + 4, 0xd61f0200); word(h + 8, (u32)(u64)f); word(h + 12, (u32)((u64)f >> 32)); }      /* ldr x16, #8; br x16; address */

static int install(u64 lib) {
    if (*(u32 *)(lib + PLAN) == BL(PLAN, FREE)) return 2;                                           /* done before */
    for (u32 i = 0; i < sizeof IS / sizeof *IS; i++) if (*(u32 *)(lib + IS[i][0]) != IS[i][1]) return -1 - (int)i;
    if (rwx(lib + PLAN) | rwx(lib + FREE) | rwx(lib + ZSL) | rwx(lib + OTHER) | rwx(lib + SET)) return -20;
    x484.gcam = (step *)(lib + FINAL); x484.before = (void *)(lib + BEFORE); way(lib + FREE, plan); way(lib + FREE + 16, base); way(lib + FREE + 32, zsl484); way(lib + FREE + 48, other484);
    word(lib + PLAN, BL(PLAN, FREE)); word(lib + BASE, BL(BASE, FREE + 16)); word(lib + ZSL, BL(ZSL, FREE + 32)); word(lib + OTHER, BL(OTHER, FREE + 48));
    word(lib + SET, 0xb4000082); word(lib + SET + 4, 0x37f80064); word(lib + SET + 8, 0xb9015444);  /* cbz x2, ret; tbnz w4, #31, ret; str w4, [x2, #0x154] (then the getter: ldr w0, ret) */
    return 1;
}

/** X96Cfa187.d(int what, long at, int v); d(int i) of 187 as before */
OWN int d484(void *env, void *cls, int what, u64 at, int v) {
    if (what == 0x484) return install(at);
    if (what == 0x485) return ((int *)&x484)[at & 31];
    if (what == 0x486) return ((volatile int *)&x484)[at & 31] = v;
    if (what == 0x487) return *(volatile int *)at;
    return old_d(env, cls, what);
}
