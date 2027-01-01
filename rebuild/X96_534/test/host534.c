/* native/look533.h on this computer: ./host534 W H ROW < picture > pictures, seven numbers a run, as arm534.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../native/look533.h"
int main(int c, char **v) { int w = atoi(v[1]), h = atoi(v[2]), row = atoi(v[3]); size_t n = (size_t)row * h; unsigned char *a = malloc(n), *b = malloc(n); if (fread(a, 1, n, stdin) != n) return 1; for (int k = 4; k + 6 < c; k += 7) { memcpy(b, a, n); look533 *l = malloc(sizeof *l); start533(l, atoi(v[k]), atoi(v[k + 1]), atoi(v[k + 2]), atoi(v[k + 3]), atoi(v[k + 4]), atoi(v[k + 5]), atoi(v[k + 6])); for (int y = 0; y < h; y++) row533(l, b + (size_t)row * y, w); free(l); fwrite(b, 1, n, stdout); } free(a); free(b); return 0; }
