/* X96_528: fin523.c, and the detail step can be told to do less (F.less): 85 mm in a room under lamps, where it made threads and hair hard. Without that it is the step of 507, bit for bit. */
/* X96_507 (own code): three steps on GCam's finished picture. No libc, no imports. X96_523: the cloud step leaves the glow of the sun warm; the rest letter by letter as it was.
 *  fine507.h: the blur of the lens taken back out (85 and 14 mm, 50 MP). cloud507.h: bright clouds fade to white (outdoors by day). Both class X96Fine507.
 *  map507.h: the UHDR glow map of a 14 mm photo gets the lens correction that the picture has had. Class X96Map507. */
typedef unsigned char u8; typedef unsigned short u16; typedef unsigned u32; typedef long long i64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_##n
#define TW 512                                                                 /* a tile */
#define TH 96
#define M 16                                                                   /* what the filters need round it: 1 + 3 + 6 + 4 */
#define SW (TW + 2 * M)
#define SH (TH + 2 * M)
#define LW (8192 + 2 * M)                                                      /* a row of brightness with its margins */
#define BANDS 8                                                                /* of brightness, 32 levels each */
#define BINS 96
typedef float plane[SH][SW];
typedef struct { u16 y[SH][LW]; plane g, a, b, c, d, t; } half_t;              /* strip of brightness (256ths); the tile: brightness, three times smoothed, activity, a helper */
typedef struct { half_t half[2]; u16 keep[2 * M][LW]; } room_t;

static struct { u8 *p; int w, h, ys, mid, lens, what; room_t *room; float t, less, gate[BANDS + 1]; int noise, sharp, seen[2]; float sky, sun, sr; int sx, sy; } F;
static u32 grain[2][BANDS][BINS], edge[2][2 * BINS];

static inline int cl(int x, int n) { return x < 0 ? 0 : x >= n ? n - 1 : x; }
static inline float fmin_(float a, float b) { return a < b ? a : b; }
static inline float fmax_(float a, float b) { return a > b ? a : b; }

#include "../../X96_523/native/cloud523.h"
#include "../../X96_523/native/fine507.h"
#include "../../X96_523/native/map507.h"

/** a direct buffer of the caller: its address, or 0 when it is too small (GetDirectBufferAddress and ...Capacity) */
static void *direct(void *env, void *room, i64 n) { if (!room) return 0; void **t = *(void ***)env, *b = ((void *(*)(void *, void *))t[230])(env, room); return b && ((i64 (*)(void *, void *))t[231])(env, room) >= n ? b : 0; }

/** a new picture: q first pixel; steps to the next pixel, row and colour; lens: 0 the 14, 1 the 85 mm, -1 no detail step, and from bit 8 on how much less of it, 0 to 100; sky: how much of the cloud step, 0 to 100, and from bit 8 on the sun: its place in 255ths of width and height, how much of one it is, 0 to 127; room for the detail step. -> 0 known, the steps can follow; 1 not known; 2 not enough room */
JNI(int, X96Fine507_start)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs, int lens, int sky, void *room) {
    (void)cls; F.p = 0; const int s_ = sky > 0 ? sky >> 8 : 0; if (s_) sky &= 255; const int l_ = lens > 0 ? lens >> 8 : 0; if (l_) lens &= 255; if (!q || l_ > 100 || w < 64 || h < 64 || w > 16384 || h > 16384 || xs != 3 || cs != 1 || ys < 3 * w || ys > 65536 || lens < -1 || lens > 1 || sky < 0 || sky > 100 || (lens < 0 && !sky)) return 1;
    const int what = (lens >= 0) | (sky > 0) << 1; if (what & 1) { if (w > 8192 || h < 1024 || w < 1024) return 1; if (!(F.room = direct(env, room, sizeof(room_t)))) return 2; }
    F.w = w; F.h = h; F.ys = ys; F.mid = h / 2; F.lens = lens; F.less = 1 - .01f * l_; F.what = what; F.sky = .01f * sky; F.sx = (s_ & 255) * w / 255; F.sy = (s_ >> 8 & 255) * h / 255; F.sun = (float)(s_ >> 16) * (1 / 127.f); F.sr = 9.f / ((float)w * w); F.t = 0; F.noise = F.sharp = F.seen[0] = F.seen[1] = 0; for (int s = 0; s < 2; s++) { for (int i = 0; i < 2 * BINS; i++) edge[s][i] = 0; for (int b = 0; b < BANDS; b++) for (int i = 0; i < BINS; i++) grain[s][b][i] = 0; }
    F.p = (u8 *)q; return 0;
}
/** 0 look, 2 work, 3 only the clouds: both halves, at the same time if you like; 1 decide: once, between look and work; anything else: done with this picture */
JNI(int, X96Fine507_step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; half &= 1; if (!F.p) return 0;
    if (k == 0 && (F.what & 1)) { look(half); return F.seen[half]; }
    if (k == 1 && (F.what & 1)) { int n = decide(); if (F.less < 1) { F.t *= F.less; n = F.t < .05f ? 0 : (int)(1000 * F.t); } F.seen[0] = F.seen[1] = 0; return n; }
    if (k == 2 && (F.what & 1)) return work(half);
    if (k == 3 && (F.what & 2)) return F.seen[half] = sky(half ? F.mid : 0, half ? F.h : F.mid, 0, F.w);
    if (k > 3) { F.p = 0; F.room = 0; } return 0;
}
/** for the log: 0 grain (100ths of a level), 1 how sharp the photo was already, 2 pixels of clouds, 3 bytes of room */
JNI(int, X96Fine507_said)(void *env, void *cls, int i) { (void)env; (void)cls; return i == 0 ? F.noise : i == 1 ? F.sharp : i == 2 ? F.seen[0] + F.seen[1] : (int)sizeof(room_t); }
/** the glow map: q first byte, w x h, steps to the next pixel, row and colour, colours (1 or 3); W x H: the picture it belongs to, corrected already; room: w * h * colours bytes. -> places moved, < 0 not known */
JNI(int, X96Map507_warp)(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs, int colours, int W, int H, void *room) {
    (void)cls; if (!q || w < 64 || h < 64 || w > 8192 || h > 8192 || (colours != 1 && colours != 3) || xs < colours || xs > 4 || cs != 1 || ys < w * xs || ys > 65536) return -1;
    u8 *b = direct(env, room, (i64)w * h * colours); return b ? glow((u8 *)q, w, h, xs, ys, colours, W, H, b) : -2;
}
