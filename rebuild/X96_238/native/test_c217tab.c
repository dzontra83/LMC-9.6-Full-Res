/* Host test: X96_217 finds the Sabre Sharp Tuning table by shape in a real libgcastartup.so (argv[1]), uniquely. */
#include <stdio.h>
#include <stdlib.h>
int x217_findtab(const unsigned char *m, unsigned long long len);
int main(int c, char **v) {
    FILE *f = fopen(v[1], "rb"); if (!f) return 9; fseek(f, 0, 2); long n = ftell(f); fseek(f, 0, 0);
    unsigned char *b = malloc(n); if (fread(b, 1, n, f) != (size_t)n) return 9; fclose(f);
    int o = x217_findtab(b, n); printf("table at 0x%x\n", o);
    if (o < 0) return 1;
    int o2 = x217_findtab(b + o + 4, n - o - 4); printf("next match after it: %d\n", o2);
    if (o2 >= 0) return 2;
    puts("c217 table search PASS"); return 0;
}
