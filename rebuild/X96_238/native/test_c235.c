/* Host test for X96_235 (eglCreateContext priority): attribute rewrite, window configs kept, existing priority kept,
 * no extension, retry without priority, granted priority readback. Build: cc -DX96_HOSTTEST test_c235.c x217gl.c */
#include <stdio.h>
#include <string.h>
typedef void *D; typedef void *C; typedef int I;
void x235_test_set(void *ecc, void *ech, void *eqs, void *eqc);
C x235_test_cc(D d, C cfg, C share, const I *at);
unsigned x235_test_ch(D d, const I *at, C *cf, I n, I *num);
extern int x217_st[24]; extern int x235_on;
static I last[140]; static int nlast, calls, failprio; static const char *ext;
static C ecc(D d, C cfg, C sh, const I *at) {
    (void)d; (void)cfg; (void)sh; calls++; nlast = 0;
    if (at) while (nlast < 138 && at[nlast] != 0x3038) { last[nlast] = at[nlast]; nlast++; }
    for (int i = 0; i < nlast; i += 2) if (at[i] == 0x3100 && failprio) return 0;
    return (C)0x1234;
}
static C cfgs[2] = {(C)0xa1, (C)0xa2};
static unsigned ech(D d, const I *at, C *cf, I n, I *num) { (void)d; (void)at; for (int i = 0; i < n && i < 2; i++) cf[i] = cfgs[i]; *num = n < 2 ? n : 2; return 1; }
static const char *eqs(D d, I nm) { (void)d; return nm == 0x3055 ? ext : 0; }
static unsigned eqc(D d, C c, I a, I *v) { (void)d; (void)c; if (a != 0x3100) return 0; *v = 0x3103; return 1; }
static int has(I a, I v) { for (int i = 0; i < nlast; i += 2) if (last[i] == a && last[i + 1] == v) return 1; return 0; }
int main(void) {
    x235_test_set((void *)ecc, (void *)ech, (void *)eqs, (void *)eqc);
    ext = "EGL_KHR_image_base EGL_IMG_context_priority EGL_KHR_fence_sync";
    I gles3[] = {0x3098, 3, 0x3038};
    x235_on = 0; calls = 0; x235_test_cc(0, (C)0xb0, 0, gles3);
    if (calls != 1 || has(0x3100, 0x3103)) { puts("off must pass through"); return 1; }
    x235_on = 1; calls = 0;
    if (x235_test_cc(0, (C)0xb0, 0, gles3) != (C)0x1234 || calls != 1 || nlast != 4 || !has(0x3098, 3) || !has(0x3100, 0x3103)) { puts("LOW not appended"); return 2; }
    if (x217_st[17] != 1 || x217_st[22] != 0x3103 || x217_st[20] != 1) { puts("counters"); return 3; }
    x235_test_cc(0, 0, 0, 0);
    if (nlast != 2 || !has(0x3100, 0x3103)) { puts("NULL attrib list"); return 4; }
    I pr[] = {0x3098, 3, 0x3100, 0x3101, 0x3038};
    x235_test_cc(0, (C)0xb0, 0, pr);
    if (!has(0x3100, 0x3101) || has(0x3100, 0x3103) || x217_st[23] != 1) { puts("existing priority must be kept"); return 5; }
    I win[] = {0x3033, 0x0005, 0x3024, 8, 0x3038}; C got[2]; I num = 0;
    x235_test_ch(0, win, got, 2, &num);
    I pb[] = {0x3033, 0x0001, 0x3038};
    cfgs[0] = (C)0xc1; cfgs[1] = (C)0xc2; x235_test_ch(0, pb, got, 2, &num);
    x235_test_cc(0, (C)0xa2, 0, gles3);
    if (has(0x3100, 0x3103) || x217_st[18] != 1) { puts("window config must keep attributes"); return 6; }
    x235_test_cc(0, (C)0xc1, 0, gles3);
    if (!has(0x3100, 0x3103)) { puts("pbuffer config must be lowered"); return 7; }
    failprio = 1; calls = 0;
    if (x235_test_cc(0, (C)0xc1, 0, gles3) != (C)0x1234 || calls != 2 || has(0x3100, 0x3103) || x217_st[19] != 1) { puts("retry without priority"); return 8; }
    failprio = 0; ext = "EGL_KHR_image_base"; calls = 0;
    x235_test_cc(0, (C)0xc1, 0, gles3);
    if (calls != 1 || has(0x3100, 0x3103) || x217_st[20] != 0) { puts("no extension must pass through"); return 9; }
    I lng[140]; for (int i = 0; i < 138; i += 2) { lng[i] = 0x3200 + i; lng[i + 1] = 1; } lng[138] = 0x3038; ext = "EGL_IMG_context_priority";
    x235_test_cc(0, (C)0xc1, 0, lng);
    if (has(0x3100, 0x3103) || nlast != 138) { puts("over-long list must pass through"); return 10; }
    printf("test_c235 OK: calls=%d lowered=%d window=%d retried=%d hadPrio=%d\n", x217_st[16], x217_st[17], x217_st[18], x217_st[19], x217_st[23]);
    return 0;
}
