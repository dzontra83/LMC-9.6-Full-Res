/* Whole pictures through both steps with the sanitizers of the compiler, two threads as on the phone.  gcc -g -O1 -fsanitize=address,undefined (or thread) -o san san497.c -lpthread -lm;  ./san picture.rgb WIDTH HEIGHT   (raw RGB, 3 bytes per pixel) */
#include "../native/uw497.h"
#include "../native/glow497.h"
#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
static int K; static int res[2];
static void one(int h) { if (K == 0) measure(h); else if (K == 2) res[h] = shift(h); else res[h] = correct(h); }
static void *th(void *a) { (void)a; one(1); return 0; }
static void both(int k) { K = k; pthread_t t; pthread_create(&t, 0, th, 0); one(0); pthread_join(t, 0); }
int main(int c, char **v) {
    int w = atoi(v[2]), h = atoi(v[3]); size_t n = (size_t)3 * w * h; u8 *p = malloc(n), *q = malloc(n); FILE *f = fopen(v[1], "rb"); if (fread(p, 1, n, f) != n) return 1; fclose(f); for (size_t i = 0; i < n; i++) q[i] = p[i];
    int r = setup(p, w, h, 3, 3 * w, 1); printf("setup %d\n", r); if (!r) { weights(); both(0); fit(); printf("red %.2f blue %.2f px, tiles %d\n", off(0, 1), off(1, 1), U.spots); keep_half(); both(2); printf("shift %d %d\n", res[0], res[1]); keep_full(); both(4); printf("correct %d %d\n", res[0], res[1]); }
    printf("warm %d\n", warm(q, w, h, 3, 3 * w, 1)); free(p); free(q); return 0;
}
