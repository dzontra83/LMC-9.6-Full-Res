/* near526.h with real threads, as near526.c shares it out: noise, rows of the quick look, bunches of blocks in any order. The same vectors as one thread after the other makes; with -fsanitize=thread: no thread touches what another one works on.
 *   ./threads526 FRAMES W H N      FRAMES: draw526.py's, 16 bit, the first is the one the others are compared with. GCam's vectors are not needed here: nought everywhere, so everything that moved asks */
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../native/near526.h"
enum { BUNCH = 4, SLOTS = 8 };
struct work { struct raw526 B; struct other526 A[2]; struct flow526 out[2]; int tw, th, bx, by, nx, ny, some, want, *list, hist[SLOTS][2][BINS526]; float *ask[2]; void *room[SLOTS]; int next, n, what; long new_; };
struct one { struct work *w; int slot; };
static void *run(void *a) {
    struct one *o = a; struct work *w = o->w; struct count526 c = {0, 0, 0, 0}; for (int j; (j = __atomic_fetch_add(&w->next, 1, __ATOMIC_RELAXED)) < w->n;) { const int i = (int)((long)j * 7 % w->n + w->n) % w->n == j * 7 % w->n && w->n % 7 ? j * 7 % w->n : j;
        if (w->what == 0) { int b = spot526(i, w->some, w->bx * w->by), *h[2] = {w->hist[o->slot][0], w->hist[o->slot][1]}; quick526(&w->B, w->A, 2, w->tw, w->th, b % w->bx, b / w->bx, 0, w->nx, h, w->room[o->slot]); }
        else if (w->what == 1) for (int x = 0; x < w->bx; x++) quick526(&w->B, w->A, 2, w->tw, w->th, x, i, w->ask, w->nx, 0, w->room[o->slot]);
        else for (int k = i * BUNCH; k < (i + 1) * BUNCH && k < w->want; k++) { const int f = w->list[k] >> 24, b = w->list[k] & 0xffffff; block526(&w->B, &w->A[f].r, w->A[f].s, w->A[f].vx, w->A[f].vy, w->tw, w->th, &w->out[f], b % w->nx, b / w->nx, w->room[o->slot], &c); } }
    __atomic_fetch_add(&w->new_, c.new_, __ATOMIC_RELAXED); return 0;
}
static void all(struct work *w, int what, int n, int threads) { pthread_t t[SLOTS]; struct one o[SLOTS]; w->what = what; w->next = 0; w->n = n; for (int i = 0; i < threads; i++) { o[i] = (struct one){w, i}; pthread_create(t + i, 0, run, o + i); } for (int i = 0; i < threads; i++) pthread_join(t[i], 0); }
int main(int c, char **v) {
    if (c < 5) return 2; const int W = atoi(v[2]), H = atoi(v[3]), N = atoi(v[4]); const size_t n = (size_t)W * H; u16_ *raw = malloc(n * 2 * N); FILE *f = fopen(v[1], "rb"); if (!f || fread(raw, 2, n * N, f) != n * N) return 2; fclose(f); int bad = 0; const int tw = (W / 2 + 7) / 8, th = (H / 2 + 7) / 8; const size_t cells = (size_t)tw * th; float *z = calloc(2 * cells, 4);
    for (int p = 1; p + 1 < N; p += 2) { float *o[2]; long made = 0; for (int k = 0; k < 2; k++) { struct work *w = calloc(1, sizeof *w); w->B = (struct raw526){raw, W, W, H, 64, 0, 0, 0}; o[k] = calloc(4 * cells, 4); w->tw = tw; w->th = th; w->bx = (tw + QT - 1) / QT; w->by = (th + QT - 1) / QT; w->nx = (tw + BT - 1) / BT; w->ny = (th + BT - 1) / BT; w->some = 32 < w->bx * w->by ? 32 : w->bx * w->by; w->list = malloc(8ul * w->nx * w->ny);
            for (int i = 0; i < 2; i++) { w->A[i] = (struct other526){{raw + n * (p + i), W, W, H, 64, 0, 0, 0}, z, z + cells, 0}; w->out[i] = (struct flow526){o[k] + 2 * cells * i, 1, tw, (long)cells}; w->ask[i] = calloc((size_t)w->nx * w->ny, 4); } for (int i = 0; i < SLOTS; i++) w->room[i] = malloc(sizeof(struct room526) > sizeof(struct small526) ? sizeof(struct room526) : sizeof(struct small526));
            const int threads = k ? 6 : 1; all(w, 0, w->some, threads); for (int i = 0; i < 2; i++) { for (int s = 1; s < SLOTS; s++) for (int b = 0; b < BINS526; b++) w->hist[0][i][b] += w->hist[s][i][b]; w->A[i].s = level526(w->hist[0][i]); } all(w, 1, w->by, threads); for (int i = 0; i < 2; i++) { int *l = w->list + w->want; const int m = pick526(w->ask[i], w->nx * w->ny, 512, l); for (int j = 0; j < m; j++) l[j] |= i << 24; w->want += m; }
            all(w, 2, (w->want + BUNCH - 1) / BUNCH, threads); made = w->new_; }
        const int no = memcmp(o[0], o[1], 16 * cells) != 0; bad += no; printf("%s frames %d and %d: 6 threads make the same %ld new vectors as one\n", no ? "WRONG" : "ok   ", p, p + 1, made); }
    return bad;
}
