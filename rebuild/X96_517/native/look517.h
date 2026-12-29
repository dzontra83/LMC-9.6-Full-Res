/* X96_517: look516.h, for GR3's frames too: packed, 10 bits, four pixels in five bytes (the upper 8 bits of each, then the lower 2 of all four). The same pixels give the same numbers to the last bit; for 16 bits
 * nothing is different. SR's frames (vivo has put the colours in order) need nothing new: a cell of 4 x 4 pixels holds every colour as often in both patterns. */
/* X96_516: how much fine detail a quad raw frame of 16 bits holds, also in little light. GCam's own number is the mean over the whole picture less the noise it was TOLD; for GR1 that noise is raised on purpose (for the
 * merge, 345), so in dim rooms less than nothing was left and no frame was ever found blurred. Here:
 *  - cells of 4 x 4 pixels, every colour of the pattern in them (a sixteenth of a pixel's noise power); the second difference of neighbours, along the rows and along the columns apart: a hand moves in one direction
 *  - tiles of 32 x 32 cells, every other one, like a chess board; the fifth of them with the most detail counts, in every frame its own, so that it does not matter how the frames are shifted against each other
 *  - the noise is taken from the frame itself: the calmest tenth of its tiles
 *  - all frames of a burst have the same light, so the lowest noise found in them counts for all: where everything is texture (grass), a blurred frame has calmer "calm" tiles, and that must not hide the blur
 * Reads only. test/sim516.py: why these numbers */
#ifndef LOOK517
#define LOOK517
typedef unsigned short u16; typedef unsigned long four; typedef unsigned int __attribute__((aligned(1))) tops;
enum { CELL = 4, SIDE = 32, TILE = CELL * SIDE, MOST = 2048, EDGE = 32 };
static void shell516(float *v, int n) { for (int g = n / 2; g > 0; g /= 2) for (int i = g; i < n; i++) { float x = v[i]; int j = i; while (j >= g && v[j - g] > x) { v[j] = v[j - g]; j -= g; } v[j] = x; } }
static float root516(float x) { float r = x > 1 ? x : 1; for (int i = 0; i < 24 && r * r > x * 1.0001f; i++) r = .5f * (r + x / r); return r; }                                   /* square root, no library here */
/** the sum of 4 x 4 packed pixels, p: the first of their five bytes, stride in bytes */
static inline int cell517(const unsigned char *p, long stride) {
    unsigned top = 0, low = 0;
    for (int k = 0; k < CELL; k++, p += stride) { unsigned w = *(const tops *)p, b = p[4]; b = (b & 0x33) + (b >> 2 & 0x33); top += (w & 0xff00ff) + (w >> 8 & 0xff00ff); low += (b & 15) + (b >> 4); }
    return (int)(4 * ((top & 0xffff) + (top >> 16)) + low);
}
/** p: first pixel, packed or 16 bits, stride in bytes, the part x0 .. x1, y0 .. y1; black, white of the sensor. -> top, calm: the busy and the calm tiles, [0] along the rows, [1] along the columns. 1: done, 0: can't tell from this frame */
static __attribute__((noinline)) int look517(const void *p, int packed, long stride, int x0, int x1, int y0, int y1, int black, int white, float *top_, float *calm) {
    float g[2][MOST]; int n = 0, full = white * 16 / 10 * 9; u16 c[SIDE][SIDE];
    if (white > 4095 || black < 0 || white <= black) return 0;
    x0 = (x0 + EDGE + 7) & -8; y0 = (y0 + EDGE + 7) & -8; x1 -= EDGE; y1 -= EDGE;
    for (int y = y0, row = 0; y + TILE <= y1; y += TILE, row++) for (int x = x0 + (row & 1) * TILE; x + TILE <= x1; x += 2 * TILE) {
        long sum = 0, a = 0, b = 0; int top = 0; if (n >= MOST) return 0;
        for (int j = 0; j < SIDE; j++) {
            const unsigned char *q = (const unsigned char *)p + (y + CELL * j) * stride + (packed ? x / 4 * 5 : 2 * x);
            for (int i = 0; i < SIDE; i++, q += packed ? 5 : 2 * CELL) {                                /* four pixels in a word; 16 x 4095 still fits into 16 bits */
                int m; if (packed) m = cell517(q, stride); else { four s = *(const four *)q + *(const four *)(q + stride) + *(const four *)(q + 2 * stride) + *(const four *)(q + 3 * stride); m = (int)((s * 0x0001000100010001UL) >> 48); }
                c[j][i] = (u16)m; sum += m; if (m > top) top = m;
            }
        }
        if (top > full) continue;                                                                       /* a lamp: near white nothing can be measured */
        for (int j = 1; j < SIDE - 1; j++) for (int i = 1; i < SIDE - 1; i++) { long m = 2 * c[j][i], d = m - c[j][i - 1] - c[j][i + 1], e = m - c[j - 1][i] - c[j + 1][i]; a += d * d; b += e * e; }
        float light = (float)sum / (SIDE * SIDE * 16) - (float)black; if (light < 0) light = 0;
        light += 8; g[0][n] = (float)a / light; g[1][n] = (float)b / light; n++;                       /* noise grows with the light; 8: what is left of it in the dark */
    }
    if (n < 100) return 0;
    for (int d = 0; d < 2; d++) {
        float *v = g[d], s = 0; int k = n / 5; shell516(v, n); calm[d] = v[n / 10]; if (!(calm[d] > 0)) return 0;
        for (int i = n - k; i < n; i++) s += root516(v[i]);
        s /= (float)k; top_[d] = s * s;
    }
    return 1;
}

/** Which of n frames are blurred. top, calm: as above; base: the reference frame, -1 if it is not among them. share[i]: what a frame has of the detail of a good one, in the direction in which it has least; the good one is
 *  the reference frame or the middle one of all, whichever is better. seen: detail of the good one, in parts of the noise. -> 1, or 0 when that is too little in both directions to tell (a wall) */
static __attribute__((noinline)) int share516(float (*top)[2], float (*calm)[2], int n, int base, float *share, float *seen) {
    float v[64]; int can = 0; *seen = 0; for (int i = 0; i < n; i++) share[i] = 9;
    for (int d = 0; d < 2; d++) {
        for (int i = 0; i < n; i++) v[i] = calm[i][d];
        shell516(v, n); float noise = v[n / 8];
        for (int i = 0; i < n; i++) v[i] = top[i][d];
        shell516(v, n); float good = v[n / 2]; if (base >= 0 && top[base][d] > good) good = top[base][d];
        good = good / noise - 1; if (good > *seen) *seen = good; if (!(good > .5f)) continue; can = 1;
        for (int i = 0; i < n; i++) { float s = (top[i][d] / noise - 1) / good; if (s < share[i]) share[i] = s; }
    }
    return can;
}
#endif
