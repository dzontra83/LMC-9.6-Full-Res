/* X96_526 (own code): near things lined up too, what and why: near526.h. Class X96Near526.
 * GCam's library (libgcastartup.so, 9.6), in memory, the file stays as it is: one call comes through here, that of the burst alignment (0x3884fd0) out of AlignRawFrames (0x35cebc4). GCam's alignment runs first, with the same registers and
 * the same arguments on the stack; when it came out of the Sabre merge (GR1) with quad frames, its vectors are gone through once more and those that do not fit are made new, in place. What it answers stays.
 * It is handed (x1) the frames, 0xb0 bytes each: the raw picture (Halide's buffer), 0x88 quad, 0x8c black, 0x9c where the frame's tiles begin; w2 the first frame's number, w3 to w4 the frames of this call, w5 white, x7 GCam's threads; on
 * the stack the vectors, 0x88 bytes a frame: tiles across, down, 3 (x, y, misfit). In its caller's frame: 0x148 who called (0x34898d8: Sabre), 0x160 the pattern (5 to 8 quad), 0x188 the merge's settings (from 0x3a8 on where the tiles begin).
 * The way in lies in 4 words of a block that never runs: GCam's complaint that the first frame's number is not 0 (0x35cee1c to 0x35cee58); Sabre always hands over 0.
 * No libc, no imports: memory straight from the kernel, the work goes to GCam's own threads (0x5a7fef0). BL for BL may be exchanged while another core runs it. */
#include "near526.h"
typedef unsigned long u64; typedef unsigned int u32; typedef unsigned char u8;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Near526_##n
#define OWN __attribute__((visibility("hidden"), used))
#define BL(from, to) (0x94000000 | (((to) - (from)) >> 2 & 0x3ffffff))
enum { ALIGN = 0x3884fd0, SITE = 0x35cebc4, FREE = 0x35cee1c, SABRE = 0x34898d8, PAR = 0x5a7fef0, SLOTS = 16, KEEP = 8, SPOTS = 32, MOST = 512, BUNCH = 4, LONG = 4000 };      /* MOST: blocks of a frame for the exact step; LONG: ms for one photo, then its other frames stay as GCam lined them up */
static const u32 IS[][2] = {{0x35ce918, 0xd10683ff}, {0x35ce91c, 0xa9147bfd}, {0x35ce924, 0xa91667fa}, {0x35ce934, 0xf9002fe5}, {0x35ce938, 0xb90057e2}, {0x35ce958, 0x37002638}, {0x35ceb98, 0xa94423e6}, {0x35ceb9c, 0x910463e1}, {0x35ceba0, 0xb94057e5}, {0x35ceba4, 0xf9402fe7},
    {0x35ceba8, 0x2a1503e2}, {0x35cebac, 0x2a1a03e3}, {0x35cebb0, 0x2a1b03e4}, {0x35cebb4, 0x390023f8}, {0x35cebb8, 0xf9000be8}, {0x35cebbc, 0x910403e8}, {0x35cebc0, 0xf90003e8}, {0x35cebc8, 0x6b17035f}, {0x35cebcc, 0x2a0003fc}, {FREE, 0x93407ea0}, {FREE + 4, 0xf0fe7ca2}, {FREE + 8, 0x91104042},
    {FREE + 12, 0xaa1f03e1}, {FREE + 16, 0x94a621c3}, {0x35ce7b0, 0x3c88c380}, {0x35ce7b4, 0xf9408ec9}, {0x35ce7c0, 0xf809c329}, {0x35ce7c4, 0x3906e3e8}, {0x35ce8bc, 0xb900ab48}, {0x35ce8c0, 0x3c898340}, {0x35ce8c4, 0x3c888341}, {0x3489730, 0xb941675a}, {0x34897b4, 0x5100175d}, {0x3489880, 0x710013bf},
    {0x348989c, 0x2a1f03e7}, {0x34898d4, 0x94051411}, {ALIGN, 0xa9ba7bfd}, {ALIGN + 4, 0xa9016ffc}, {0x3884ff0, 0xf9416bf9}, {0x3885014, 0x394b63e8}, {0x38852e4, 0xf94173e8}, {0x35d4968, 0x1e270001}, {0x35d49b8, 0xfd400041}, {0x35d49c4, 0x0e25d4a3}, {0x35d49c8, 0x2e23dc42}, {0x348b968, 0xf941d488}, {0x348e268, 0xf941d488},
    {PAR, 0xd10483ff}, {PAR + 4, 0xf9006bfd}, {0x5a7ff14, 0xb4000420}, {0x5a7ff2c, 0xf9400000}, {0x5a7ff30, 0x2a0303f8}, {0x5a7ff38, 0x2a0203f6}, {0x5a7ff3c, 0xaa0403f5}, {0x5a7ff50, 0xbd400a61}, {0, 0}};
struct dim { int min, extent, stride; u32 flags; };
struct buf { u64 dev, iface; void *host; u64 flags; u8 code, bits; unsigned short lanes; int dims; struct dim *d; };      /* Halide's picture */
struct frame { struct buf raw; u8 more[0x88 - sizeof(struct buf)], quad, pad[3]; float black[4]; int ox, oy; float gain[2]; u32 end; };
struct field { struct buf v; u8 more[0x88 - sizeof(struct buf)]; };                      /* the vectors of a frame */
_Static_assert(sizeof(struct frame) == 0xb0 && sizeof(struct field) == 0x88 && __builtin_offsetof(struct frame, black) == 0x8c && __builtin_offsetof(struct frame, ox) == 0x9c, "layout");
struct vec { void *from, *to, *end; };
struct saved { const struct vec *frames; long from; long to, white; void **ctx; long first; };              /* as the gate stores them: x1, x3, x4, x5, x7, x2 */
typedef int job(void *ctx, int i, void *all); typedef int par(void *ctx, job *f, int from, int n, void *all);
union room { struct room526 r; struct small526 s; };
struct work { struct raw526 B; struct other526 A[2]; struct flow526 out[2]; int n, tw, th, bx, by, nx, ny, some, want; float *ask[2]; int *list; int hist[SLOTS][2][BINS526]; volatile int busy[SLOTS]; volatile int off, new_; union room *room; };
struct photo { u64 first; int frames, asked, new_, us, most, grid[2], why; };          /* asked: blocks for the exact step; new_: vectors that were changed; why: 0 done, 1 frames of another kind, 2 no memory, 3 took too long */
static struct photo Q[KEEP], cur; static volatile int put_, got, lock_; static u64 lib, align_; static volatile int on; static char text[400];

static inline u64 clock_(void) { u64 v; __asm__ volatile("mrs %0, cntvct_el0" : "=r"(v)); return v; }
static inline u64 rate(void) { u64 v; __asm__("mrs %0, cntfrq_el0" : "=r"(v)); return v ? v : 1; }
static __attribute__((noinline)) long sys(long n, long a, long b, long c, long d, long e, long f) {
    register long x8 __asm__("x8") = n, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c, x3 __asm__("x3") = d, x4 __asm__("x4") = e, x5 __asm__("x5") = f;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc"); return x0;
}
/** room for one thread; there are more places than GCam has threads, if not one waits */
static int take(struct work *w) { for (;;) { for (int i = 0; i < SLOTS; i++) if (!__atomic_exchange_n(&w->busy[i], 1, __ATOMIC_ACQUIRE)) return i; __asm__ volatile("yield"); } }
static void leave(struct work *w, int i) { __atomic_store_n(&w->busy[i], 0, __ATOMIC_RELEASE); }
static int noise(void *ctx, int i, void *all) { struct work *w = all; (void)ctx; const int s = take(w), b = spot526(i, w->some, w->bx * w->by); int *h[2] = {w->hist[s][0], w->hist[s][1]}; quick526(&w->B, w->A, w->n, w->tw, w->th, b % w->bx, b / w->bx, 0, w->nx, h, &w->room[s].s); leave(w, s); return 0; }
static int row(void *ctx, int y, void *all) { struct work *w = all; (void)ctx; const int s = take(w); for (int x = 0; x < w->bx; x++) quick526(&w->B, w->A, w->n, w->tw, w->th, x, y, w->ask, w->nx, 0, &w->room[s].s); leave(w, s); return 0; }
static int exact(void *ctx, int i, void *all) {
    struct work *w = all; (void)ctx; const int s = take(w); struct count526 c = {0, 0, 0, 0};
    for (int k = i * BUNCH; k < (i + 1) * BUNCH && k < w->want; k++) { const int o = w->list[k] >> 24, b = w->list[k] & 0xffffff; block526(&w->B, &w->A[o].r, w->A[o].s, w->A[o].vx, w->A[o].vy, w->tw, w->th, &w->out[o], b % w->nx, b / w->nx, &w->room[s].r, &c); }
    leave(w, s); __atomic_fetch_add(&w->off, (int)c.off, __ATOMIC_RELAXED); __atomic_fetch_add(&w->new_, (int)c.new_, __ATOMIC_RELAXED); return 0;
}
/** GCam's threads, or, without any, one after the other */
static int spread(void **ctx, job *f, int n, struct work *w) { if (ctx && *ctx) return ((par *)(lib + PAR))(ctx, f, 0, n, w); for (int i = 0; i < n; i++) f(0, i, w); return 0; }
static int raw(const struct frame *f, int first, struct raw526 *r) {
    const struct buf *b = &f->raw; if (!f->quad || !b->host || b->code != 1 || b->bits != 16 || b->lanes != 1 || b->dims != 2 || !b->d || b->d[0].min || b->d[1].min || b->d[0].stride != 1 || b->d[1].stride < b->d[0].extent || b->d[0].extent < 512 || b->d[1].extent < 512 || b->d[0].extent > 16384 || b->d[1].extent > 16384 || (b->d[0].extent & 1) || (b->d[1].extent & 1)) return 0;
    *r = (struct raw526){(const u16_ *)b->host, b->d[1].stride, b->d[0].extent, b->d[1].extent, .25f * (f->black[0] + f->black[1] + f->black[2] + f->black[3]), f->ox, f->oy, first}; return r->black >= 0 && r->black < 512;
}
static void more(int frames, const struct work *w, int asked, int us, int why, u64 first) {
    while (__atomic_exchange_n(&lock_, 1, __ATOMIC_ACQUIRE)) __asm__ volatile("yield");
    if (cur.first != first) { if (cur.first) { Q[put_ & (KEEP - 1)] = cur; __atomic_store_n(&put_, put_ + 1, __ATOMIC_RELEASE); } cur = (struct photo){first, 0, 0, 0, 0, 0, {0, 0}, 0}; }
    cur.frames += frames; cur.asked += asked; cur.us += us; if (us > cur.most) cur.most = us; if (why) cur.why = why; if (w) { cur.new_ += w->new_; for (int o = 0; o < w->n; o++) { const int g = w->A[o].r.ox, h = w->A[o].r.oy; if (ab526((float)g) > ab526((float)cur.grid[0])) cur.grid[0] = g; if (ab526((float)h) > ab526((float)cur.grid[1])) cur.grid[1] = h; } }
    __atomic_store_n(&lock_, 0, __ATOMIC_RELEASE);
}
/** how long this photo has taken so far, us */
static int spent(u64 first) { while (__atomic_exchange_n(&lock_, 1, __ATOMIC_ACQUIRE)) __asm__ volatile("yield"); const int u = cur.first == first ? cur.us : 0; __atomic_store_n(&lock_, 0, __ATOMIC_RELEASE); return u; }
/** GCam has lined up some frames: a = what it was handed, sp = its caller's stack */
OWN void after526(const struct saved *a, const u8 *sp) {
    if (!on || *(const u64 *)(sp + 0x148) != lib + SABRE) return; const int p = *(const int *)(sp + 0x160); if (p < 5 || p > 8 || *(const int *)(sp + 0x140) != p - 5) return;       /* GR1 with quad frames only */
    const u64 t0 = clock_(); const struct frame *f = a->frames->from; const struct field *v = (*(const struct vec *const *)sp)->from; const int first = (int)a->first, from = (int)a->from, n = (int)(((u64)a->frames->to - (u64)f) / sizeof *f), m = (int)(((u64)(*(const struct vec *const *)sp)->to - (u64)v) / sizeof *v), to = (int)a->to < n ? (int)a->to : n; if (!f || !v || first < 0 || first >= n || from < 0 || to > m) return;
    const struct vec *grid = 0; { const u64 s = *(const u64 *)(sp + 0x188); if (s && !(s & 7)) { grid = (const struct vec *)(s + 0x3a8); if (!grid->from || ((u64)grid->from & 3) || (u64)grid->to < (u64)grid->from) grid = 0; } }       /* where the merge itself lets the tiles begin */
    const u64 key = (u64)f[first].raw.host; const int white = (int)a->white; struct raw526 B; if (white < 255 || white > 1023 || !raw(&f[first], p > 6, &B)) { more(0, 0, 0, 0, 1, key); return; } if (spent(key) > LONG * 1000) { more(0, 0, 0, 0, 3, key); return; }
    const int tw = (B.w / 2 + TS - 1) / TS, th = (B.h / 2 + TS - 1) / TS, bx = (tw + QT - 1) / QT, by = (th + QT - 1) / QT, nx = (tw + BT - 1) / BT, ny = (th + BT - 1) / BT; const long cells = (long)tw * th;
    for (int i = from; i < to;) {
        int id[2], k = 0; struct raw526 A[2]; for (; i < to && k < 2; i++) { if (i == first) continue; const struct buf *q = &v[i].v; if (!raw(&f[i], p > 6, &A[k]) || A[k].w != B.w || A[k].h != B.h || !q->host || q->code != 2 || q->bits != 32 || q->dims != 3 || !q->d || q->d[0].min || q->d[1].min || q->d[2].min || q->d[0].extent != tw || q->d[1].extent != th || q->d[2].extent < 2) { more(1, 0, 0, 0, 1, key); continue; }
            if (grid && (u64)grid->from + 8 * (u64)(i + 1) <= (u64)grid->to) { const int *g = (const int *)grid->from + 2 * i; A[k].ox = g[0]; A[k].oy = g[1]; } if (A[k].ox < -QB || A[k].ox > QB || A[k].oy < -QB || A[k].oy > QB) { more(1, 0, 0, 0, 1, key); continue; } id[k++] = i; }
        if (!k) continue;
        const long head = (sizeof(struct work) + 63) & ~63L, vecs = (8 * cells + 63) & ~63L, asks = (4L * nx * ny + 63) & ~63L, lists = (8L * nx * ny + 63) & ~63L, each = (sizeof(union room) + 63) & ~63L, all = head + 2 * vecs + 2 * asks + lists + SLOTS * each; const long at = sys(222, 0, all, 3, 0x22, -1, 0); if (at < 0 && at > -4096) { more(k, 0, 0, 0, 2, key); continue; }
        struct work *w = (struct work *)at; u8 *z = (u8 *)at + head; w->B = B; w->n = k; w->tw = tw; w->th = th; w->bx = bx; w->by = by; w->nx = nx; w->ny = ny; w->some = bx * by < SPOTS ? bx * by : SPOTS;
        for (int o = 0; o < k; o++) { const struct buf *q = &v[id[o]].v; float *c = (float *)z; z += vecs; const float *s = q->host; w->out[o] = (struct flow526){(float *)q->host, q->d[0].stride, q->d[1].stride, q->d[2].stride}; for (int y = 0; y < th; y++) for (int x = 0; x < tw; x++) { const float *e = s + (long)y * q->d[1].stride + (long)x * q->d[0].stride; const float g = e[0], h = e[q->d[2].stride]; const int ok = ab526(g) < 1000 && ab526(h) < 1000; c[(long)y * tw + x] = ok ? g : 0; c[cells + (long)y * tw + x] = ok ? h : 0; }
            w->A[o] = (struct other526){A[o], c, c + cells, 0}; w->ask[o] = (float *)z; z += asks; }
        for (int o = k; o < 2; o++) z += vecs + asks; w->list = (int *)z; z += lists; w->room = (union room *)z;
        spread(a->ctx, noise, w->some, w); int good = 0; for (int o = 0; o < k; o++) { int *h = w->hist[0][o]; for (int s = 1; s < SLOTS; s++) for (int b = 0; b < BINS526; b++) h[b] += w->hist[s][o][b]; const float s = level526(h); w->A[o].s = s; good += s > 0; }
        if (good == k) { spread(a->ctx, row, by, w); for (int o = 0; o < k; o++) { int *l = w->list + w->want; const int c = pick526(w->ask[o], nx * ny, MOST, l); for (int j = 0; j < c; j++) l[j] |= o << 24; w->want += c; } if (w->want) spread(a->ctx, exact, (w->want + BUNCH - 1) / BUNCH, w); }
        more(k, w, w->want, 0, 0, key); sys(215, at, all, 0, 0, 0, 0);
    }
    more(0, 0, 0, (int)((clock_() - t0) * 1000 / (rate() / 1000)), 0, key);
}
__asm__(".text\n\t.p2align 4\n\t.globl gate526\n\t.hidden gate526\ngate526:\n\tstp x29, x30, [sp, #-96]!\n\tmov x29, sp\n\tstp x1, x3, [sp, #16]\n\tstp x4, x5, [sp, #32]\n\tstp x7, x2, [sp, #48]\n"
    "\tldp x16, x17, [sp, #96]\n\tldp x9, x10, [sp, #112]\n\tsub sp, sp, #32\n\tstp x16, x17, [sp]\n\tstp x9, x10, [sp, #16]\n\tadrp x16, aligned526\n\tldr x16, [x16, :lo12:aligned526]\n\tblr x16\n\tadd sp, sp, #32\n"
    "\tstr x0, [sp, #64]\n\ttbz w0, #0, 1f\n\tadd x0, sp, #16\n\tadd x1, sp, #96\n\tbl after526\n1:\tldr x0, [sp, #64]\n\tldp x29, x30, [sp], #96\n\tret\n");
extern OWN void gate526(void); OWN u64 aligned526;

static void word(u64 at, u32 v) { *(volatile u32 *)at = v; __asm__ volatile("dc cvau, %0\n\tdsb ish\n\tic ivau, %0\n\tdsb ish\n\tisb" :: "r"(at) : "memory"); }
/** the shutter was pressed. base: where GCam's library lies, yes: 1 on, 0 GCam's own way. -> 1 set now, 2 was set, less than 0: not the library we know, nothing changed */
JNI(int, on)(void *env, void *cls, u64 base, int yes) {
    (void)env; (void)cls; if (!base) return -100; if (lib) { on = yes; return 2; }
    for (int i = 0; IS[i][0]; i++) if (*(const u32 *)(base + IS[i][0]) != IS[i][1]) return -1 - i; if (*(const u32 *)(base + SITE) != BL(SITE, ALIGN)) return -70;
    if (sys(226, (long)((base + SITE) & ~0x3fffUL), 0x4000, 7, 0, 0, 0)) return -71;
    aligned526 = align_ = base + ALIGN; lib = base; on = yes; const u64 w = base + FREE, g = (u64)gate526; word(w + 8, (u32)g); word(w + 12, (u32)(g >> 32)); word(w + 4, 0xd61f0200); word(w, 0x58000050);      /* ldr x16, #8; br x16; address */
    word(base + SITE, BL(SITE, FREE)); return 1;
}

static char *say_(char *p, const char *s) { while (*s) *p++ = *s++; return p; }
static char *num(char *p, long n, int d) { char t[24]; int i = 0; if (n < 0) { *p++ = '-'; n = -n; } do { t[i++] = '0' + n % 10; n /= 10; if (d && i == d) t[i++] = '.'; } while (n || (d && i < d + 2)); while (i) *p++ = t[--i]; return p; }
/** the photos since the last question, one at a time, for the log. A photo is asked for when its merge is over: what is still open then is told too. -> null: no more */
JNI(void *, say)(void *env, void *cls) {
    (void)cls; struct photo o; while (__atomic_exchange_n(&lock_, 1, __ATOMIC_ACQUIRE)) __asm__ volatile("yield"); if (put_ - got > KEEP) got = put_ - KEEP; int is = 1; if (got != put_) o = Q[got++ & (KEEP - 1)]; else if (cur.first) { o = cur; cur.first = 0; } else is = 0; __atomic_store_n(&lock_, 0, __ATOMIC_RELEASE); if (!is) return 0; char *p = text;
    p = num(p, o.frames, 0); p = say_(p, " frames gone through; "); p = num(p, o.asked, 0); p = say_(p, " places of 128 x 128 did not fit, "); p = num(p, o.new_, 0); p = say_(p, " vectors new; "); p = num(p, o.us / 1000, 0); p = say_(p, " ms, at most "); p = num(p, o.most / 1000, 0); p = say_(p, " at a time; tiles begin up to "); p = num(p, o.grid[0], 0); *p++ = ' '; p = num(p, o.grid[1], 0); p = say_(p, " off");
    p = say_(p, o.why == 1 ? "; some frames are of another kind, left alone" : o.why == 2 ? "; no memory" : o.why == 3 ? "; that took too long, the other frames as GCam lined them up" : ""); *p = 0; return (*(void *(***)(void *, const char *))env)[167](env, text);      /* NewStringUTF */
}
