/* Host test for X96_217 GR1 Sabre sharpness x1.15 on LMC's 54-float table (stock values of the 174 lib). */
#include <stdio.h>
#include <math.h>
int x217_sharp_tab(float *t, int on, int milli);
int main(void) {
    float stock[54]; for (int i = 0; i < 54; i++) stock[i] = i % 3 == 0 ? 2.5f + 0.02f * i : i % 3 == 1 ? 0.006f : 0.02f;
    float t[54]; for (int i = 0; i < 54; i++) t[i] = stock[i];
    if (x217_sharp_tab(t, 1, 1150) != 54 || fabsf(t[0] - 2.875f) > 1e-5f || fabsf(t[1] - 0.0069f) > 1e-7f) return 1;
    if (x217_sharp_tab(t, 1, 1150) != 0 || fabsf(t[0] - 2.875f) > 1e-5f) { puts("second GR1 call scaled again"); return 2; }
    t[3] = 3.0f;                                                       /* LMC re-patched one value (lens switch) */
    if (x217_sharp_tab(t, 1, 1150) != 1 || fabsf(t[3] - 3.45f) > 1e-5f || fabsf(t[0] - 2.875f) > 1e-5f) { puts("re-patched value"); return 3; }
    if (x217_sharp_tab(t, 0, 1150) != 54) return 4;
    for (int i = 0; i < 54; i++) if (t[i] != (i == 3 ? 3.0f : stock[i])) { printf("restore %d\n", i); return 5; }
    if (x217_sharp_tab(t, 0, 1150) != 0) return 6;                     /* nothing of ours left */
    t[7] = NAN; if (x217_sharp_tab(t, 1, 1150) != -10) return 7;     /* not the table: untouched */
    { float z[54]; for (int i = 0; i < 54; i++) z[i] = i == 15 ? -1.0f : stock[i]; x217_sharp_tab(z, 0, 1150); x217_sharp_tab(z, 1, 1150); if (z[15] != -1.0f || fabsf(z[0] - 2.875f) > 1e-5f) { puts("level off (-1) must stay"); return 8; } x217_sharp_tab(z, 0, 1150); }
    {   /* X96_219: per-ISO factor while GR1 is on: rescaled from the original, restore still exact */
        float u[54]; for (int i = 0; i < 54; i++) u[i] = i == 9 ? -1.0f : stock[i];
        if (x217_sharp_tab(u, 1, 1150) != 53) { puts("219 first"); return 9; }
        if (x217_sharp_tab(u, 1, 1000) != 53) { puts("219 x1.0 count"); return 10; }
        for (int i = 0; i < 54; i++) if (u[i] != (i == 9 ? -1.0f : stock[i])) { printf("219 x1.0 %d\n", i); return 11; }
        if (x217_sharp_tab(u, 1, 1075) != 53 || fabsf(u[0] - 2.5f * 1.075f) > 1e-5f) { puts("219 x1.075"); return 12; }
        if (x217_sharp_tab(u, 1, 1075) != 0) { puts("219 same factor again"); return 13; }
        if (x217_sharp_tab(u, 1, 1150) != 53 || fabsf(u[0] - 2.875f) > 1e-5f) { puts("219 back to 1.15"); return 14; }
        if (x217_sharp_tab(u, 0, 1150) != 54) { puts("219 restore count"); return 15; }
        for (int i = 0; i < 54; i++) if (u[i] != (i == 9 ? -1.0f : stock[i])) { printf("219 restore %d\n", i); return 16; }
    }
    puts("c217 sharp host test PASS"); return 0;
}
