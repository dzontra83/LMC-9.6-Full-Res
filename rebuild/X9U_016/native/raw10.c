/* X9U_016: small camera frames in RAW10, four pixels in five bytes (X96Raw10). GCam takes RAW10 on a Snapdragon when the RAW setting says Auto; the steps of X96_499 that look at the
 * viewfinder and at the frame a photo is planned on were made for frames of two bytes per pixel.
 * No imports, no globals, nothing read or written outside the pixels of the frame. JNI, class X96Raw10: unpack, quad. */
#include <arm_neon.h>
typedef unsigned char u8; typedef unsigned short u16; typedef long long i64;
#define API __attribute__((visibility("default")))
static void *at(void **e, void *b) { return b ? ((void *(*)(void **, void *))(*(void ***)e)[230])(e, b) : 0; }
static i64 size(void **e, void *b) { return b ? ((i64 (*)(void **, void *))(*(void ***)e)[231])(e, b) : -1; }
static int wrong(int w, int h, int rs) { return w <= 0 || h <= 0 || (w & 3) || (h & 3) || w > 16384 || h > 16384 || rs < w / 4 * 5; }

/* frame src (rows of rs bytes) -> dst, two bytes per pixel, rows of 2 w bytes. 1: done */
API int Java_X96Raw10_unpack(void **e, void *c, void *src, void *dst, int w, int h, int rs) {
    (void)c; if (wrong(w, h, rs)) return -1;
    const u8 *s = at(e, src); u16 *d = at(e, dst); const int n = w / 4;
    if (!s || !d || size(e, src) < (i64)rs * (h - 1) + 5 * n || size(e, dst) < (i64)w * h * 2) return -2;
    static const u8 HI[16] = {0, 1, 2, 3, 5, 6, 7, 8, 255, 255, 255, 255, 255, 255, 255, 255}, LO[16] = {4, 255, 4, 255, 4, 255, 4, 255, 9, 255, 9, 255, 9, 255, 9, 255}; static const short SH[8] = {0, -2, -4, -6, 0, -2, -4, -6};
    const uint8x16_t hi = vld1q_u8(HI), lo = vld1q_u8(LO); const int16x8_t sh = vld1q_s16(SH); const uint16x8_t three = vdupq_n_u16(3);
    for (int y = 0; y < h; y++, s += rs, d += w) {
        int g = 0;
        for (; 5 * g + 16 <= 5 * n; g += 2) {
            uint8x16_t v = vld1q_u8(s + 5 * g); uint16x8_t l = vandq_u16(vshlq_u16(vreinterpretq_u16_u8(vqtbl1q_u8(v, lo)), sh), three);
            vst1q_u16(d + 4 * g, vorrq_u16(vshll_n_u8(vget_low_u8(vqtbl1q_u8(v, hi)), 2), l));
        }
        for (; g < n; g++) for (int i = 0; i < 4; i++) d[4 * g + i] = (u16)(s[5 * g + i] << 2 | (s[5 * g + 4] >> 2 * i & 3));
    }
    return 1;
}

/* in place: from the usual order of colours to quad order, columns and rows 1 and 2 of every 4 x 4 pixels change places (as cfa187 does it for two bytes per pixel). 1: done */
static inline uint8x16_t turn(uint8x16_t v, uint8x16_t order, uint8x16_t low) {
    uint8x16_t l = vorrq_u8(vandq_u8(v, vdupq_n_u8(0xC3)), vorrq_u8(vandq_u8(vshlq_n_u8(v, 2), vdupq_n_u8(0x30)), vandq_u8(vshrq_n_u8(v, 2), vdupq_n_u8(0x0C)))); return vbslq_u8(low, l, vqtbl1q_u8(v, order));
}
static inline void group(const u8 *s, u8 *o) { u8 l = s[4]; o[0] = s[0]; o[1] = s[2]; o[2] = s[1]; o[3] = s[3]; o[4] = (u8)((l & 0xC3) | (l & 0x0C) << 2 | (l & 0x30) >> 2); }
API int Java_X96Raw10_quad(void **e, void *c, void *buf, int w, int h, int rs) {
    (void)c; if (wrong(w, h, rs)) return -1;
    u8 *p = at(e, buf); const int n = w / 4; if (!p || size(e, buf) < (i64)rs * (h - 1) + 5 * n) return -2;
    static const u8 ORDER[16] = {0, 2, 1, 3, 4, 5, 7, 6, 8, 9, 10, 12, 11, 13, 14, 15}, LOW[16] = {0, 0, 0, 0, 255, 0, 0, 0, 0, 255, 0, 0, 0, 0, 255, 0}, MINE[16] = {255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 255, 0};
    const uint8x16_t order = vld1q_u8(ORDER), low = vld1q_u8(LOW), mine = vld1q_u8(MINE);
    for (int y = 0; y < h; y += 4, p += 4 * (i64)rs) for (int k = 0; k < 3; k++) {                       /* row 0, row 3, rows 1 and 2 */
        u8 *a = p + (i64)rs * (k == 0 ? 0 : k == 1 ? 3 : 1), *b = k < 2 ? a : p + (i64)rs * 2; int g = 0;
        for (; 5 * g + 16 <= 5 * n; g += 3) {
            uint8x16_t x = vld1q_u8(a + 5 * g), z = vld1q_u8(b + 5 * g); vst1q_u8(a + 5 * g, vbslq_u8(mine, turn(z, order, low), x)); if (a != b) vst1q_u8(b + 5 * g, vbslq_u8(mine, turn(x, order, low), z));
        }
        for (; g < n; g++) { u8 x[5], z[5]; group(a + 5 * g, x); group(b + 5 * g, z); for (int i = 0; i < 5; i++) { a[5 * g + i] = z[i]; b[5 * g + i] = x[i]; } }
    }
    return 1;
}
