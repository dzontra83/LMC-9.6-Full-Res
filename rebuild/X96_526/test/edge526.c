/* near526.h at its limits: raw frames that lie flush between pages nobody may touch (once at the beginning, once at the end), odd sizes, grids moved by up to 8, vectors from sensible to absurd, black and burnt frames. Every read beyond a frame or
 * a room stops the test (built with -fsanitize=address,undefined), and the room is filled with rubbish before every block: the same vectors must come out.   ./edge526 ROUNDS SEED */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <sys/mman.h>
#include "../native/near526.h"
static unsigned long long z = 88172645463325252ull; static unsigned rnd(void) { z ^= z << 13; z ^= z >> 7; z ^= z << 17; return (unsigned)(z >> 20); } static int in(int a, int b) { return a + (int)(rnd() % (unsigned)(b - a + 1)); } static float fl(void) { return (rnd() & 0xffffff) / 16777216.f; }
static unsigned short *guarded(size_t n, int end) { size_t k = (n * 2 + 4095) & ~4095ul; char *p = mmap(0, k + 8192, PROT_NONE, MAP_PRIVATE | MAP_ANONYMOUS, -1, 0); mprotect(p + 4096, k, PROT_READ | PROT_WRITE); return (unsigned short *)(p + 4096 + (end ? k - n * 2 : 0)); }
static void gone(unsigned short *q, size_t n) { size_t k = (n * 2 + 4095) & ~4095ul; munmap((char *)((size_t)q & ~4095ul) - 4096, k + 8192); }
int main(int c, char **v) {
    int rounds = atoi(v[1]); if (c > 2) z ^= (unsigned long long)atoi(v[2]) * 0x9e3779b97f4a7c15ull; long blocks = 0, news = 0, quicks = 0, unlike = 0; struct room526 *r = malloc(sizeof *r); struct small526 *q = malloc(sizeof *q);
    for (int k = 0; k < rounds; k++) {
        const int w = 2 * in(256, 520), h = 2 * in(256, 420), row = w + (k % 3 ? 0 : in(0, 64)), end = k & 1; size_t n = (size_t)row * (h - 1) + w; unsigned short *b = guarded(n, end), *a = guarded(n, end); const int kind = k % 7; const float ph = 6.3f * fl(), fr = .05f + .6f * fl();
        for (size_t i = 0; i < n; i++) { const int x = i % row, y = i / row; float l = kind == 0 ? 0 : kind == 1 ? 1023 : 120 + 90 * sinf(fr * x + ph) * cosf(.7f * fr * y) + (kind == 4 ? 700 * (x > w / 2) : 0), s = kind < 2 ? 0 : sqrtf(l > 0 ? l * .4f : 0) + 1; int p = (int)(64 + l + s * 2 * (fl() - .5f)), t = (int)(64 + l * (kind == 5 ? .2f : 1) + s * 2 * (fl() - .5f)); b[i] = p < 0 ? 0 : p > 1023 ? 1023 : p; a[i] = kind == 6 ? rnd() & 1023 : t < 0 ? 0 : t > 1023 ? 1023 : t; }
        const int tw = (w / 2 + 7) / 8, th = (h / 2 + 7) / 8, bx = (tw + QT - 1) / QT, by = (th + QT - 1) / QT, nx = (tw + BT - 1) / BT, ny = (th + BT - 1) / BT, green = rnd() & 1; float *f = malloc(8ul * tw * th), *o = malloc(8ul * tw * th), *o2 = malloc(8ul * tw * th); const float wide = (float[]){0, 2, 12, 40, 990}[k % 5];
        for (int i = 0; i < 2 * tw * th; i++) f[i] = wide * 2 * (fl() - .5f); memcpy(o, f, 8ul * tw * th); memcpy(o2, f, 8ul * tw * th); struct raw526 B = {b, row, w, h, 64, 0, 0, green}; struct other526 A[2] = {{{a, row, w, h, 64, in(-8, 8), in(-8, 8), green}, f, f + tw * th, 0}, {{b, row, w, h, 64, in(-8, 8), in(-8, 8), green}, f, f + tw * th, 0}};
        int *hist[2] = {calloc(BINS526, 4), calloc(BINS526, 4)}; float *ask[2] = {calloc(nx * ny, 4), calloc(nx * ny, 4)}; for (int i = 0; i < bx * by; i++) { memset(q, 0xa5 ^ k, sizeof *q); quick526(&B, A, 2, tw, th, i % bx, i / bx, 0, nx, hist, q); quicks++; } A[0].s = level526(hist[0]); A[1].s = level526(hist[1]); if (!(A[0].s > 0)) A[0].s = .4f; if (!(A[1].s > 0)) A[1].s = .4f;
        for (int i = 0; i < bx * by; i++) { memset(q, 0x5a ^ k, sizeof *q); quick526(&B, A, 2, tw, th, i % bx, i / bx, ask, nx, 0, q); } int *list = malloc(4ul * nx * ny); (void)pick526(ask[0], nx * ny, 1 + k % 50, list);
        struct flow526 O = {o, 1, tw, (long)tw * th}, O2 = {o2, 1, tw, (long)tw * th}; struct count526 kk = {0, 0, 0, 0}, k2 = kk; for (int i = 0; i < nx * ny; i++) { memset(r, 0x7f, sizeof *r); block526(&B, &A[0].r, A[0].s, f, f + tw * th, tw, th, &O, i % nx, i / nx, r, &kk); memset(r, 0xff, sizeof *r); block526(&B, &A[0].r, A[0].s, f, f + tw * th, tw, th, &O2, i % nx, i / nx, r, &k2); blocks++; }
        news += kk.new_; unlike += memcmp(o, o2, 8ul * tw * th) != 0; for (int i = 0; i < 2 * tw * th; i++) if (!(fabsf(o[i]) < 1100)) { printf("WRONG a vector of %g\n", o[i]); return 1; }
        gone(a, n); gone(b, n); free(f); free(o); free(o2); free(hist[0]); free(hist[1]); free(ask[0]); free(ask[1]); free(list);
    }
    free(r); free(q); printf("%s %d frames between forbidden pages, %ld blocks (%ld vectors new), %ld quick looks: no read beyond, %ld times other vectors after rubbish\n", unlike ? "WRONG" : "ok   ", rounds, blocks, news, quicks, unlike); return unlike != 0;
}
