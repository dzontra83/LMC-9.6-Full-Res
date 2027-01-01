/* X96_533, X96_534 (own code): the sliders on the finished photo, before the JPEG is made. No libc, no imports. Class X96Look533. */
#include "look533.h"
typedef long long i64;
/** rows y0 to y1 of a picture with red, green, blue side by side; ys: bytes from row to row. -> rows done, -1: not such a picture. Several threads may do a part each */
__attribute__((visibility("default"))) int Java_X96Look533_part(void *env, void *cls, i64 p, int w, int y0, int y1, int ys, int contrast, int shadows, int sat, int vib, int tint, int expo, int wb) {
    (void)env; (void)cls; if (!p || w < 1 || w > 32768 || y0 < 0 || y1 > 32768 || ys < 3 * (i64)w) return -1;
    look533 l; start533(&l, contrast, shadows, sat, vib, tint, expo, wb); for (int y = y0; y < y1; y++) row533(&l, (unsigned char *)p + (i64)y * ys, w); return y1 > y0 ? y1 - y0 : 0;
}
void *memcpy(void *restrict d, const void *restrict s, unsigned long n) { unsigned char *a = d; const unsigned char *b = s; while (n--) { *a++ = *b++; __asm__ volatile("" ::: "memory"); } return d; }
void *memset(void *d, int c, unsigned long n) { unsigned char *a = d; while (n--) { *a++ = (unsigned char)c; __asm__ volatile("" ::: "memory"); } return d; }
