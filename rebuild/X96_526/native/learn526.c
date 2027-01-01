/* X96_526 (from 524, own code): GCam's example scenes, taught, now by the colour of the light; and what GCam sees goes to the log. What and why: learn526.h. Class X96Learn524.
 * GCam's library (libgcastartup.so, 9.6), in memory, the file stays as it is:
 *  - its list of examples is one object, made at first use by the function at 0x5afd2f8: number and place of the examples for the highlights at 0x18 and 0x20, for the room at 0x48 and 0x50. The room's number and place are
 *    exchanged for those of a longer list of our own (place first, then the number; back: the number first), so no code of GCam is changed for that.
 *  - one call in its exposure measurement (0x5a84140, to 0x5a83b70, which cuts the light into the 28 numbers) comes through here: the scene is complete then but for faces and burnt places, which stand in its input (x29: 0x104, 0x108);
 *    x22 are the settings, the exposure of the picture at 0x1c. Nothing is changed there, the numbers are noted.
 * No libc, no imports: memory straight from the kernel. BL for BL may be exchanged while another core runs it. */
#include "learn526.h"
typedef unsigned long u64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Learn524_##n
#define OWN __attribute__((visibility("hidden"), used))
#define BL(from, to) (0x94000000 | (((to) - (from)) >> 2 & 0x3ffffff))
enum { LIST = 0x5afd2f8, CUT = 0x5a83b70, SITE = 0x5a84140, FREE = 0x5a881a0,            /* words 27 to 30 of the block that never runs ("Overriding final short TET", a developer switch; 484, 490 and 521 use words 0 to 26) */
    DATA = 0x1968fd0, SHORTS = 5008, LONGS = 23839, PRINT = 150829195, KEEP = 16 };
/* what must stand there: the way in of the functions, how the search takes number, place and size of the examples, the call and what is around it, the free words and the branch over them */
static const u32 IS[][2] = {{LIST, 0xa9bf4ffe}, {LIST + 4, 0x9001af48}, {LIST + 24, 0xf941ba60}, {LIST + 28, 0xa8c14ffe}, {CUT, 0xd10243ff}, {CUT + 4, 0xfd000bea}, {0x5afc530, 0xd10143ff}, {0x5afc558, 0x1e209002},
    {0x5a84130, 0x9109e3e1}, {0x5a84134, 0x91008263}, {0x5a84138, 0x2a1803e0}, {0x5a8413c, 0x52800062}, {0x5a84144, 0xbd41d7e1}, {0x5a8410c, 0xbd401ec0}, {0x5a8414c, 0x394413a8}, {0x5a84150, 0xbd410ba0}, {0x5a84170, 0xf94006d3},
    {0x5a842f8, 0x9ba84ee8}, {0x5a842fc, 0xb9801908}, {0x5a84360, 0xf8420f49}, {0x5a845c8, 0x9b15527d}, {0x5a845d8, 0x9401dfd6}, {FREE, 0x36000068}, {FREE + 4, 0xf9400b40}, {FREE + 8, 0x94149b0d}, {FREE + 12, 0xb9005ff8}, {0x5a88130, 0x5400040d}, {0, 0}};
struct own { float t, asked, light, clip; i16 face; i16 h[28]; };
static const struct own MINE_[] = {
#include "own526.inc"
};
enum { M = sizeof MINE_ / sizeof *MINE_ };
struct look { int room; scene s; };                                                    /* one measurement: of the highlights (0) or of the room (1) */
static struct look L[KEEP]; static volatile int looks, kept; static volatile int full[KEEP];
static u64 lib; static u8 *list; static scene *mixed, own[M]; static float asked[M]; static const scene *was; static int in, share = 100; static char text[1024];
typedef void cut(int room, void *light, long three, i16 *h); OWN cut *cut524;

static __attribute__((noinline)) long sys(long n, long a, long b, long c, long d, long e, long f) {
    register long x8 __asm__("x8") = n, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c, x3 __asm__("x3") = d, x4 __asm__("x4") = e, x5 __asm__("x5") = f;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc"); return x0;
}
static void word(u64 at, u32 v) { *(volatile u32 *)at = v; __asm__ volatile("dc cvau, %0\n\tdsb ish\n\tic ivau, %0\n\tdsb ish\n\tisb" :: "r"(at) : "memory"); }

/** in place of GCam's 0x5a83b70: does the same, then notes the scene (it starts 32 bytes before its numbers). One that is much like one already noted (30 of 40) is not noted again: the viewfinder measures all the time.
 *  Until 525 only the first two were, and for 3 of 15 photos those were not the ones the photo was taken with. The photo's report says how alike its scene was ("conf"), that finds the line */
OWN void note524(int room, void *light, long three, i16 *h, const u8 *from, const u8 *set) {
    (void)set; cut524(room, light, three, h); __atomic_fetch_add(&looks, 1, __ATOMIC_RELAXED); if (room != 0 && room != 1) return;
    int n = __atomic_load_n(&kept, __ATOMIC_ACQUIRE); if (n > KEEP) n = KEEP;
    scene s = *(const scene *)((const u8 *)h - 32); s.t = 0; s.face = from[0x104]; s.clip = *(const float *)(from + 0x108); s.portrait = s.more[0] = s.more[1] = 0;
    for (int i = 0; i < n; i++) if (__atomic_load_n(&full[i], __ATOMIC_ACQUIRE) && L[i].room == room && like524(&L[i].s, &s, room) > 30) return;
    if (n >= KEEP || (n = __atomic_fetch_add(&kept, 1, __ATOMIC_ACQ_REL)) >= KEEP) return;
    L[n].room = room; L[n].s = s; __atomic_store_n(&full[n], 1, __ATOMIC_RELEASE);
}
__asm__(".text\n\t.p2align 2\n\t.hidden gate524\n\t.globl gate524\ngate524:\tmov x4, x29\n\tmov x5, x22\n\tb note524\n"); extern OWN void gate524(void);

static int set(u64 base) {
    for (int i = 0; IS[i][0]; i++) if (*(const u32 *)(base + IS[i][0]) != IS[i][1]) return -1 - i;
    if (*(const u32 *)(base + SITE) != BL(SITE, CUT)) return -39;
    u8 *o = ((u8 *(*)(void))(base + LIST))(); const scene *room = (const scene *)(base + DATA + 24 + SHORTS * 88L + 8);      /* GCam's own way to its list: makes it if nobody asked yet */
    if (!o || *(int *)(o + 0x18) != SHORTS || *(int *)(o + 0x48) != LONGS || *(u64 *)(o + 0x20) != base + DATA + 24 || *(const scene **)(o + 0x50) != room || *(int *)(o + 0x60) != PRINT || *(u64 *)(o + 0x30) != *(u64 *)(o + 0x38)) return -40;
    for (int i = 1; i < LONGS; i++) if (room[i].light < room[i - 1].light) return -41;
    long a = sys(222, 0, (LONGS + M) * 88L, 3, 0x22, -1, 0); if (a < 0 && a > -4096) return -42;
    for (int i = 0; i < M; i++) { const struct own *m = MINE_ + i; scene *s = own + i; asked[i] = m->asked; s->t = m->t; s->light = m->light; s->mean = 7; s->clip = m->clip; s->face = m->face; s->portrait = MINE; for (int j = 0; j < 28; j++) s->h[j] = m->h[j]; }
    mix526((scene *)a, room, LONGS, own, asked, M, 1); share = 100;
    if (sys(226, (long)((base + SITE) & ~0x3fffUL), 0x4000, 7, 0, 0, 0) || sys(226, (long)((base + FREE) & ~0x3fffUL), 0x4000, 7, 0, 0, 0)) { sys(215, a, (LONGS + M) * 88L, 0, 0, 0, 0); return -43; }
    cut524 = (cut *)(base + CUT); u64 w = base + FREE, g = (u64)gate524; word(w + 8, (u32)g); word(w + 12, (u32)(g >> 32)); word(w + 4, 0xd61f0200); word(w, 0x58000050);      /* ldr x16, #8; br x16; address */
    word(base + SITE, BL(SITE, FREE)); mixed = (scene *)a; was = room; list = o; lib = base; return 1;
}
/** the shutter was pressed. much: how much of what was taught, 100 all of it, 0: GCam's own list. -> 1 set now, 2 was set, less than 0: not the library we know, nothing changed */
JNI(int, on)(void *env, void *cls, u64 base, int much) {
    (void)env; (void)cls; if (!base) return -100; int r = 2; if (!lib) { r = set(base); if (r < 0) return r; }
    if (much < 0) much = 0; if (much > 100) much = 100; int yes = much > 0; if (yes && much != share) { mix526(mixed, was, LONGS, own, asked, M, much / 100.f); share = much; }
    if (yes && !in) { *(const scene *volatile *)(list + 0x50) = mixed; __atomic_store_n((int *)(list + 0x48), LONGS + M, __ATOMIC_RELEASE); in = 1; }
    if (!yes && in) { __atomic_store_n((int *)(list + 0x48), LONGS, __ATOMIC_SEQ_CST); *(const scene *volatile *)(list + 0x50) = was; in = 0; }
    looks = 0; for (int i = 0; i < KEEP; i++) full[i] = 0; __atomic_store_n(&kept, 0, __ATOMIC_RELEASE); return r;
}

static char *put(char *p, const char *s) { while (*s) *p++ = *s++; return p; }
static char *num(char *p, float v, int d) {
    if (v < 0) { *p++ = '-'; v = -v; } int k = d == 2 ? 100 : d == 1 ? 10 : 1; long n = v < 1e9f ? (long)(v * k + .5f) : 999999999, a = n / k; char t[24]; int i = 0; do { t[i++] = '0' + a % 10; a /= 10; } while (a); while (i) *p++ = t[--i];
    if (d) { *p++ = '.'; if (d == 2) *p++ = '0' + n % 100 / 10; *p++ = '0' + n % 10; } return p;
}
/** what GCam saw since the press, one measurement each: a line for the log. -> null: no more */
JNI(void *, say)(void *env, void *cls, int i) {
    (void)cls; if (!lib || i < 0 || i >= KEEP || !__atomic_load_n(&full[i], __ATOMIC_ACQUIRE)) return 0;
    const struct look *l = L + i; const scene *a = &l->s; char *p = text; static const char X[] = "0123456789abcdef";
    p = put(p, l->room ? "room: light " : "highlights: light "); p = num(p, a->light, 2); p = put(p, ", lights over it "); p = num(p, a->h[11] / 1024.f, 2); if (a->face) p = put(p, ", faces");
    if (l->room) {
        struct found o = find524(was, LONGS, a, 1), n = find524(mixed, LONGS + M, a, 1); p = put(p, "; GCam's list "); p = num(p, o.t, 0); p = put(p, ", taught "); p = num(p, n.t, 0); if (!in) p = put(p, " (off)"); else if (share < 100) { p = put(p, " ("); p = num(p, share, 0); p = put(p, " % of it)"); }
        p = put(p, "; alike "); p = num(p, o.best, 1); p = put(p, ", your photos "); p = num(p, n.own, 1); p = put(p, ", they count "); p = num(p, n.share * 100, 0); p = put(p, " %");
    } else { struct found o = find524((const scene *)(lib + DATA + 24), SHORTS, a, 0); p = put(p, "; GCam's list "); p = num(p, o.t, 0); p = put(p, "; alike "); p = num(p, o.best, 1); }
    p = put(p, "; numbers "); for (int k = 0; k < 88; k++) { u8 b = ((const u8 *)a)[k]; *p++ = X[b >> 4]; *p++ = X[b & 15]; } p = put(p, "; look "); p = num(p, i + 1, 0); p = put(p, " of "); p = num(p, looks, 0); *p = 0;
    return (*(void *(***)(void *, const char *))env)[167](env, text);                     /* NewStringUTF */
}
