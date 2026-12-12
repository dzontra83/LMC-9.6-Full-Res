/* host test: ./test333 in.rgb w h out.rgb  (packed RGB, xs 3, cs 1) -> prints changed */
#include <stdio.h>
#include <stdlib.h>
#define X333_HOST
#include "c333.c"
int main(int c, char **v) {
    int w = atoi(v[2]), h = atoi(v[3]); long n = (long)w * h * 3; unsigned char *p = malloc(n);
    FILE *f = fopen(v[1], "rb"); fread(p, 1, n, f); fclose(f);
    int r = x333_host(p, w, h, 3, w * 3, 1); printf("%d\n", r);
    f = fopen(v[4], "wb"); fwrite(p, 1, n, f); fclose(f); return 0;
}
