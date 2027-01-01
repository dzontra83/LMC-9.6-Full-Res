/* The finished ARM code of libx96look533.so on a picture, run by the ARM64 interpreter of ../../X96_523/test/finish, as Android calls it (six of its fourteen numbers lie on the stack).
 *   ./arm534 LIB.so OFFSET W H ROW < picture > picture      ROW: bytes from row to row; every seven numbers on the command line behind them are one run on the same picture, its result written one after the other.
 * Registers that a function must keep, the stack and what lies around the picture are looked at */
#include "a64.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
int main(int c, char **v) {
    int w = atoi(v[3]), h = atoi(v[4]), row = atoi(v[5]); size_t n = (size_t)row * h; u64 base = 0x7100000000ull; if (!elf_load(v[1], base)) return 2; u8 *in = malloc(n), *m = mmap((void *)0x7200000000ull, n + 8192, 3, MAP_PRIVATE | MAP_ANONYMOUS | MAP_FIXED, -1, 0); u64 *st = mmap((void *)0x7300000000ull, 1 << 20, 3, MAP_PRIVATE | MAP_ANONYMOUS | MAP_FIXED, -1, 0);
    if (fread(in, 1, n, stdin) != n) return 3; u64 steps = 0;
    for (int k = 6; k + 6 < c; k += 7) {
        memset(m, 0xa5, n + 8192); memcpy(m + 4096, in, n); int done = 0; for (int q = 0; q < 3; q++) {                                 /* three threads' pieces */
            static cpu p; memset(&p, 0, sizeof p); int a = h * q / 3, b = h * (q + 1) / 3; u64 *sp = st + (1 << 16); u64 x[8] = {1, 2, 0x7200000000ull + 4096, w, a, b, row, (u64)(i64)atoi(v[k])}; memcpy(p.x, x, sizeof x); for (int i = 0; i < 6; i++) sp[i] = (u32)atoi(v[k + 1 + i]) | 0xdead00000000ull; for (int i = 19; i < 30; i++) p.x[i] = 1000 + i; for (int i = 8; i < 16; i++) p.v[i].d[0] = 2000 + i; p.x[31] = (u64)sp;
            if (a64_run(&p, base + strtoull(v[2], 0, 0))) { fprintf(stderr, "stopped: %s at %llx\n", a64_why, (unsigned long long)(a64_where - base)); return 4; }
            for (int i = 19; i < 30; i++) if (p.x[i] != 1000u + i) return 5; for (int i = 8; i < 16; i++) if (p.v[i].d[0] != 2000u + i) return 6; if (p.x[31] != (u64)sp) return 7; done += (int)p.x[0]; steps += p.steps; }
        for (int i = 0; i < 4096; i++) if (m[i] != 0xa5 || m[4096 + n + i] != 0xa5) return 8; if (done != h) return 9; fwrite(m + 4096, 1, n, stdout);
    }
    /* what it must refuse */
    i64 no[][5] = {{0, w, 0, h, row}, {1, 0, 0, h, row}, {1, w, -1, h, row}, {1, w, 0, h, 3 * w - 1}, {1, 40000, 0, h, 200000}}; for (int i = 0; i < 5; i++) { static cpu p; memset(&p, 0, sizeof p); u64 *sp = st + (1 << 16); memset(sp, 0, 64); p.x[2] = no[i][0] ? 0x7200000000ull + 4096 : 0; for (int j = 1; j < 5; j++) p.x[2 + j] = (u32)no[i][j]; p.x[7] = 5; p.x[31] = (u64)sp; if (a64_run(&p, base + strtoull(v[2], 0, 0)) || (int)p.x[0] != -1) return 10 + i; }
    fprintf(stderr, "%.1f steps a pixel\n", (double)steps / w / h / ((c - 6) / 7)); return 0;
}
