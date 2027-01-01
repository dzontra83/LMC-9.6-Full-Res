/* the cloud step (libx96fin507.so out of the APK, ARM64) in the interpreter beside the same source for this computer: ARM=libx96fin507.so ./cloud IN.rgb W H SKY > what differs. IN: 8 bits, three colours. SKY: as X96Fine507 hands it over (strength, from bit 8 on the sun) */
#define LIBONLY 1
#include "finish.c"
/* ../../native/fin523.c, compiled for this computer */
int Java_X96Fine507_start(void *, void *, long long, int, int, int, int, int, int, int, void *), Java_X96Fine507_step(void *, void *, int, int), Java_X96Fine507_said(void *, void *, int);
int main(int c, char **v) {
    int w = atoi(v[2]), h = atoi(v[3]), sky_ = strtol(v[4], 0, 0); size_t n = (size_t)w * h * 3; u8 *a = aligned_alloc(64, n + 64), *b = aligned_alloc(64, n + 64); FILE *f = fopen(v[1], "rb"); if (!f || fread(a, 1, n, f) != n) return 2; fclose(f); u8 *was = malloc(n); memcpy(was, a, n); memcpy(b, a, n);
    sys_init(); stk = aligned_alloc(4096, 16 << 20); a64_sys = sysc; if (!elf_load(getenv("ARM"), BASE2)) return 5; u64 S = sym2("Java_X96Fine507_start"), T = sym2("Java_X96Fine507_step"), Q = sym2("Java_X96Fine507_said"); u64 sp = (u64)stk + (16 << 20) - 4096;
    for (int i = 0; i < 31; i++) P.x[i] = 0; P.x[2] = (u64)a; P.x[3] = w; P.x[4] = h; P.x[5] = 3; P.x[6] = 3 * w; P.x[7] = 1; sp -= 64; int *st = (int *)sp; st[0] = -1; st[2] = sky_; *(u64 *)(sp + 16) = 0; P.x[31] = sp; int e = a64_run(&P, BASE2 + S); if (e || (int)P.x[0]) { printf("start: %s, gave %d\n", e ? a64_why : "", (int)P.x[0]); return 3; }
    for (int k = 0; k < 2; k++) { u64 x[4] = {0, 0, 3, k}; arm_call(T, x, 4); } u64 q[3] = {0, 0, 2}; int na = arm_call(Q, q, 3);
    if (Java_X96Fine507_start(0, 0, (long long)(size_t)b, w, h, 3, 3 * w, 1, -1, sky_, 0)) return 4; Java_X96Fine507_step(0, 0, 3, 0); Java_X96Fine507_step(0, 0, 3, 1); int nb = Java_X96Fine507_said(0, 0, 2);
    size_t d = 0, ch = 0; int most = 0; for (size_t i = 0; i < n; i++) { int x = a[i] - b[i]; x = x < 0 ? -x : x; d += x != 0; ch += a[i] != was[i]; if (x > most) most = x; } printf("%zu of %zu values changed by the step; ARM against this computer: %zu differ, at most by %d; places %d and %d\n", ch, n, d, most, na, nb);
    if (c > 5) { f = fopen(v[5], "wb"); fwrite(a, 1, n, f); fclose(f); } return most > 1 || d > n / 500; }
