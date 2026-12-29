/* whole pictures through sky501.c, both halves in two threads, with the sanitizers:
 *   gcc -g -O1 -fsanitize=address,undefined -fno-sanitize-recover=all san501.c -o a -lm -lpthread && ./a;   gcc -g -O1 -fsanitize=thread san501.c -o t -lm -lpthread && ./t */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include "../native/sky501.c"
static void *second(void *k) { Java_X96Sky501_step(0, 0, *(int *)k, 1); return 0; }
static int both(int k) { pthread_t t; pthread_create(&t, 0, second, &k); int n = Java_X96Sky501_step(0, 0, k, 0); pthread_join(t, 0); return n; }
int main(void) {
    static const int SZ[][5] = {{8160, 6144, 3, 0, 0}, {6144, 8160, 3, 0, 0}, {8192, 8192, 3, 0, 0}, {4080, 3064, 4, 0, 0}, {4097, 257, 3, 1, 0}, {257, 4097, 3, 7, 0}, {256, 256, 3, 0, 0}, {1021, 517, 1, 0, 1}, {8191, 300, 1, 0, 1}, {4096, 4096, 3, 0, 0}};
    for (unsigned i = 0; i < sizeof SZ / sizeof *SZ; i++) {
        const int w = SZ[i][0], h = SZ[i][1], xs = SZ[i][2], pl = SZ[i][4], ys = w * xs + SZ[i][3], cs = pl ? w * h : 1; size_t n = pl ? (size_t)3 * w * h : (size_t)ys * (h - 1) + (size_t)w * xs; u8 *p = malloc(n); unsigned z = 7 + i; int m = 0;
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) for (int c = 0; c < 3; c++) { z = z * 1103515245u + 12345; int v = 40 + 30 * y / h + (int)(4 * sin(x * .01 + c) + 3 * cos(y * .013 - c)) + (int)((z >> 16) % 9) - 4; if ((x / 700 + y / 900) % 5 == 0) v += 90; if ((x / 500 + y / 300) % 7 == 0) v = (z >> 20) & 255; p[(size_t)y * ys + (size_t)x * xs + (size_t)c * cs] = (u8)(v < 0 ? 0 : v > 255 ? 255 : v); }
        int r = Java_X96Sky501_start(0, 0, (i64)(size_t)p, w, h, xs, ys, cs); if (!r) { both(0); m = Java_X96Sky501_step(0, 0, 1, 0); both(2); } printf("%d x %d, %d, %d: %d, %d places\n", w, h, xs, pl, r, m); fflush(stdout); free(p);
    }
    return 0;
}
