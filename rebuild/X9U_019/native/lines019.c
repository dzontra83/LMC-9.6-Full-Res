/* X9U_019 (own code): takes the fine lines of 2 pixels out of the finished 50 MP picture (14 and 230 mm of the OPPO Find X9 Ultra).
 * Under one micro lens sit four pixels, and at the edge of the picture they do not all get the same light: every second row and every second column is up to 1.5 % brighter. Smooth over the picture, other sign on the other side.
 *  1. measure: in fields of 256 x 256 pixels, per colour: how much rows, columns and the checker of both differ from their neighbours. Edges count no more than calm places. A quarter of the rows is enough.
 *  2. calm:    the middle one of the 3 x 3 fields round each, so that a real pattern of 2 pixels in one place (a fence, a screen) stays.
 *  3. apply:   that much off every pixel, smooth from field to field; the parts of a level as noise, so that no new steps come up.
 * A picture without such lines stays as it is. */
typedef unsigned char u8; typedef short s16; typedef unsigned short u16; typedef unsigned u32; typedef int s32; typedef long long i64;
#ifdef __aarch64__
#include <arm_neon.h>
#endif
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Lines019_##n
#define F 256
#define G 33
#define TW 512
#define TH 16
#define MOST .03f
#define LEAST .0004f                                                                                /* 0.04 %: a tenth of a level in a bright sky */
static struct { u8 *p; int w, h, xs, ys, cs, fw, fh, lit; } J;
static float M[3][3][G][G], N[3][3][G][G]; static u8 noise[TH][TW + 16];                             /* [rows, columns, checker][colour][field]; 128ths of a level */

/** three rows round y of one colour: a = the row, b = (1 2 1) x (1 2 1), 16 x the size, ends left out */
static inline void line(const u8 *q, int n, int c, u16 *restrict a, u16 *restrict b) {
    const int xs = J.xs, ys = J.ys; u16 v[F + 2]; const u8 *p = q + c * J.cs;
#ifdef __aarch64__
    if (xs == 3) for (int x = 0; x < n + 2; x++) v[x] = (u16)(p[3 * x - ys] + 2 * p[3 * x] + p[3 * x + ys]); else
#endif
    for (int x = 0; x < n + 2; x++) v[x] = (u16)(p[(i64)x * xs - ys] + 2 * p[(i64)x * xs] + p[(i64)x * xs + ys]);
    for (int x = 0; x < n; x++) { a[x] = (u16)(16 * p[(i64)(x + 1) * xs]); b[x] = (u16)(v[x] + 2 * v[x + 1] + v[x + 2]); }
}

static void field(int fx, int fy) {
    const int x0 = fx * F ? fx * F : 2, y0 = fy * F, x1 = (fx + 1) * F < J.w - 1 ? (fx + 1) * F : (J.w - 1) & ~1, n = x1 - x0; i64 s[3][3] = {{0}}, all[3] = {0};
    for (int k = 0; k < F / 8; k++) for (int j = 0; j < 2; j++) {
        const int y = y0 + 8 * k + 2 * (k & 3) + j; if (y < 1 || y >= J.h - 1) continue;
        for (int c = 0; c < 3; c++) {
            u16 a[F], b[F]; line(J.p + (i64)y * J.ys + (i64)(x0 - 1) * J.xs, n, c, a, b); s32 e = 0, o = 0; u32 m = 0;
            for (int x = 0; x < n; x += 2) {
                s32 d = a[x] - b[x], f = a[x + 1] - b[x + 1], l = (b[x] * 13) >> 8, r = (b[x + 1] * 13) >> 8;
                m += (d <= l && d >= -l ? b[x] : 0) + (f <= r && f >= -r ? b[x + 1] : 0);
                e += d > l ? l : d < -l ? -l : d; o += f > r ? r : f < -r ? -r : f;
            }
            const int t = y & 1 ? -1 : 1; s[0][c] += t * (e + o); s[1][c] += e - o; s[2][c] += t * (e - o); all[c] += m;
        }
    }
    const float full = (float)n * (F / 4) * 16;                                                      /* x mean = sum when every pixel counts */
    for (int c = 0; c < 3; c++) for (int r = 0; r < 3; r++) { const int g = all[c] < full * 12 ? 1 : c; M[r][c][fy][fx] = all[g] > full * 3 ? (float)s[r][g] / (float)all[g] : 0; }
}

static inline float mid(float *v, int n) { for (int i = 1; i < n; i++) { float t = v[i]; int j = i; for (; j && v[j - 1] > t; j--) v[j] = v[j - 1]; v[j] = t; } return n & 1 ? v[n / 2] : .5f * (v[n / 2 - 1] + v[n / 2]); }

/** -> the strongest lines, 100ths of a percent */
static int calm(void) {
    float top = 0;
    for (int r = 0; r < 3; r++) for (int c = 0; c < 3; c++) for (int y = 0; y < J.fh; y++) for (int x = 0; x < J.fw; x++) {
        float v[9]; int n = 0; for (int j = y - 1; j < y + 2; j++) for (int i = x - 1; i < x + 2; i++) if (j >= 0 && j < J.fh && i >= 0 && i < J.fw) v[n++] = M[r][c][j][i];
        float m = mid(v, n), a = M[r][c][y][x], d = .35f * (m < 0 ? -m : m) + .001f; a = a > m + d ? m + d : a < m - d ? m - d : a;      /* own value, as long as the neighbours say about the same (a sky next to a roof) */
        a = a > MOST ? MOST : a < -MOST ? -MOST : a; N[r][c][y][x] = a; a = a < 0 ? -a : a; if (a > top) top = a;
    }
    return (int)(top * 10000);
}

/** 16 pixels: e, o = 32768ths for the even and the odd ones */
static inline void some(u8 *q, int n, const s16 *e, const s16 *o, const u8 *t) {
#ifdef __aarch64__
    if (J.xs == 3 && J.cs == 1 && n == 16) {
        uint8x16x3_t p = vld3q_u8(q); const uint8x16_t z = vld1q_u8(t);
        for (int c = 0; c < 3; c++) {
            const int16x8_t g = vreinterpretq_s16_u32(vdupq_n_u32((u32)(u16)e[c] | (u32)(u16)o[c] << 16));
            int16x8_t a = vreinterpretq_s16_u16(vshll_n_u8(vget_low_u8(p.val[c]), 7)), b = vreinterpretq_s16_u16(vshll_n_u8(vget_high_u8(p.val[c]), 7));
            a = vshrq_n_s16(vaddq_s16(vqdmulhq_s16(a, g), vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(z)))), 7); b = vshrq_n_s16(vaddq_s16(vqdmulhq_s16(b, g), vreinterpretq_s16_u16(vmovl_u8(vget_high_u8(z)))), 7);
            p.val[c] = vcombine_u8(vqmovun_s16(vsubq_s16(vreinterpretq_s16_u16(vmovl_u8(vget_low_u8(p.val[c]))), a)), vqmovun_s16(vsubq_s16(vreinterpretq_s16_u16(vmovl_u8(vget_high_u8(p.val[c]))), b)));
        }
        vst3q_u8(q, p); return;
    }
#endif
    for (int c = 0; c < 3; c++) { u8 *p = q + c * J.cs; for (int k = 0; k < n; k++, p += J.xs) { int v = *p - ((((*p * 128 * (k & 1 ? o[c] : e[c])) >> 15) + t[k]) >> 7); *p = (u8)(v < 0 ? 0 : v > 255 ? 255 : v); } }
}

/** rows y0 .. y1 -> 16-pixel pieces gone over */
static int apply(int y0, int y1) {
    static const float half = .5f; int n = 0;
    for (int y = y0; y < y1; y++) {
        float fy = (y + half) * (1.f / F) - half; int j = fy < 0 ? 0 : (int)fy; j = j > J.fh - 2 ? J.fh - 2 : j; j = j < 0 ? 0 : j; float b = fy - j; b = b < 0 ? 0 : b > 1 ? 1 : b; const int j1 = j + 1 < J.fh ? j + 1 : j; const float t = y & 1 ? -1 : 1;
        float E[3][G], O[3][G]; for (int c = 0; c < 3; c++) for (int x = 0; x < J.fw; x++) {
            float v[3]; for (int r = 0; r < 3; r++) v[r] = N[r][c][j][x] + (N[r][c][j1][x] - N[r][c][j][x]) * b;
            E[c][x] = t * v[0] + v[1] + t * v[2]; O[c][x] = t * v[0] - v[1] - t * v[2];
        }
        u8 *q = J.p + (i64)y * J.ys; const u8 *z = noise[y % TH]; const int off = (int)((u32)(y / TH * 7 + y % TH) * 2654435761u >> 24) & ~1;
        for (int x = 0; x < J.w; x += 16) {
            float fx = (x + 8) * (1.f / F) - half; int i = fx < 0 ? 0 : (int)fx; i = i > J.fw - 2 ? J.fw - 2 : i; i = i < 0 ? 0 : i; float a = fx - i; a = a < 0 ? 0 : a > 1 ? 1 : a; const int i1 = i + 1 < J.fw ? i + 1 : i; s16 e[3], o[3]; int any = 0;
            for (int c = 0; c < 3; c++) { float u = E[c][i] + (E[c][i1] - E[c][i]) * a, v = O[c][i] + (O[c][i1] - O[c][i]) * a; e[c] = (s16)(u * 32768); o[c] = (s16)(v * 32768); any |= u > LEAST || u < -LEAST || v > LEAST || v < -LEAST; }
            if (any) { some(q + (i64)x * J.xs, J.w - x < 16 ? J.w - x : 16, e, o, z + ((x + off) & (TW - 1) & ~15)); n++; }
        }
    }
    return n;
}

JNI(int, start)(void *env, void *cls, i64 p, int w, int h, int xs, int ys, int cs) {
    (void)env; (void)cls; if (!p || w < 512 || h < 512 || w > G * F - F || h > G * F - F || !(xs == 3 || xs == 4) || cs != 1 || ys < w * xs) return 1;
    J.p = (u8 *)p; J.w = w; J.h = h; J.xs = xs; J.ys = ys; J.cs = cs; J.fw = (w + F / 2) / F; J.fh = (h + F / 2) / F;
    if (!J.lit) { u32 z = 2463534242u; for (int y = 0; y < TH; y++) for (int x = 0; x < TW; x++) { z ^= z << 13; z ^= z >> 17; z ^= z << 5; noise[y][x] = z >> 25; } for (int y = 0; y < TH; y++) for (int x = 0; x < 16; x++) noise[y][TW + x] = noise[y][x]; J.lit = 1; }
    return 0;
}
/** k 0 measure (two halves), 1 calm -> 100ths of a percent, 2 apply (two halves) -> pieces of 16 pixels */
JNI(int, step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; if (!J.p) return 0;
    if (k == 0) { for (int y = half ? J.fh / 2 : 0; y < (half ? J.fh : J.fh / 2); y++) for (int x = 0; x < J.fw; x++) field(x, y); return 1; }
    if (k == 1) return calm();
    return half ? apply(J.h / 2, J.h) : apply(0, J.h / 2);
}
