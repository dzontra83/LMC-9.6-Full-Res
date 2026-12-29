/* every read and write inside the picture and our own rooms?   gcc -g -O1 -fsanitize=address,undefined -fno-sanitize-recover=all -ffast-math -o san san020.c && ./san */
#include "../native/grid020.c"
#include <stdlib.h>
#include <stdio.h>
#define J_(f) Java_X96Grid020_##f
int main(void) {
    int S[][4] = {{8192, 6144, 3, 0}, {8160, 6128, 3, 8}, {8160, 6144, 4, 0}, {513, 512, 3, 1}, {1023, 777, 3, 0}, {640, 8191, 3, 2}, {8191, 600, 3, 0}};
    for (int i = 0; i < 7; i++) {
        int w = S[i][0], h = S[i][1], xs = S[i][2], ys = w * xs + S[i][3]; u8 *p = malloc((i64)ys * h); u32 z = 5; for (int y = 0; y < h; y++) for (int x = 0; x < ys; x++) { z ^= z << 13; z ^= z >> 17; z ^= z << 5; p[(i64)y * ys + x] = i & 1 ? z >> 24 : 120 + (z >> 30) + 6 * (y & 1) + 6 * ((x / xs + y) % 4 == 0); }
        if (J_(start)(0, 0, (i64)p, w, h, xs, ys, 1)) { printf("refused\n"); continue; }
        J_(step)(0, 0, 0, 0); J_(step)(0, 0, 0, 1); int f = J_(step)(0, 0, 1, 0), n = J_(step)(0, 0, 2, 1) + J_(step)(0, 0, 2, 0); J_(sharpen)(0, 0, 120, -1); int m = J_(sharpen)(0, 0, 120, 0) + J_(sharpen)(0, 0, 120, 1); printf("%dx%d step %d: grid %d, %d; sharper %d\n", w, h, xs, f, n, m); free(p);
    }
    return 0;
}
