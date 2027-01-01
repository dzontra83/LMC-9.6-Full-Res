/* near526.h for Python on a desk: one other frame against the first, in the order of the phone or backwards. Built with the same compiler as the phone's (clang) */
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include "../native/near526.h"
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + 1e-9 * t.tv_nsec; }
int near526(const unsigned short *base, const unsigned short *alt, int w, int h, float black, int green, int ox, int oy, float *flow, int tw, int th, int order, int most, double *out) {
    struct raw526 B = {base, w, w, h, black, 0, 0, green}, A = {alt, w, w, h, black, ox, oy, green}; struct room526 *r = aligned_alloc(64, (sizeof *r + 63) & ~63ul); struct small526 *q = aligned_alloc(64, (sizeof *q + 63) & ~63ul); float *v = malloc(8L * tw * th); memcpy(v, flow, 8L * tw * th); struct flow526 o = {flow, 1, tw, (long)tw * th}; struct count526 k = {0, 0, 0, 0};
    const int bx = (tw + QT - 1) / QT, by = (th + QT - 1) / QT, nx = (tw + BT - 1) / BT, ny = (th + BT - 1) / BT; int *list = malloc(4L * nx * ny), *hist = calloc(BINS526, 4); float *ask = calloc((size_t)nx * ny, 4); struct other526 a = {A, v, v + (long)tw * th, 0}; long asked = 0; double t0 = now();
    const int some = bx * by < 32 ? bx * by : 32; for (int i = 0; i < some; i++) { const int b = spot526(i, some, bx * by); quick526(&B, &a, 1, tw, th, b % bx, b / bx, 0, nx, &hist, q); } const float s = a.s = level526(hist); if (s > 0) for (int i = 0; i < bx * by; i++) { const int b = order ? bx * by - 1 - i : i; quick526(&B, &a, 1, tw, th, b % bx, b / bx, &ask, nx, 0, q); }
    double t1 = now(); const int n = pick526(ask, nx * ny, most ? most : nx * ny, list); for (int i = 0; i < n; i++) { const int b = list[order ? n - 1 - i : i]; block526(&B, &A, s, v, v + (long)tw * th, tw, th, &o, b % nx, b / nx, r, &k); } double t2 = now();
    out[0] = s; out[1] = n; out[2] = nx * ny; out[3] = asked; out[4] = k.off; out[5] = k.new_; out[6] = (t1 - t0) * 1e3; out[7] = (t2 - t1) * 1e3; free(r); free(q); free(v); free(list); free(hist); free(ask); return n;
}
