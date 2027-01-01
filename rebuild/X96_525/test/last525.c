/* GCam's own last merge step with and without 525, run by the ARM64 interpreter of X96_523/test/finish: the call at the end of the merge (0x348cdd4) with the registers and the stack it has there. Both libraries come out of the APK.
 *   GCAM=libgcastartup.so ARM=libx96res525.so ./last525 PICTURE W H FRAMES       PICTURE: W x H x 4 half floats (red, green, blue, share of the frames)
 * GCam's step starts at a red pixel: with three of the four patterns its photo lies one pixel further in the merged picture, across, down or both; found here with a ramp.
 * 1 a changed word, no write access: no, and nothing changed; 2 Bayer, switched off, never switched on: bit for bit GCam's; 3 quad: the picture as res525.h makes it on this computer, GCam's demosaic nowhere, places that stand still as GCam gives them;
 * 4 every register that a function must keep, the stack; 5 no memory, a picture of another kind; 6 the log */
#define LIBONLY 1
#include "finish.c"
#include "../native/res525.h"
static u64 S_on5, S_say5; static char said_[1024]; static int texts; static int W, H, N; static size_t n4;
static void h_stop(cpu *p) { p->pc = a64_ret; } static void h_str(cpu *p) { strncpy(said_, (char *)p->x[1], sizeof said_ - 1); texts++; p->x[0] = p->x[1]; }
static int deny = -1, asked, mapped5; static void sys5(cpu *p) { if (p->x[8] == 226 && asked++ == deny) { p->x[0] = (u64)-13; return; } if (p->x[8] == 222) { if (deny == 100) { p->x[0] = (u64)-12; return; } mapped5++; } if (p->x[8] == 215) mapped5--; sysc(p); }
static int on(int yes) { u64 x[4] = {0, 0, BASE, yes}; return arm_call(S_on5, x, 4); }
static char *say(void) { static u64 table[232], env; table[167] = BASE + 0x100; env = (u64)table; said_[0] = 0; P.x[0] = (u64)&env; P.x[1] = 0; P.x[31] = (u64)stk + (16 << 20) - 4096; if (a64_run(&P, BASE2 + S_say5)) { printf("say stopped: %s\n", a64_why); exit(3); } return P.x[0] ? said_ : 0; }
static u64 sum(const void *q_, size_t n) { u64 h = 1469598103934665603ull; const u8 *q = q_; for (size_t i = 0; i < n; i++) h = (h ^ q[i]) * 1099511628211ull; return h; }
static hb mk3(void *h, int code, int bits, int n, int a, int b, int c, int sa, int sb, int sc) { hb r; memset(&r, 0, sizeof r); r.b.host = h; r.b.code = code; r.b.bits = bits; r.b.lanes = 1; r.b.dims = n; int e[3] = {a, b, c}, s[3] = {sa, sb, sc}; for (int i = 0; i < n; i++) { r.d[i].extent = e[i]; r.d[i].stride = s[i]; } return r; }
static u16 *out, *mask, *pic, *src; static u64 steps; static int kept_wrong;
/** the call. pattern: as in the sensor's data, kind: 1 a picture of another kind; -> what the function gave */
static int call(int pattern, int kind) {
    static u8 ctx[4096] __attribute__((aligned(64))), meta[0x200]; static float set[16] = {.25f, 4, .001f, .02f, 3, 1.5f, 3, 4}, gain[4] = {.7069f, 1, .3861f, 1}, black[4] = {1024, 1024, 1024, 0}; static hb a; a = mk3(pic, 1, kind == 1 ? 32 : 16, 3, W, H, 4, 4, 4 * W, 1); a.b.d = a.d; memcpy(pic, src, n4 * 2); memset(out, 0, n4 * 2); memset(mask, 0, n4 / 8);
    static u64 I[10], M[10]; memset(I, 0, sizeof I); memset(M, 0, sizeof M); I[0] = (u64)out; I[2] = W; I[3] = 1; I[5] = H; I[6] = W; I[8] = 3; I[9] = (u64)W * H; M[0] = (u64)mask; M[2] = W / 4; M[3] = 1; M[5] = H / 4; M[6] = W / 4; *(int *)(meta + 0x164) = pattern;
    u64 sp = (u64)stk + (16 << 20) - 0x2000; u64 *f = (u64 *)sp; for (int i = 0; i < 0x200; i++) f[i] = 0x5a5a000000000000ull + i; f[0] = (u64)I; f[1] = (u64)M; f[2] = 0; f[0xe8 / 8] = (u64)meta; u64 before = sum((void *)sp, 0x1000);
    for (int i = 0; i < 31; i++) P.x[i] = 0x1111111100000000ull + i; for (int i = 0; i < 32; i++) P.v[i].d[0] = 0x2222222200000000ull + i; P.x[0] = (u64)ctx; P.x[1] = (u64)set; P.x[2] = pattern > 4 ? pattern - 4 : pattern; P.x[3] = N; P.x[4] = (u64)gain; P.x[5] = (u64)black; P.x[6] = 16368; P.x[7] = (u64)&a; P.v[0].fs[0] = .5f; P.v[1].fs[0] = 1; P.x[31] = sp;
    u64 s0 = P.steps; if (a64_run(&P, BASE + 0x348cdd4)) { printf("stopped: %s at %llx\n", a64_why, (unsigned long long)(a64_where - (a64_where >= BASE2 ? BASE2 : BASE))); exit(3); } steps = P.steps - s0;
    for (int i = 19; i < 30; i++) kept_wrong += P.x[i] != 0x1111111100000000ull + i; for (int i = 8; i < 16; i++) kept_wrong += P.v[i].d[0] != 0x2222222200000000ull + i; kept_wrong += P.x[31] != sp || sum((void *)sp, 0x1000) != before; return (int)P.x[0];
}
static int DX[9], DY[9];
/** one pixel further, by the pattern: a picture that gets brighter across (red) and down (green) */
static int ramp(int pattern) { u16 *k = src; src = aligned_alloc(64, n4 * 2); half *z = (half *)src; for (int y = 0; y < H; y++) for (int x = 0; x < W; x++, z += 4) { z[0] = x / 1024.f; z[1] = y / 1024.f; z[2] = .25f; z[3] = 1; } int r = call(pattern, 0), x = 64, y = 48; size_t i = (size_t)y * W + x; free(src); src = k;
    DX[pattern] = (int)lround((out[i] - 1024) / (.7069 * 15344 / 1024)) - x; DY[pattern] = (int)lround((out[i + (size_t)W * H] - 1024) / (15344 / 1024.)) - y; return r == 1 && DX[pattern] >= 0 && DX[pattern] < 2 && DY[pattern] >= 0 && DY[pattern] < 2; }
struct got { u16 *o, *m, *p; int r; }; static struct got keep5(int r) { struct got g = {malloc(n4 * 2), malloc(n4 / 8), malloc(n4 * 2), r}; memcpy(g.o, out, n4 / 4 * 3 * 2); memcpy(g.m, mask, n4 / 8); memcpy(g.p, pic, n4 * 2); return g; }
static int alike(struct got a, struct got b) { return a.r == b.r && !memcmp(a.o, b.o, n4 / 4 * 3 * 2) && !memcmp(a.m, b.m, n4 / 8) && !memcmp(a.p, b.p, n4 * 2); }
#define SAY(ok, ...) do { int k_ = !!(ok); bad += !k_; printf(k_ ? "ok    " : "WRONG "); printf(__VA_ARGS__); printf("\n"); } while (0)
int main(int c, char **v) {
    setvbuf(stdout, 0, _IOLBF, 0); int bad = 0; W = atoi(v[2]); H = atoi(v[3]); N = atoi(v[4]); n4 = (size_t)W * H * 4; src = aligned_alloc(64, n4 * 2); pic = aligned_alloc(64, n4 * 2); out = aligned_alloc(64, n4 * 2); mask = aligned_alloc(64, n4 / 8 + 4096); FILE *f = fopen(v[1], "rb"); if (!f || fread(src, 2, n4, f) != n4) return 2; fclose(f);
    boot(); a64_sys = sys5; if (!elf_load(getenv("ARM"), BASE2)) return 5; S_on5 = sym2("Java_X96Res525_on"); S_say5 = sym2("Java_X96Res525_say"); a64_hook(BASE + 0x348cdd8, h_stop); a64_hook(BASE + 0x100, h_str); mprotect((void *)(BASE + 0x3480000), 0x20000, 3);
    u8 *code = (u8 *)(BASE + 0x3480000); u64 h0 = sum(code, 0x20000); quiet = 1;
    int fine = 1; for (int p = 1; p < 9; p++) fine &= ramp(p); struct got g7 = keep5(call(7, 0)), g1 = keep5(call(1, 0)); u64 s7 = steps; SAY(fine && g7.r == 1 && g1.r == 1, "GCam's own call works here: %.0f instructions a pixel; its photo starts, quad patterns 5 to 8, at pixel (%d %d) (%d %d) (%d %d) (%d %d)", s7 / (double)(W * H), DX[5], DY[5], DX[6], DY[6], DX[7], DY[7], DX[8], DY[8]);
    /* 1 */
    static const u32 T[] = {0x348cb68, 0x348cb78, 0x348cd78, 0x348cdd0, 0x348cdd4, 0x34966e0, 0x349670c, 0x3496890, 0x3496898, 0x349696c, 0x3496b94, 0x3496bc8, 0x3496bd4, 0x5a7fef0}; int cases = 0, wrong = 0; mprotect((void *)(BASE + 0x5a7f000), 0x1000, 3);
    for (unsigned i = 0; i < sizeof T / 4; i++) { u32 *w = (u32 *)(BASE + T[i]), old = *w; *w = old ^ 1; u64 h1 = sum(code, 0x20000); int r = on(1); cases++; if (r >= 0 || sum(code, 0x20000) != h1) { printf("word %x: gives %d\n", T[i], r); wrong++; } *w = old; }
    for (int d = 0; d < 2; d++) { deny = d; asked = 0; int r = on(1); cases++; if (r >= 0 || sum(code, 0x20000) != h0) { printf("denied %d: gives %d\n", d, r); wrong++; } } deny = -1; { u64 z[4] = {0, 0, 0, 1}; cases++; wrong += arm_call(S_on5, z, 4) >= 0; } SAY(!wrong, "1. a changed word, no write access: %d cases, no and nothing changed", cases);
    /* 2 */
    int r1 = on(0); u32 *cw = (u32 *)code; int words = 0; { static u32 was[0x8000]; (void)was; } struct got a = keep5(call(7, 0)); SAY(r1 == 1 && alike(a, g7), "2. in place but switched off, quad: bit for bit GCam's"); SAY(!say(), "   nothing for the log"); int r2 = on(1); wrong = 0; for (int p = 1; p < 5; p++) { struct got b = keep5(call(p, 0)); on(0); struct got d = keep5(call(p, 0)); on(1); wrong += !alike(b, d); } wrong += !alike(keep5(call(1, 0)), g1); SAY(r2 == 2 && !wrong, "   switched on, the four Bayer patterns (SR, 12 MP): bit for bit GCam's"); SAY(!say(), "   nothing for the log"); (void)cw; (void)words;
    /* 3 */
    struct got q = keep5(call(7, 0)); u64 sq = steps; char *t = say(); char line[1024]; strcpy(line, t ? t : "(nothing)");
    { half *z = malloc(n4 * 2); memcpy(z, src, n4 * 2); float top[3] = {.95f / .7069f, .95f, .95f / .3861f}; struct merged m = {z, W, H, 4L * W, N, {top[0], top[1], top[2]}, grain525(1), 0, 0}; limits525(&m); struct count525 ct = {0, 0}; int bands = (H + HIGH525 - 1) / HIGH525; float *edge = calloc((bands + 1) * edge525(W), 4), *room = calloc(room525(W), 4);
      for (int i = 0; i <= bands; i++) border525(&m, i, edge, room); for (int i = 0; i < bands; i++) band525(&m, i, edge, room, &ct); double worst = 0; long same = 0; for (size_t i = 0; i < n4; i++) { double e = fabs((double)((half *)q.p)[i] - (double)z[i]); same += e == 0; if (e > worst) worst = e; }
      SAY(q.r == 1 && worst < 2e-3, "3. quad: the merged picture as res525.h makes it here: %.1f %% the same half float, biggest difference %.5f (white 1); colour made new in %.1f %%, under 4 frames %.1f %%", 100. * same / n4, worst, 100. * ct.calm / (W * (double)H), 100. * ct.few / (W * (double)H));
      /* GCam's own function on that picture, told not to demosaic: the settings 525 hands over */
      long off = 0, still = 0, moved = 0, changed = 0; float g[3] = {.7069f, 1, .3861f}; double far = 0; for (int p = 5; p < 9; p++) { on(0); struct got t0 = keep5(call(p, 0)); on(1); struct got t1 = keep5(call(p, 0)); say(); wrong |= memcmp(t1.p, q.p, n4 * 2) != 0; for (int y = 0; y < H - 1; y++) for (int x = 0; x < W - 1; x++) { size_t i = (size_t)y * W + x, j = i + DY[p] * W + DX[p]; float s = ((half *)src)[4 * j + 3]; for (int k = 0; k < 3; k++) { int o = t1.o[i + (size_t)k * W * H], w = t0.o[i + (size_t)k * W * H]; double e = fabs((double)((half *)q.p)[4 * j + k] * g[k] * 15344 + 1024 - o); if (e > far) far = e; off += e > 3; if (s * N >= m.none) { still++; changed += o != w; } else moved += o != w; } } }
      SAY(!off && !wrong, "   the photo's RAW is that picture and nothing else, no demosaic, all four quad patterns: biggest difference %.1f of 16368", far); SAY(still && !changed, "   places with %.0f frames and more (%.1f %%): bit for bit as GCam gives them today; %ld values elsewhere changed", m.none, still / 12. / (W * (double)H) * 100, moved);
      double wm = 0; long cells = 0, less = 0; for (int y = 2; y < H / 4 - 2; y++) for (int x = 2; x < W / 4 - 2; x++) { double lo = 9, hi = 0; for (int b = -6; b < 10; b++) for (int d = -6; d < 10; d++) { double v = ((half *)q.p)[4 * ((size_t)(4 * y + b) * W + 4 * x + d) + 3]; if (v < lo) lo = v; if (v > hi) hi = v; } if (hi > lo * 1.01) continue; double e = fabs(q.m[y * (W / 4) + x] * lo / 256 - 1); if (e > wm) wm = e; cells++; less += q.m[y * (W / 4) + x] > g7.m[y * (W / 4) + x] * 1.1; }
      SAY(wm < .02 && less > 100, "   GCam's map for the finish: 256 / share of the frames, off by %.1f %% at most in %ld even places; in %ld of them it takes out more grain now", wm * 100, cells, less); }
    printf("      cost: %.0f instructions a pixel more here\n", (sq - (double)s7) / (W * (double)H));
    /* 4 */
    SAY(!kept_wrong, "4. all registers a function must keep and the caller's stack are as before"); SAY(!mapped5, "   all memory given back");
    /* 5 */
    deny = 100; struct got z = keep5(call(7, 0)); deny = -1; char *u = say(); SAY(z.r == 1 && !memcmp(z.p, src, n4 * 2) && u && strstr(u, "no memory"), "5. no memory: the colours as merged, no demosaic; the log: %s", u ? u : "(nothing)");
    /* 6 */
    printf("      %s\n", line); SAY(strstr(line, "frames") && strstr(line, "% of the photo") && strstr(line, "ms"), "6. the log line"); for (int i = 0; i < 11; i++) call(7, 0); int k = 0; while (say()) k++; SAY(k == 8 && !say(), "   eleven photos without a question: the last %d are told", k); on(0); SAY(alike(keep5(call(7, 0)), g7), "   switched off again: GCam's"); 
    printf(bad ? "WRONG: %d\n" : "all right\n", bad); return bad != 0;
}
