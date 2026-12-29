/* X96_498: the 14 mm stripe fix of X96_289 (columns, then rows), the same result bit for bit, made for the phone's vector unit.
 * What it does is described in archive/rebuild/X96_282-290/X96_289 (local289.c is the plain version the test compares with): in tiles of 128 x 128 pixels the difference between the two
 * columns (rows) of every same-colour cell is measured, smoothed over the neighbouring tiles, and taken out by moving the same amount from one pixel to the other.
 * 289 went over the 100 MB frame four times, one pixel pair after the other, the row measurement even down the columns. Here: three times, 8 or 16 pairs at once, always along the rows:
 *   1 measure the columns   2 correct the columns and, a few rows behind, measure the rows   3 correct the rows
 * X96_499: the last group of a row was read 4 pixels past its end (and left out of the sums): in the last row that is behind the frame, and the app was closed for it. Now the end of the row is copied first.
 * No imports, no allocation, no globals (about 280 kB of stack). JNI: X96Str498.z(long addr, int w, int h, int rowStride) -> mask as 289: low 4 bits columns, high 4 bits rows; < 0 = refused. */
#include <arm_neon.h>
typedef unsigned short u16; typedef unsigned int u32; typedef unsigned long long u64;
enum { W = 8192, H = 6144, T = 128, Q = 32768, NX = W / T, NY = H / T };
#define IN static inline __attribute__((always_inline))
IN int ab(int a) { return a < 0 ? -a : a; }
IN int mn(int a, int b) { return a < b ? a : b; }
IN int mx(int a, int b) { return a > b ? a : b; }
typedef struct { int num, den, n; } Sum;                                                  /* one tile, one of the four cells: 1024 pairs at most, so no more than 31 million */

/* ---- measuring: 8 pairs a|b with the pairs l|l2 before and u|u2 after them (same colour, 4 pixels away); only lanes in ok count */
typedef struct { int32x4_t num, den; uint16x8_t n; } Acc;
IN uint16x8_t sees(uint16x8_t a, uint16x8_t b, uint16x8_t l, uint16x8_t l2, uint16x8_t u, uint16x8_t u2, int16x8_t *num, int16x8_t *s0) {
    uint16x8_t top = vmaxq_u16(vmaxq_u16(vmaxq_u16(a, b), vmaxq_u16(l, l2)), vmaxq_u16(u, u2)), ok = vcltq_u16(top, vdupq_n_u16(990));
    int16x8_t k = vdupq_n_s16(128), s = vsubq_s16(vreinterpretq_s16_u16(vaddq_u16(a, b)), k), ls = vsubq_s16(vreinterpretq_s16_u16(vaddq_u16(l, l2)), k), us = vsubq_s16(vreinterpretq_s16_u16(vaddq_u16(u, u2)), k);
    int16x8_t d = vreinterpretq_s16_u16(vsubq_u16(b, a)), g = vsubq_s16(us, ls), t = vaddq_s16(vqdmulhq_n_s16(s, 10923), vdupq_n_s16(24));   /* s / 3 + 24, exact for 0 .. 1960 */
    ok = vandq_u16(ok, vcgeq_s16(s, vdupq_n_s16(4))); ok = vandq_u16(ok, vcgezq_s16(vorrq_s16(ls, us)));
    ok = vandq_u16(ok, vcleq_s16(vabsq_s16(g), vaddq_s16(vshrq_n_s16(s, 1), vdupq_n_s16(24))));
    ok = vandq_u16(ok, vcleq_s16(vabsq_s16(vsubq_s16(vaddq_s16(ls, us), vshlq_n_s16(s, 1))), t)); ok = vandq_u16(ok, vcleq_s16(vabsq_s16(d), t));
    *num = vandq_s16(vsubq_s16(vshlq_n_s16(d, 4), g), vreinterpretq_s16_u16(ok)); *s0 = vandq_s16(s, vreinterpretq_s16_u16(ok)); return ok;       /* |16 d - g| <= 16 * 677 + 1003 fits */
}
IN void add(Acc *c, int16x8_t num, int16x8_t s, uint16x8_t ok) { c->num = vpadalq_s16(c->num, num); c->den = vpadalq_s16(c->den, s); c->n = vsubq_u16(c->n, ok); }
IN void flush(Acc *c, Sum *t) { t->num += vaddvq_s32(c->num); t->den += 16 * vaddvq_s32(c->den); t->n += (int)vaddlvq_u16(c->n); c->num = c->den = vdupq_n_s32(0); c->n = vdupq_n_u16(0); }

/* the columns of one tile; the first and the last tile of a row have one group less in every other line */
static void columns(const u16 *base, int ty, int tx, Sum *t) {
    Acc c[4]; for (int p = 0; p < 4; p++) { c[p].num = c[p].den = vdupq_n_s32(0); c[p].n = vdupq_n_u16(0); }
    static const u16 F[8] = {0, 65535, 65535, 65535, 65535, 65535, 65535, 65535}, L[8] = {65535, 65535, 65535, 65535, 65535, 65535, 65535, 0};
    for (int y = ty * T; y < (ty + 1) * T; y++) {
        int o = ((y >> 2) & 1) * 4, x = tx * T + o; const u16 *r = base + (u64)y * W; Acc *q = c + (y & 2);
        for (int j = 0; j < 2; j++, x += 64) {                                             /* 8 groups of 8 pixels: before | the pair, twice | after */
            u16 end[64]; const u16 *g8 = r + x; if (x + 64 > W) { int k = 0; for (; k < W - x; k++) end[k] = r[x + k]; for (; k < 64; k++) end[k] = 0; g8 = end; }           /* the frame ends here */
            uint16x8_t all = vdupq_n_u16(65535), bef0, bef1, bef2, bef3; uint16x8x4_t m = vld4q_u16(g8), n = vld4q_u16(g8 + 32);     /* every 4th pixel: the pairs (even lanes) and the ones after (odd) */
            if (tx == 0 && !o && !j) all = vld1q_u16(F); if (tx == NX - 1 && o && j) all = vld1q_u16(L);
#define EV(i) vuzp1q_u16(m.val[i], n.val[i])
#define OD(i) vuzp2q_u16(m.val[i], n.val[i])
            uint16x8_t a = EV(0), b = EV(1), a2 = EV(2), b2 = EV(3), u = OD(0), v = OD(1), u2 = OD(2), v2 = OD(3);
            if (x) { const u16 *z = r + x - 4; bef0 = vld1q_dup_u16(z); bef1 = vld1q_dup_u16(z + 1); bef2 = vld1q_dup_u16(z + 2); bef3 = vld1q_dup_u16(z + 3); } else bef0 = bef1 = bef2 = bef3 = vdupq_n_u16(0);
            uint16x8_t l = vextq_u16(bef0, u, 7), k = vextq_u16(bef1, v, 7), l2 = vextq_u16(bef2, u2, 7), k2 = vextq_u16(bef3, v2, 7); int16x8_t g, s;
            uint16x8_t ok = vandq_u16(sees(a, b, l, k, u, v, &g, &s), all); add(q, vandq_s16(g, vreinterpretq_s16_u16(all)), vandq_s16(s, vreinterpretq_s16_u16(all)), ok);
            ok = vandq_u16(sees(a2, b2, l2, k2, u2, v2, &g, &s), all); add(q + 1, vandq_s16(g, vreinterpretq_s16_u16(all)), vandq_s16(s, vreinterpretq_s16_u16(all)), ok);
        }
    }
    for (int p = 0; p < 4; p++) flush(c + p, t + p);
}

/* the rows, one line of cells (4 pixels high) at a time, all 64 tiles of the width; t[tile across][cell]. r = its first row; needs 4 rows before and after */
static void rows(const u16 *r, int m, Sum (*t)[4]) {
    static const u16 P[2][8] = {{65535, 65535, 0, 0, 65535, 65535, 0, 0}, {0, 0, 65535, 65535, 0, 0, 65535, 65535}}; uint16x8_t lo = vld1q_u16(P[0]), hi = vld1q_u16(P[1]);
    for (int tx = 0; tx < NX; tx++) for (int dx = 0; dx < 4; dx += 2) {
        Acc c, d; c.num = c.den = d.num = d.den = vdupq_n_s32(0); c.n = d.n = vdupq_n_u16(0); const u16 *q = r + (long long)dx * W + tx * T + (m & 1) * 4;          /* 4 of every 8 pixels are looked at */
#define FOUR(k) vcombine_u16(vld1_u16(q + (long long)(k) * W + x), vld1_u16(q + (long long)(k) * W + x + 8))
        for (int x = 0; x < T; x += 16) {
            int16x8_t g, s; uint16x8_t ok = sees(FOUR(0), FOUR(1), FOUR(-4), FOUR(-3), FOUR(4), FOUR(5), &g, &s);
            add(&c, vandq_s16(g, vreinterpretq_s16_u16(lo)), vandq_s16(s, vreinterpretq_s16_u16(lo)), vandq_u16(ok, lo)); add(&d, vandq_s16(g, vreinterpretq_s16_u16(hi)), vandq_s16(s, vreinterpretq_s16_u16(hi)), vandq_u16(ok, hi));
        }
        flush(&c, &t[tx][dx >> 1]); flush(&d, &t[tx][2 + (dx >> 1)]);
    }
}

/* measured sums -> what is taken out per tile. x goes along the correction (nx tiles, sx apart in s), y across it (ny, sy). out[y][x][cell]; -> mask of the cells with anything to do. As 289. */
static int settle(const Sum *s, int nx, int sx, int ny, int sy, short *out) {
    short f[NX * NY][4]; unsigned char c[NX * NY][4]; int valid = 0, mask = 0;
    for (int i = 0; i < nx * ny; i++) for (int p = 0; p < 4; p++) {
        const Sum *t = s + (i % nx * sx + i / nx * sy) * 4 + p; int ok = t->n >= 80 && t->den >= 24000, d = ok ? (int)((long long)t->num * Q / t->den) : 0; if (ab(d) > Q / 5) ok = 0;
        f[i][p] = (short)mn(mx(d, -Q / 12), Q / 12); c[i][p] = ok ? (unsigned char)mn(255, (int)(t->den / 2000)) : 0; valid += ok;
    }
    if (valid < 64) return 0;
    for (int y = 0; y < ny; y++) for (int x = 0; x < nx; x++) for (int p = 0; p < 4; p++) {
        int sum = 0, wt = 0;
        for (int j = mx(0, y - 1); j <= mn(ny - 1, y + 1); j++) for (int i = mx(0, x - 1); i <= mn(nx - 1, x + 1); i++) { int k = (i == x ? 2 : 1) * (j == y ? 2 : 1) * c[j * nx + i][p]; sum += k * f[j * nx + i][p]; wt += k; }
        int d = wt >= 20 ? sum / (wt + 12) : 0; if (ab(d) < 64) d = 0; out[(y * nx + x) * 4 + p] = (short)d; if (d) mask |= 1 << p;
    }
    return mask;
}

/* ---- correcting: 8 pairs a|b, d = what is taken out (32768 = all), seed = number of the pair in the frame */
IN int16x8_t between(int16x8_t v0, int16x8_t v1, int16x8_t f) {                                     /* (v0 * (128 - f) + v1 * f + 64) >> 7 */
    int16x8_t g = vsubq_s16(vdupq_n_s16(128), f); return vcombine_s16(vrshrn_n_s32(vmlal_s16(vmull_s16(vget_low_s16(v0), vget_low_s16(g)), vget_low_s16(v1), vget_low_s16(f)), 7), vrshrn_n_s32(vmlal_high_s16(vmull_high_s16(v0, g), v1, f), 7));
}
IN uint32x4_t mix(uint32x4_t x) { x = veorq_u32(x, vshrq_n_u32(x, 16)); x = vmulq_n_u32(x, 0x7feb352du); x = veorq_u32(x, vshrq_n_u32(x, 15)); return vmulq_n_u32(x, 0x846ca68bu); }
IN void move(uint16x8_t *a, uint16x8_t *b, int16x8_t d, uint32x4_t s0, uint32x4_t s1) {
    uint16x8_t A = *a, B = *b, k = vdupq_n_u16(64), top = vdupq_n_u16(1023), x = vmaxq_u16(A, B), n = vminq_u16(A, B), go = vandq_u16(vcgtq_u16(n, k), vcltq_u16(x, top));
    uint32x4_t h0 = mix(veorq_u32(s0, veorq_u32(vshll_n_u16(vget_low_u16(A), 12), vshlq_n_u32(vmovl_u16(vget_low_u16(B)), 22)))), h1 = mix(veorq_u32(s1, veorq_u32(vshll_high_n_u16(A, 12), vshlq_n_u32(vmovl_high_u16(B), 22))));
    uint16x8_t r0 = vreinterpretq_u16_u32(h0), r1 = vreinterpretq_u16_u32(h1), rnd = veorq_u16(vuzp1q_u16(r0, r1), vuzp2q_u16(r0, r1)), e = vreinterpretq_u16_s16(vabsq_s16(d)), s = vsubq_u16(vaddq_u16(A, B), vdupq_n_u16(128));
    uint32x4_t t0 = vaddw_u16(vmull_u16(vget_low_u16(e), vget_low_u16(s)), vget_low_u16(rnd)), t1 = vaddw_high_u16(vmull_high_u16(e, s), rnd);
    uint16x8_t t = vuzp2q_u16(vreinterpretq_u16_u32(t0), vreinterpretq_u16_u32(t1)), neg = vcltzq_s16(d);
    uint16x8_t up = vminq_u16(vsubq_u16(top, A), vsubq_u16(B, k)), dn = vminq_u16(vsubq_u16(A, k), vsubq_u16(top, B)); t = vandq_u16(vminq_u16(t, vbslq_u16(neg, dn, up)), go);        /* never past black or white */
    t = vsubq_u16(veorq_u16(t, neg), neg); *a = vaddq_u16(A, t); *b = vsubq_u16(B, t);
}

/* one row, its columns: d changes along the row between the tiles */
static void fix_columns(u16 *r, int y, const short *sm) {
    int yy = y - 64, iy = yy < 0 ? 0 : yy >> 7, fy = yy < 0 ? 0 : yy & 127, p = y & 2; if (iy >= NY - 1) { iy = NY - 1; fy = 0; } int jy = mn(iy + 1, NY - 1); short v[NX + 1][2]; int any = 0;
    for (int i = 0; i < NX; i++) for (int c = 0; c < 2; c++) any |= v[i][c] = (short)(((128 - fy) * sm[(iy * NX + i) * 4 + p + c] + fy * sm[(jy * NX + i) * 4 + p + c] + 64) >> 7);
    if (!any) return; v[NX][0] = v[NX - 1][0]; v[NX][1] = v[NX - 1][1];
    static const u32 O[4] = {0, 2, 4, 6}; static const short F[8] = {0, 0, 4, 4, 8, 8, 12, 12}; uint32x4_t s0 = vaddq_u32(vdupq_n_u32((u32)y * W), vld1q_u32(O)), s1 = vaddq_u32(s0, vdupq_n_u32(8)), n = vdupq_n_u32(16); int16x8_t f0 = vld1q_s16(F);
    for (int x = 0; x < W;) {
        int xx = x - 64, i = xx < 0 ? 0 : xx >> 7, f = xx < 0 ? 0 : xx & 127, e = xx < 0 ? 64 : mn(W, x + 128 - f), flat = xx < 0 || i >= NX - 1;                    /* up to the next centre of a tile */
        int16x8_t v0 = vreinterpretq_s16_s32(vdupq_n_s32((int)((u16)v[i][0] | (u32)(u16)v[i][1] << 16))), v1 = vreinterpretq_s16_s32(vdupq_n_s32((int)((u16)v[i + 1][0] | (u32)(u16)v[i + 1][1] << 16))), w = flat ? vdupq_n_s16(0) : f0;
        for (; x < e; x += 16, s0 = vaddq_u32(s0, n), s1 = vaddq_u32(s1, n), w = flat ? w : vaddq_s16(w, vdupq_n_s16(16))) { uint16x8x2_t q = vld2q_u16(r + x); move(&q.val[0], &q.val[1], between(v0, v1, w), s0, s1); vst2q_u16(r + x, q); }
    }
}

/* two rows of a cell, k = the upper one: d changes down the frame between the tiles; v0, v1 = what the tiles above and below say along the row */
static void fix_rows(u16 *r, int k, const short *v0, const short *v1, int f) {
    static const u32 O[4] = {0, H, 2 * H, 3 * H}; uint32x4_t s0 = vaddq_u32(vdupq_n_u32((u32)k), vld1q_u32(O)), s1 = vaddq_u32(s0, vdupq_n_u32(4 * H)), n = vdupq_n_u32(8 * H); int16x8_t w = vdupq_n_s16((short)f);     /* 289 counts the pairs down the columns */
    for (int x = 0; x < W; x += 8, s0 = vaddq_u32(s0, n), s1 = vaddq_u32(s1, n)) { uint16x8_t a = vld1q_u16(r + x), b = vld1q_u16(r + W + x); move(&a, &b, between(vld1q_s16(v0 + x), vld1q_s16(v1 + x), w), s0, s1); vst1q_u16(r + x, a); vst1q_u16(r + W + x, b); }
}
/* what the row of tiles i says for every pixel along the row, upper (c 0) or lower (1) pair of the cells */
static void along(const short *sm, int i, int c, short *v) {
    for (int x = 0; x < W; x++) { int xx = x - 64, t = xx < 0 ? 0 : xx >> 7, f = xx < 0 ? 0 : xx & 127; if (t >= NX - 1) { t = NX - 1; f = 0; } int u = mn(t + 1, NX - 1), p = (x & 2) + c; v[x] = (short)(((128 - f) * sm[(t * NY + i) * 4 + p] + f * sm[(u * NY + i) * 4 + p] + 64) >> 7); }
}

static void clear(Sum *s, int n) { for (int i = 0; i < n; i++) s[i].num = s[i].den = s[i].n = 0; }

int str498(u16 *base, int w, int h, int rs) {
    if (!base || w != W || h != H || rs != 2 * W) return -1;
    Sum s[NY * NX][4]; short sm[NX * NY * 4]; int m0, m1;
    clear(s[0], NY * NX * 4);
    for (int ty = 0; ty < NY; ty++) for (int tx = 0; tx < NX; tx++) columns(base, ty, tx, s[ty * NX + tx]);
    m0 = settle(s[0], NX, 1, NY, NX, sm);
    clear(s[0], NY * NX * 4);                                                                   /* now per tile down, tile across */
    for (int y = 0; y < H; y += 4) {
        if (m0) for (int i = 0; i < 4; i++) fix_columns(base + (u64)(y + i) * W, y + i, sm);
        int g = y / 4 - 1; if (g >= 1) rows(base + (u64)g * 4 * W, g, (Sum (*)[4])s[g * 4 / T * NX]);        /* the line of cells before: its neighbours above and below are corrected now */
    }
    m1 = settle(s[0], NY, NX, NX, 1, sm);
    if (m1) {
        short v[2][2][W]; int have = -1;                                                                    /* [this or the next row of tiles][upper, lower pair] */
        for (int k = 0; k < H; k += 2) {
            int kk = k & ~3, c = (k >> 1) & 1, xx = kk - 64, i = xx < 0 ? 0 : xx >> 7, f = xx < 0 ? 0 : xx & 127; if (i >= NY - 1) { i = NY - 1; f = 0; }
            if (i != have) { for (int e = 0; e < 2; e++) { along(sm, i, e, v[0][e]); along(sm, mn(i + 1, NY - 1), e, v[1][e]); } have = i; }
            fix_rows(base + (u64)k * W, k, v[0][c], v[1][c], f);
        }
    }
    return m0 | m1 << 4;
}
__attribute__((visibility("default"))) int Java_X96Str498_z(void *env, void *cls, long long a, int w, int h, int rs) { (void)env; (void)cls; return str498((u16 *)(__UINTPTR_TYPE__)a, w, h, rs); }
