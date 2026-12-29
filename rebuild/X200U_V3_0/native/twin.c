/* X200U_V3_0: the 50 MP frames of the vivo X200 Ultra in our own memory (X96Twin). The camera has four buffers for them, which the processor reads slowly (they are made for the graphics chip),
 * so every frame is copied once, in four parts at the same time, and the buffer goes back at once.
 * No imports, no globals. JNI, class X96Twin: make, drop, wrap, at, copy. */
#include <arm_neon.h>
typedef unsigned char u8; typedef long long i64;
#define API __attribute__((visibility("default")))
enum { ROW = 16384 };

static inline i64 sys6(i64 n, i64 a, i64 b, i64 c, i64 d, i64 e, i64 f) {
    register i64 x8 __asm__("x8") = n, x0 __asm__("x0") = a, x1 __asm__("x1") = b, x2 __asm__("x2") = c, x3 __asm__("x3") = d, x4 __asm__("x4") = e, x5 __asm__("x5") = f;
    __asm__ volatile("svc #0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc"); return x0;
}

/* fresh memory of the size, 0: none (mmap: read and write, private, anonymous) */
API i64 Java_X96Twin_make(void *e, void *c, i64 size) { i64 r = sys6(222, 0, size, 3, 0x22, -1, 0); (void)e; (void)c; if (r < 0 && r > -4096) return 0; sys6(233, r, size, 14, 0, 0, 0); return r; }      /* madvise: large pages if there are any */
API void Java_X96Twin_drop(void *e, void *c, i64 at, i64 size) { (void)e; (void)c; if (at) sys6(215, at, size, 0, 0, 0, 0); }
API void *Java_X96Twin_wrap(void **e, void *c, i64 at, i64 size) { (void)c; return ((void *(*)(void **, void *, i64))(*(void ***)e)[229])(e, (void *)at, size); }                                            /* NewDirectByteBuffer */
API i64 Java_X96Twin_at(void **e, void *c, void *b) { (void)c; return b ? (i64)((void *(*)(void **, void *))(*(void ***)e)[230])(e, b) : 0; }                                                               /* GetDirectBufferAddress */

/* rows a to b - 1: w pixels of two bytes, rows of `row` bytes there and of ROW bytes here. What is left of a row of ours repeats its last pixels, in the same order of colours (4 pixels) */
API void Java_X96Twin_copy(void *e, void *c, i64 to, i64 from, int row, int w, int a, int b) {
    (void)e; (void)c; const int n = 2 * w;
    for (int y = a; y < b; y++) {
        const u8 *s = (const u8 *)from + (i64)y * row; u8 *d = (u8 *)to + (i64)y * ROW; int x = 0;
        for (; x + 64 <= n; x += 64) { uint8x16x4_t v = vld1q_u8_x4(s + x); vst1q_u8_x4(d + x, v); }
        for (; x + 8 <= n; x += 8) vst1_u8(d + x, vld1_u8(s + x));
        for (; x < n; x++) d[x] = s[x];
        for (; x < ROW; x++) d[x] = d[x - 8];
    }
}
