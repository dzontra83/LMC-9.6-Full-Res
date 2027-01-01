/* GCam's own check of a lens table (0x5e4b4f0: a table that fails is thrown away, the photo then has dark corners), run by the ARM64 interpreter of X96_523/test/finish on tables as vivo gives them and as X96Tint526 makes them.
 *   GCAM=libgcastartup.so ./tint526 < numbers      a table a line: columns, rows, then 4 x columns x rows values, one colour after the other; -> a line each: 1 good, 0 thrown away */
#define LIBONLY 1
#include "finish.c"
int main(void) {
    boot(); quiet = 1; int w, h; while (scanf("%d %d", &w, &h) == 2) {
        float *t = malloc(16 * w * h); for (int c = 0; c < 4; c++) for (int i = 0; i < w * h; i++) if (scanf("%f", &t[4 * i + c]) != 1) return 2;
        static u8 m[256]; memset(m, 0, sizeof m); *(u64 *)(m + 0x18) = (u64)t; *(int *)(m + 0x28) = w; *(u64 *)(m + 0x30) = 4; *(int *)(m + 0x40) = h; *(u64 *)(m + 0x48) = 4 * w; *(int *)(m + 0x58) = 4; *(u64 *)(m + 0x60) = 1;
        memset(P.v, 0, sizeof P.v); P.x[0] = (u64)m; P.x[1] = 0; P.x[31] = (u64)stk + (16 << 20) - 8192; if (a64_run(&P, BASE + 0x5e4b4f0)) { printf("stopped: %s\n", a64_why); return 3; } printf("%d\n", (int)P.x[0] & 1); free(t); }
    return 0;
}
