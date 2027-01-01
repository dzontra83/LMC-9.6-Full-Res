/* res525.h with real threads, as GCam's loop does it: borders first, then the bands in any order. The same picture as one thread after the other makes; with -fsanitize=thread: no thread touches what another one works on */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../native/res525.h"
struct job { struct merged m; float *edge; int next, n, what; };
static void *run(void *a) { struct job *j = a; float *t = malloc(room525(j->m.w) * sizeof *t); struct count525 c = {0, 0}; for (int i; (i = __atomic_fetch_add(&j->next, 1, __ATOMIC_RELAXED)) < j->n;) if (j->what) band525(&j->m, (i * 7 + 3) % j->n, j->edge, t, &c); else border525(&j->m, i, j->edge, t); free(t); return 0; }
static void all(half *p, int w, int h, float frames, int threads) {
    struct job j = {{p, w, h, 4L * w, frames, {.95f, .95f, .95f}, .3f, 0, 0}, 0, 0, 0, 0}; limits525(&j.m); int bands = (h + HIGH525 - 1) / HIGH525; j.edge = calloc((size_t)(bands + 1) * edge525(w), sizeof(float));
    for (int s = 0; s < 2; s++) { pthread_t t[16]; j.what = s; j.next = 0; j.n = bands + !s; for (int i = 0; i < threads; i++) pthread_create(t + i, 0, run, &j); for (int i = 0; i < threads; i++) pthread_join(t[i], 0); } free(j.edge);
}
int main(void) {
    int bad = 0; static const int S[][2] = {{1024, 2048}, {900, 1500}, {515, 1023}}; srand(7);
    for (int k = 0; k < 3; k++) for (int f = 4; f < 18; f += 13) { int w = S[k][0], h = S[k][1]; size_t n = (size_t)w * h * 4; half *a = malloc(n * 2), *b = malloc(n * 2); for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { half *q = a + ((size_t)y * w + x) * 4; for (int c = 0; c < 3; c++) q[c] = (half)((rand() % 1000) / 1100. + (x / 40 % 3 == c) * .1); q[3] = (half)((x / 90 + y / 70) % 3 ? 1. : (rand() % 40 + 6) / 100.); }
        memcpy(b, a, n * 2); all(a, w, h, f, 1); all(b, w, h, f, 6); int no = memcmp(a, b, n * 2) != 0; bad += no; printf("%s %d x %d, %d frames: 6 threads make the same picture as one\n", no ? "WRONG" : "ok   ", w, h, f); free(a); free(b); }
    return bad;
}
