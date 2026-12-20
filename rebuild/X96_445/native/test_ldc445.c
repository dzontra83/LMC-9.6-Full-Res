#include <stdio.h>
#include <stdlib.h>
#include "ldc445.h"
int main(int c, char **v) {  /* in.rgb w h out.rgb */
    int w = atoi(v[2]), h = atoi(v[3]); long n = (long)w * h * 3;
    unsigned char *p = malloc(n); FILE *f = fopen(v[1], "rb"); fread(p, 1, n, f); fclose(f);
    int r = ldc_rgb(p, w, h, 3, w * 3, 1); printf("rc=%d\n", r);
    f = fopen(v[4], "wb"); fwrite(p, 1, n, f); fclose(f); return 0;
}
