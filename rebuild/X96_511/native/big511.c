/* X96_511 (own code): one step on GCam's finished picture of 200 MP, fine511.h. No libc, no imports. The frame round it is that of fin507.c (X96_507), which stays as it is for 50 MP. Class X96Big511 */
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned u32; typedef long long i64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Big511_##n
#define TW 512                                                                 /* a tile */
#define TH 96
#define M 16                                                                   /* what the filters need round it: 1 + 3 + 6 + 4 */
#define SW (TW + 2 * M)
#define SH (TH + 2 * M)
#define LW (16384 + 2 * M)                                                     /* a row of brightness with its margins */
#define BANDS 8                                                                /* of brightness, 32 levels each */
#define BINS 96
typedef float plane[SH][SW];
typedef struct { u16 y[SH][LW]; plane g, a, b, c, d, t; } half_t;              /* strip of brightness (256ths); the tile: brightness, three times smoothed, activity, a helper */
typedef struct { half_t half[2]; u16 keep[2 * M][LW]; } room_t;

static struct { u8 *p; int w, h, ys, mid, lens; room_t *room; float t, gate[BANDS + 1]; int noise, sharp, seen[2]; } F;
static u32 grain[2][BANDS][BINS], edge[2][2 * BINS];

static inline int cl(int x, int n) { return x < 0 ? 0 : x >= n ? n - 1 : x; }
static inline float fmin_(float a, float b) { return a < b ? a : b; }
static inline float fmax_(float a, float b) { return a > b ? a : b; }

#include "fine511.h"

/** a direct buffer of the caller: its address, or 0 when it is too small (GetDirectBufferAddress and ...Capacity) */
static void *direct(void *env, void *room, i64 n) { if (!room) return 0; void **t = *(void ***)env, *b = ((void *(*)(void *, void *))t[230])(env, room); return b && ((i64 (*)(void *, void *))t[231])(env, room) >= n ? b : 0; }

/** a new picture: q first pixel; steps to the next pixel, row and colour; lens: 0 the 35, 1 the 85 mm; room for the work. -> 0 known, the steps can follow; 1 not known; 2 not enough room */
JNI(int, start)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs, int lens, void *room) {
    (void)cls; F.p = 0; if (!q || w < 1024 || h < 1024 || w > 16384 || h > 16384 || xs != 3 || cs != 1 || ys < 3 * w || ys > 65536 || (lens != 0 && lens != 1)) return 1;
    if (!(F.room = direct(env, room, sizeof(room_t)))) return 2;
    F.w = w; F.h = h; F.ys = ys; F.mid = h / 2; F.lens = lens; F.t = 0; F.noise = F.sharp = F.seen[0] = F.seen[1] = 0;
    for (int s = 0; s < 2; s++) { for (int i = 0; i < 2 * BINS; i++) edge[s][i] = 0; for (int b = 0; b < BANDS; b++) for (int i = 0; i < BINS; i++) grain[s][b][i] = 0; }
    F.p = (u8 *)q; return 0;
}
/** 0 look, 2 work: both halves, at the same time if you like; 1 decide: once, between look and work; anything else: done with this picture */
JNI(int, step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; half &= 1; if (!F.p) return 0;
    if (k == 0) { look(half); return F.seen[half]; }
    if (k == 1) return decide();
    if (k == 2) return work(half);
    F.p = 0; F.room = 0; return 0;
}
/** for the log: 0 grain (100ths of a level), 1 how sharp the photo was already; 3 bytes of room */
JNI(int, said)(void *env, void *cls, int i) { (void)env; (void)cls; return i == 0 ? F.noise : i == 1 ? F.sharp : (int)sizeof(room_t); }
