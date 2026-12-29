/* The same source under gcc's address and undefined checks, picture, map and room exactly as large as they are: any byte beside them stops the run. Two threads, as on the phone.
 * gcc -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -ffast-math -pthread -o san507 san507.c -lm && ./san507 */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include "../native/fin507.c"
static void *buf; static i64 len;
static void *adr(void *e, void *o) { (void)e; (void)o; return buf; }
static i64 cap(void *e, void *o) { (void)e; (void)o; return len; }
static int K; static void *second(void *v) { *(int *)v = Java_X96Fine507_step(0, 0, K, 1); return 0; }
static int both(int k) { K = k; int n = 0; pthread_t t; pthread_create(&t, 0, second, &n); const int m = Java_X96Fine507_step(0, 0, k, 0); pthread_join(t, 0); return m + n; }
static unsigned s = 507; static int rnd(int n) { s = s * 1664525u + 1013904223u; return (int)((s >> 8) % (unsigned)n); }
int main(void) {
    void *tab[233] = {0}; tab[230] = (void *)adr; tab[231] = (void *)cap; void *t = tab, *env = &t; int done = 0, moved = 0; i64 seen = 0;
    static const int S[][3] = {{8192, 6144, 0}, {8160, 6144, 1}, {8160, 6128, -1}, {4096, 3072, -1}, {1024, 1024, 1}, {1025, 1027, 0}, {2047, 1100, 1}, {1537, 1536, 0}, {65, 64, -1}, {4080, 3064, -1}};
    for (int i = 0; i < 30; i++) {
        int w, h, lens, gap = i % 3 ? 0 : rnd(40), sky = i % 4 == 3 ? 0 : 1 + rnd(100); if (i < 10) { w = S[i][0]; h = S[i][1]; lens = S[i][2]; } else { w = 1024 + rnd(1500); h = 1024 + rnd(900); lens = rnd(3) - 1; } if (lens < 0 && !sky) sky = 100;
        const i64 ys = 3 * (i64)w + gap, n = ys * (h - 1) + 3 * w; u8 *p = malloc(n); const int kind = i % 5; len = lens < 0 ? 0 : Java_X96Fine507_said(0, 0, 3); buf = len ? malloc(len) : 0;
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) for (int c = 0; c < 3; c++) p[y * ys + 3 * x + c] = (u8)(kind == 0 ? rnd(256) : kind == 1 ? ((x / 9 + y / 7) & 1 ? 255 : 0) : kind == 2 ? 250 - 25 * c + rnd(6) : kind == 3 ? 0 : (x / 3 + y / 5 + 20 * c + rnd(9)) & 255);
        if (Java_X96Fine507_start(env, 0, (i64)p, w, h, 3, (int)ys, 1, lens, sky, len ? (void *)1 : 0)) { printf("WRONG: refused %d x %d\n", w, h); return 1; }
        int a = 0; if (lens >= 0) { both(0); a = Java_X96Fine507_step(0, 0, 1, 0); if (a > 0) seen += both(2); } if (sky && a <= 0) both(3); Java_X96Fine507_step(0, 0, 9, 0); done++; free(p); free(buf);
    }
    for (int i = 0; i < 24; i++) {
        const int c = i % 2 ? 1 : 3, W = i % 3 ? 8192 : 4096, H = i % 5 ? W / 4 * 3 : W / 4 * 3 - 8 * rnd(100), k = 1 + rnd(15), w = W / k - rnd(2), h = H / k, xs = c == 3 && i % 4 == 0 ? 4 : c, ys = w * xs + rnd(9); if (w < 64 || h < 64) continue; const i64 n = (i64)ys * (h - 1) + (i64)(w - 1) * xs + c; u8 *p = malloc(n); len = (i64)w * h * c; buf = malloc(len);
        for (i64 j = 0; j < n; j++) p[j] = (u8)rnd(256); const int r = Java_X96Map507_warp(env, 0, (i64)p, w, h, xs, ys, 1, c, W, H, (void *)1); if (r > 0) moved++; free(p); free(buf);
    }
    printf("ALL OK: %d pictures (%lld pixels worked on), %d maps, not one byte beside them\n", done, seen, moved); return !(done == 30 && moved > 14);
}
