/* host driver: run the CPU ER remosaic (X96_136 quad.c, GPL-3.0, Ed / RawR port) on one RAW16 dump, single thread */
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define HOST_TEST 1
typedef void* jobject; typedef const void* const* JNIEnv;
#include "tbin.c"
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb"); int W = 8192, H = 6144, w = 8160, h = 6128;
    u16 *src = malloc((size_t)W * H * 2), *dst = malloc((size_t)OW * OH * 2);
    if (fread(src, 2, (size_t)W * H, f) != (size_t)W * H) return 1; fclose(f);
    int dn = argc > 3 ? atoi(argv[3]) : 0;   /* denoise bits as the helper passes them: (dnc << 23) | (dnl << 26) */
    struct timespec t0, t1; clock_gettime(CLOCK_MONOTONIC, &t0);
    int rc = quad_start(src, W * 2, w | dn, h, dst); if (rc) { printf("start rc %d\n", rc); return 2; }
    tbin_work(); rc = tbin_finish();
    clock_gettime(CLOCK_MONOTONIC, &t1);
    printf("rc %d  %.0f ms single thread, OW %d OH %d\n", rc, (t1.tv_sec - t0.tv_sec) * 1e3 + (t1.tv_nsec - t0.tv_nsec) / 1e6, OW, OH);
    FILE *o = fopen(argv[2], "wb"); for (int y = 0; y < h; y++) fwrite(dst + (size_t)y * OW, 2, w, o); fclose(o);
    return 0;
}
