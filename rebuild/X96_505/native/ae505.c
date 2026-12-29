/* X96_505: ae490.c with one thing more in base(): a daylight photo laid on one of our darker frames keeps the sky; there GCam's final long exposure (ground) is not more than "most" times its final short one
 * (white of the photo). GCam lowers the short one to what the frame holds by itself ("Preserving highlights"), whatever its limit for the two says, and would leave the long one where it was: more than its tone
 * mapping can lift, which it then makes up for by brightening the whole photo. most is 0 in all other photos. */
/* X96_490: ae485.c as it was (first part, 484 and 485) and a second part: blurred frames stay out of the photo.
 * GCam measures how sharp every frame is, and has a step that throws frames away which are much less sharp than the reference frame, but only for bracketed photos of a few Pixels; its limit is 0
 * here and every frame is merged, also those taken while the phone was already moving away. Second part: behind GCam's last look at the frames (0x3305230, "scene brightness", which ends both kinds of
 * photos before the merge) the clearly blurred ones are let go with GCam's own Drop(), as it does itself in the steps before. What is compared, and when nothing is done: see left490(). */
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
struct state { float lo, hi, want, was; int used; u32 runs; step *gcam; float run[4][4]; int leave, pad; void *before; float most; };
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
    float most = 0;
    if (range[0] >= x484.lo && range[0] < x484.hi) { float w = x484.want, m = r[11]; most = x484.most; x484.was = m; if (m < w) { r[22] *= w / m; r[11] = w; } x484.used++; }
    x484.gcam(keep, a, b, c, range, log, r);
    if (most > 0 && r[1] > 0 && r[12] > most * r[1]) { float f = most * r[1] / r[12]; r[12] *= f; r[23] *= f; }                                                    /* 505; 23: final portrait */
}
/* the settings of the photo are in x22 / x25 there, our choice in them at 0x154; x484.leave at 96, x484.before at 104 */
__asm__(".text\n\t.p2align 2\nzsl484:\tadrp x16, x484\n\tadd x17, x22, #0x154\n\tb 1f\nother484:\tadrp x16, x484\n\tadd x17, x25, #0x154\n1:\tadd x16, x16, :lo12:x484\n\tldr w9, [x16, #96]\n\tcbz w9, 2f\n\tstr wzr, [x16, #96]\n"
    "\tldr w9, [x17]\n\tcmp w9, #1\n\tb.ne 2f\n\tmov w9, #-1\n\tstr w9, [x17]\n2:\tldr x16, [x16, #104]\n\tbr x16\n");
extern OWN void zsl484(void), other484(void); _Static_assert(__builtin_offsetof(struct state, most) == 112 && __builtin_offsetof(struct state, leave) == 96 && __builtin_offsetof(struct state, before) == 104, "state");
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

/* ---------------------------------------------------------------- X96_490 */
typedef unsigned char u8;
typedef void disc(u8 *a, void *tuning, int base, u8 **frames, long n, void *params, void *log);
struct sharp { int is; float detail, noise, white, shake; };                                       /* GCam's measurement; is: 1 = valid */
typedef struct sharp measure(float light, void *raw, void *part, void *meta, void *exposure, void *old, void *tuning, void *threads);
struct blur { int on, left, photos, frames, blurred, kept; float ref, noise, gone[8]; disc *before; measure *sharp; int (*empty)(void *raw); void (*drop)(void *frame); };
extern OWN struct blur x490;                                                                        /* behind x484 (ae490.ld) */
enum { ENHANCED = 0x32d65d4, NORMAL = 0x32fe0a8, LOOK = 0x3305230, SHARP = 0x33bb2dc, DROP = 0x54da2c8, EMPTY = 0x5da803c, WAY = FREE + 68,          /* WAY: words 17 to 20 of the block that never runs */
    RAW = 0x8d8, TYPE = 0x660, FOUND = 0x830, HAS = 0x844 };                                        /* in a frame; its exposure (three factors) is at 16 */
static const u32 IS490[][2] = {{ENHANCED, BL(ENHANCED, LOOK)}, {ENHANCED - 4, 0x8b080261}, {ENHANCED + 4, 0x52859a08}, {ENHANCED - 28, 0xb94eeae2}, {NORMAL, BL(NORMAL, LOOK)}, {NORMAL - 4, 0x9343fd04}, {NORMAL + 4, 0xf0017228}, {NORMAL - 24, 0xb95c6ae2},
    {LOOK, 0xfc160fee}, {LOOK + 44, 0x294924a8}, {SHARP, 0x6db82beb}, {SHARP + 44, 0xf0fe93fb}, {SHARP + 100, 0xf904e7e8}, {DROP, 0xa9be57fe}, {DROP + 12, 0xf9447014}, {DROP + 20, 0x91236015}, {EMPTY, 0xa9bf4ffe}, {EMPTY + 4, 0xf9400408},
    /* the loop in which GCam measures the frames of a normal photo: where it takes everything from */
    {0x32fda3c, 0x9120c3b7}, {0x32fda5c, 0x910043a3}, {0x32fda64, 0xaa1703e4}, {0x32fda68, BL(0x32fda68, SHARP)}, {0x32fda70, 0x396113a8}, {0x32fd8ec, 0x71000d1f}, {0x32fd7c0, 0x52869f08}, {0x32fd844, 0x3dc00320}, {0x32fda34, 0x5285b40a}, {0x32fda4c, 0x5285020a}, {0x32fda58, 0x5288890a},
    {WAY, 0xb240032c}, {WAY + 4, 0xf94043ea}, {WAY + 8, 0xaa1503e0}, {WAY + 12, 0x12800001}, {WAY + 16, 0xd341fd0b}};

static void sort(float *v, int n) { for (int i = 1; i < n; i++) { float x = v[i]; int j = i; while (j > 0 && v[j - 1] > x) { v[j] = v[j - 1]; j--; } v[j] = x; } }

/** The frames of one light, that of most frames (dark ones are there for the lamps and stay): detail = GCam's number less the noise in it. Less than half as much as the reference frame = blurred. Not more than
 *  half of the frames go, and five stay. Nothing is done with few frames, or when the scene shows too little detail against its noise to tell. */
static __attribute__((noinline)) void left490(u8 *shot, void *tuning, int base, u8 **f, long n) {
    float light[64], v[64], d[64], top = 0; int at[64], m = 0, k = 0;
    if (n < 6 || n > 64 || base < 0 || base >= n) return;
    for (int i = 0; i < n; i++) {
        light[i] = 0; u8 *p = f[i]; void *raw = p ? *(void **)(p + RAW) : 0; if (!raw || (x490.empty(raw) & 1) || *(int *)(p + TYPE) == 3) continue;
        float *e = (float *)(p + 16), l = e[0] * e[1] * e[2]; if (!(l > 0)) continue; light[i] = l; v[k++] = l; if (p[HAS] && l > top) top = l;
    }
    if (k < 6) return; sort(v, k); float mid = v[k / 2]; if (!(top > 0)) top = v[k - 1];
    for (int i = 0; i < n; i++) {
        if (!(light[i] > mid * .8f && light[i] < mid * 1.25f)) continue; u8 *p = f[i]; struct sharp *q = (struct sharp *)(p + FOUND);
        if (!p[HAS]) { struct sharp r = x490.sharp(top, *(void **)(p + RAW), shot + 0x34f8, shot + 0x2da0, p + 16, q, tuning, shot + 0x4448); *q = r; p[HAS] = 1; }          /* the last two of a normal photo: GCam does not look at them */
        if (q->is != 1 || !(q->noise > 0)) continue; at[m] = i; d[m] = q->detail; v[m++] = q->noise;
    }
    if (m < 6) return; sort(v, m); float noise = v[m / 2], ref = -1; int all = m, few = 0;
    for (int i = 0; i < m; i++) { d[i] -= noise; if (at[i] == base) ref = d[i]; }
    if (ref < 0) { for (int i = 0; i < m; i++) v[i] = d[i]; sort(v, m); ref = v[m - 2]; }                 /* a dark frame is the reference: the second best of the others */
    x490.photos++; x490.frames = all; x490.blurred = 0; x490.kept = all; x490.ref = ref; x490.noise = noise; if (!(ref > .4f * noise)) return;
    for (int i = 0; i < m; i++) few += at[i] != base && d[i] < .5f * ref;
    x490.blurred = few; int room = all - (all < 10 ? 5 : (all + 1) / 2); if (few > room) few = room;
    for (int j = 0; j < few; j++) {
        int w = -1; for (int i = 0; i < m; i++) if (at[i] != base && at[i] >= 0 && (w < 0 || d[i] < d[w])) w = i;
        if (j < 8) x490.gone[j] = d[w] / ref; __atomic_fetch_add(&x490.left, 1, __ATOMIC_RELAXED); x490.kept--; x490.drop(f[at[w]]); at[w] = -1;
    }
}
static void look490(u8 *a, void *tuning, int base, u8 **f, long n, void *params, void *log) { x490.before(a, tuning, base, f, n, params, log); if (x490.on == 1) left490(a - 0xc0, tuning, base, f, n); }

static int install490(u64 lib) {
    if (*(u32 *)(lib + NORMAL) == BL(NORMAL, WAY)) return 2;
    for (u32 i = 0; i < sizeof IS490 / sizeof *IS490; i++) if (*(u32 *)(lib + IS490[i][0]) != IS490[i][1]) return -1 - (int)i;
    if (rwx(lib + ENHANCED) | rwx(lib + NORMAL) | rwx(lib + WAY)) return -99;
    x490.before = (disc *)(lib + LOOK); x490.sharp = (measure *)(lib + SHARP); x490.empty = (int (*)(void *))(lib + EMPTY); x490.drop = (void (*)(void *))(lib + DROP);
    way(lib + WAY, look490); word(lib + ENHANCED, BL(ENHANCED, WAY)); word(lib + NORMAL, BL(NORMAL, WAY)); return 1;
}

/** X96Cfa187.d(int what, long at, int v); d(int i) of 187 as before */
OWN int d484(void *env, void *cls, int what, u64 at, int v) {
    if (what == 0x484) return install(at);
    if (what == 0x485) return ((int *)&x484)[at & 31];
    if (what == 0x486) return ((volatile int *)&x484)[at & 31] = v;
    if (what == 0x487) return *(volatile int *)at;
    if (what == 0x490) return install490(at);
    if (what == 0x491) return ((volatile int *)&x490)[at & 31];
    if (what == 0x492) return ((volatile int *)&x490)[at & 31] = v;
    return old_d(env, cls, what);
}
