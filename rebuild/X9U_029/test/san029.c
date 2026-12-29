/* every read and write inside the picture and the room?   gcc -g -O1 -fsanitize=address,undefined -fno-sanitize-recover=all -ffast-math -o san san029.c && ./san */
#include "../native/dark029.c"
#include <stdlib.h>
#include <stdio.h>
static void *room; static i64 size; static void *at(void *e, void *o) { return room; } static i64 cap(void *e, void *o) { return size; }
int main(void) {
    static void *t[233]; t[230] = at; t[231] = cap; void *env = t; int S[][4] = {{8192, 6144, 3, 0}, {8160, 6128, 3, 8}, {8160, 6144, 4, 0}, {131, 135, 3, 1}, {1023, 777, 3, 0}, {8191, 129, 3, 2}, {128, 8191, 3, 0}};
    for (int i = 0; i < 7; i++) {
        int w = S[i][0], h = S[i][1], xs = S[i][2], ys = w * xs + S[i][3]; size = (i64)CW * (h / 8) * 32; room = malloc(size); u8 *p = malloc((i64)ys * h - S[i][3]); u32 z = 5; for (int y = 0; y < h; y++) for (int x = 0; x < w * xs; x++) { z ^= z << 13; z ^= z >> 17; z ^= z << 5; p[(i64)y * ys + x] = z % (i & 1 ? 9 : 14) * (z >> 28 > 7) + (z >> 8) % 4000 / 3999 * 200; }
        int r = Java_X96Dark029_start(&env, 0, (i64)p, w, h, xs, ys, 1, room), n = 0; if (!r) for (int k = 0; k < 8; k++) n = Java_X96Dark029_step(&env, 0, k, 1) + Java_X96Dark029_step(&env, 0, k, 0); printf("%dx%d step %d: %d, %d pixels\n", w, h, xs, r, n); free(p); free(room);
    }
    return 0;
}
