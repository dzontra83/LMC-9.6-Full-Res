/* X96_496 (own code): the highlight stretch of the finished picture (final RGB of GCam, X96_122) with a soft end.
 * Until 495: up to the brightest 0.1 % (p, 0 to 255) a curve that lifts bright areas, and the same slope went on above p: every grey from about 228 on became 255, a warm lamp's red already from 238
 * while its green went on rising (yellow, then white). libtbin's rgb_run did it; since 496 it leaves this step out when bit 9 of the strength is set (patch496.py) and only tells p.
 * Now: up to p the same curve, to the last digit. Above p one smooth piece that starts with the curve's slope and meets 255 only at 255.
 * One factor per pixel, the smaller of "curve for its brightness" and "curve for its strongest colour": no colour runs over the top, so the colour stays as GCam made it, and brighter stays brighter. */
#include <arm_neon.h>
typedef unsigned char u8; typedef unsigned short u16; typedef long i64;
#define END .3                                                                                      /* slope at the very top: keeps 246 to 252 apart, where GCam puts what is inside a lamp */

/** e[v]: how much brighter level v gets, in 65536ths of itself. -> where p goes */
static int curve(int p, u16 *e) {
    const int K = 128, W = 48, T = 245;
    double g = (double)(T - p) / (double)(p - K - W / 2); if (g > 0.35) g = 0.35;                   /* p = 152: infinity, so 0.35 */
    double at = p; int to = p;
    for (int v = 0; v < 256; ++v) {
        double f = v;
        if (v <= p) {
            if (v > K + W) f = v + g * (W / 2.0 + (v - K - W)); else if (v > K) f = v + g * (double)(v - K) * (v - K) / (2.0 * W);
            e[v] = v ? (u16)(((int)(f * 256.0 / v + 0.5) - 256) << 8) : 0;                           /* in 256ths, as rgb_run has it */
            if (v == p) { at = f; to = (int)(f + 0.5); }
        } else {
            double n = 255 - p, h = 255 - at, m = 3 * h / n, a = 1 + g * (p >= K + W ? 1.0 : (double)(p - K) / W), b = END, x = (v - p) / n;
            if (a > m) a = m; if (b > m) b = m;                                                      /* slopes up to three times the mean one: never falls */
            f = ((2 * x - 3) * x * x + 1) * at + ((x - 2) * x + 1) * x * n * a + (3 - 2 * x) * x * x * 255 + (x - 1) * x * x * n * b;
            e[v] = f > v ? (u16)((f / v - 1) * 65536 + 0.5) : 0;
        }
    }
    return to;
}

struct look { uint8x16x4_t lo[2], hi[2]; };
/** e for 16 levels at once; nothing under 128 is ever changed */
static inline uint16x8x2_t find(const struct look *t, uint8x16_t v) {
    uint8x16_t i = vsubq_u8(v, vdupq_n_u8(128)), j = vsubq_u8(v, vdupq_n_u8(192)); uint16x8x2_t r;
    uint8x16_t l = vqtbx4q_u8(vqtbl4q_u8(t->lo[0], i), t->lo[1], j), h = vqtbx4q_u8(vqtbl4q_u8(t->hi[0], i), t->hi[1], j);
    r.val[0] = vreinterpretq_u16_u8(vzip1q_u8(l, h)); r.val[1] = vreinterpretq_u16_u8(vzip2q_u8(l, h)); return r;
}
static inline uint8x16_t more(uint8x16_t c, uint16x8x2_t e) {
    uint16x8_t a = vmovl_u8(vget_low_u8(c)), b = vmovl_high_u8(c);
    a = vaddq_u16(a, vrshrn_high_n_u32(vrshrn_n_u32(vmull_u16(vget_low_u16(a), vget_low_u16(e.val[0])), 16), vmull_high_u16(a, e.val[0]), 16));
    b = vaddq_u16(b, vrshrn_high_n_u32(vrshrn_n_u32(vmull_u16(vget_low_u16(b), vget_low_u16(e.val[1])), 16), vmull_high_u16(b, e.val[1]), 16));
    return vqmovn_high_u16(vqmovn_u16(a), b);
}
static inline uint8x16_t luma(uint8x16x3_t c) {                                                     /* (77 R + 150 G + 29 B + 128) >> 8 */
    uint16x8_t a = vmull_u8(vget_low_u8(c.val[0]), vdup_n_u8(77)), b = vmull_high_u8(c.val[0], vdupq_n_u8(77));
    a = vmlal_u8(a, vget_low_u8(c.val[1]), vdup_n_u8(150)); b = vmlal_high_u8(b, c.val[1], vdupq_n_u8(150));
    a = vmlal_u8(a, vget_low_u8(c.val[2]), vdup_n_u8(29)); b = vmlal_high_u8(b, c.val[2], vdupq_n_u8(29)); return vrshrn_high_n_u16(vrshrn_n_u16(a, 8), b, 8);
}

/** q: first pixel; xs, ys, cs: steps to the next pixel, row, colour; p: level of the brightest 0.1 %. -> where p goes; -1: nothing done */
static int top(u8 *q, int w, int h, int xs, int ys, int cs, int p) {
    u16 e[256]; struct look t;
    if (!q || w < 32 || h < 32 || w > 32768 || h > 32768 || cs < 1 || p < 152 || p > 239) return -1;
    if (cs == 1 ? xs < 3 : xs != 1) return -1;                                                      /* colours side by side, or one plane after the other */
    if ((i64)ys < (i64)w * xs) return -1;
    int to = curve(p, e); u8 b[4][64];
    for (int i = 0; i < 128; ++i) { b[i >> 6][i & 63] = (u8)e[128 + i]; b[2 + (i >> 6)][i & 63] = (u8)(e[128 + i] >> 8); }
    for (int i = 0; i < 2; ++i) for (int k = 0; k < 4; ++k) { t.lo[i].val[k] = vld1q_u8(b[i] + 16 * k); t.hi[i].val[k] = vld1q_u8(b[2 + i] + 16 * k); }
    for (int y = 0; y < h; ++y) {
        u8 *r = q + (i64)y * ys; int x = 0;
        if (xs == 3 && cs == 1) for (; x + 16 <= w; x += 16, r += 48) {
            uint8x16x3_t c = vld3q_u8(r); uint8x16_t m = vmaxq_u8(vmaxq_u8(c.val[0], c.val[1]), c.val[2]);
            if (vmaxvq_u8(m) <= 128) continue;                                                      /* nothing bright here */
            uint16x8x2_t a = find(&t, luma(c)), s = find(&t, m); a.val[0] = vminq_u16(a.val[0], s.val[0]); a.val[1] = vminq_u16(a.val[1], s.val[1]);
            for (int k = 0; k < 3; ++k) c.val[k] = more(c.val[k], a);
            vst3q_u8(r, c);
        }
        for (; x < w; ++x, r += xs) {
            int R = r[0], G = r[cs], B = r[2 * cs], m = R > G ? R : G, g = e[(77 * R + 150 * G + 29 * B + 128) >> 8]; if (B > m) m = B;
            if (e[m] < g) g = e[m]; if (!g) continue;
            r[0] = (u8)(R + ((R * g + 32768) >> 16)); r[cs] = (u8)(G + ((G * g + 32768) >> 16)); r[2 * cs] = (u8)(B + ((B * g + 32768) >> 16));
        }
    }
    return to;
}

__attribute__((visibility("default"))) int Java_X96Soft496_top(void *env, void *cls, i64 q, int w, int h, int xs, int ys, int cs, int p) { (void)env; (void)cls; return top((u8 *)q, w, h, xs, ys, cs, p); }
