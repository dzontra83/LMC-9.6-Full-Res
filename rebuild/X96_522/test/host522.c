/* light522.h on made-up small pictures, with the compiler's checks for memory and arithmetic on.
 * cc -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -o host522 host522.c -lm && ./host522 [rounds] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include "../native/light522.h"
static unsigned seed = 1; static float rnd(void) { seed = seed * 1103515245u + 12345u; return (seed >> 8 & 0xffff) / 65536.f; }
static int bad, checks; static void ok(int c, const char *what) { checks++; if (!c) { bad++; printf("WRONG: %s\n", what); } }
static struct tone *make(int w, int h) { struct tone *t = calloc(1, sizeof *t); long n = (long)w * h * 3; t->u = malloc(n * 2); t->r = malloc(n * 2); t->w = w; t->h = h; t->knee = .3f; t->bend = .8f; t->pale = 1; t->air = rnd() < .5f ? .25f : 0; t->bento = 1; t->grain = 6.5f; return t; }
static void gone(struct tone *t) { free(t->u); free(t->r); free(t); }
static pic place(int w, int h, int kind, i16 **mem, long *all) { int p = (int)(rnd() * 40); pic q = {w, h, 1, w + p, 0, 0}; if (kind == 0) q.sc = q.sy * h + (int)(rnd() * 99); else if (kind == 1) { q.sx = 3; q.sy = 3 * w + p; q.sc = 1; } else { q.sc = q.sy; q.sy *= 3; } *all = (long)q.sx * (w - 1) + (long)q.sy * (h - 1) + (long)q.sc * 2 + 1; *mem = malloc(*all * 2); for (long i = 0; i < *all; i++) (*mem)[i] = 0x5a5a; q.p = *mem; return q; }
#define AT(q, x, y, c) (q).p[(long)(x) * (q).sx + (long)(y) * (q).sy + (long)(c) * (q).sc]

int main(int c_, char **v_) {
    int rounds = c_ > 1 ? atoi(v_[1]) : 300, same = 0, changed = 0, gr3 = 0, dark_ = 0;
    for (float a = 1; a < 40; a *= 1.013f) for (float b = .1f; b < 1.01f; b += .1f) { float p = power(a, b), q = powf(a, b); if (fabsf(p - q) > 2e-4f * q) { ok(0, "power"); break; } } ok(1, "power");
    for (int k = 0; k < rounds; k++) {
        int w = 64 + (int)(rnd() * (k % 40 == 0 ? 2200 : 500)), h = 48 + (int)(rnd() * (k % 40 == 0 ? 900 : 400)), kind = k % 3, wild = k % 7 == 0, dark = k % 5 == 1; long n = (long)w * h; struct tone *t = make(w, h); i16 *mv, *ml; long av, al; pic v = place(w, h, kind, &mv, &av), l = place(w, h, kind, &ml, &al);
        float scale = .4f + rnd(), off = rnd() < .5f ? 0 : 60 * rnd(), cx = rnd() * w, cy = rnd() * h, s = 3 + rnd() * w * .3f, top = dark ? .3f : rnd() * 8, slm = .7f + rnd() * .8f; t->gain[0] = 1 + rnd() * 1.7f; t->gain[1] = .7f + rnd() * .5f; t->gain[2] = 1 + rnd() * 2; static const float M[9] = {1.54f, -.47f, -.04f, -.17f, 1.17f, .005f, .1f, -1.08f, 1.96f}; memcpy(t->ccm, M, sizeof M); t->raw = k % 4 != 3;
        t->sw = 17; t->sh = 13; for (int i = 0; i < 17 * 13 * 3; i++) t->shade[i] = 1 + rnd() * .3f; if (k % 11 == 0) t->sw = 0; int bento = k % 4 == 1; if (bento) { t->bento = 1.05f + rnd() * 2.4f; gr3++; } t->grain = 3 + rnd() * 9; float lim[3]; for (int c = 0; c < 3; c++) lim[c] = fminf(t->bento * t->gain[c], 1.7f);
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { float d2 = ((x - cx) * (x - cx) + (y - cy) * (y - cy)) / (s * s), g = (k % 3 == 1 ? .0002f : .03f) + top * expf(-d2), col[3] = {1.3f, 1, .6f}, raw[3], lin[3], press[3]; long i = (long)y * w + x;
            for (int c = 0; c < 3; c++) { raw[c] = fminf(g * col[c] / (t->gain[c] / t->gain[1]), t->bento) * t->gain[c]; if (raw[c] > 1.7f) raw[c] = 1.7f; if (k % 3 == 1) raw[c] += (rnd() - .5f) * 3e-4f; if (wild) raw[c] = rnd() * 3 - .5f; float e = raw[c] * 32766; e = e > 29490 ? 29490 + (e - 29490) / 8 : e; t->r[c * n + i] = (i16)(e > 32767 ? 32767 : e < -32768 ? -32768 : e); press[c] = bento ? t->r[c * n + i] / 32766.f : raw[c]; }
            colour(t, x, y, press, lin); for (int c = 0; c < 3; c++) { float z = lin[c] / t->bento * 16383; AT(l, x, y, c) = (i16)(u16)(z > 65535 ? 65535 : z); float u = 4095 * 1.4f * powf(fminf(lin[c], 1.2f), .45f); if (wild) u = rnd() * 40000 - 5000; t->u[c * n + i] = (i16)(u > 32767 ? 32767 : u); AT(v, x, y, c) = (i16)fminf(4095, fmaxf(0, (float)t->u[c * n + i] * scale - off)); } }
        curve(t, &v); int seen = 0; for (int c = 0; c < 3; c++) for (long i = 0; i < n; i++) seen |= t->u[c * n + i] >= t->over && t->over < 8192;
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { float z[3]; for (int c = 0; c < 3; c++) z[c] = AT(v, x, y, c) * slm; for (int c = 0; c < 3; c++) AT(v, x, y, c) = (i16)fminf(4095, z[c]); }
        i16 *was = malloc(av * 2); memcpy(was, mv, av * 2); int limit = 0, white = 0; for (long i = 0; i < n; i++) for (int c = 0; c < 3; c++) limit |= t->raw && (light(t->r[c * n + i]) >= .9f * lim[c] || bento && t->r[c * n + i] > PRESSED); for (int c = 0; c < 3; c++) for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) white |= AT(v, x, y, c) >= 4095;
        int got = soften(t, &v, k % 13 == 5 ? 0 : &l, slm), differ = 0, gap = 0, range = 1; unsigned char *used = calloc(av, 1); for (int c = 0; c < 3; c++) for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { long i = (long)x * v.sx + (long)y * v.sy + (long)c * v.sc; used[i] = 1; if (mv[i] < 0 || mv[i] > 4095) range = 0; }
        for (long i = 0; i < av; i++) if (mv[i] != was[i]) { differ++; if (!used[i]) gap++; } ok(range, "0 .. 4095"); ok(!gap, "the gaps between the rows stay"); if (!white && !limit && !seen) { ok(!differ && !got, "nothing over white: nothing changed"); same++; } if (!got) ok(!differ, "says nothing changed"); if (differ) changed++;
        if (t->raw) {                                                                  /* the dark places after it */
            memcpy(was, mv, av * 2); int d = quiet(t, &v), more = 0, bright = 0, grey = 0, lum = 0; range = 1; gap = 0; float s_ = t->grain; for (long i = 0; i < av; i++) if (mv[i] != was[i] && !used[i]) gap++;
            for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { long i = (long)y * w + x; int same_ = 1; float a[3], b[3]; for (int c = 0; c < 3; c++) { long j = (long)x * v.sx + (long)y * v.sy + (long)c * v.sc; a[c] = was[j]; b[c] = mv[j]; if (mv[j] < 0 || mv[j] > 4095) range = 0; same_ &= was[j] == mv[j]; }
                if (same_) continue; more++; if ((77 * t->r[i] + 150 * t->r[n + i] + 29 * t->r[2 * n + i]) / 256.f > 2.7f * s_ + 2) bright++; if (a[0] == a[1] && a[1] == a[2]) grey++; if (fabsf(luma(a) - luma(b)) > .75f + .01f * luma(a)) lum++; }
            ok(range, "dark places: 0 .. 4095"); ok(!gap, "dark places: the gaps stay"); ok(more == d, "dark places: counted right"); ok(!bright, "dark places: places with light in the RAW stay as they are"); ok(!grey, "dark places: grey stays"); ok(!lum, "dark places: the brightness stays"); if (more) dark_++;
        }
        free(used); free(was); free(mv); free(ml); gone(t);
    }
    /* a lamp on a wall: from the middle outwards never brighter, no step of more than 6 % from one place to the next */
    for (int k = 0; k < 12; k++) { int w = 512, h = 384; struct tone *t = make(w, h); i16 *mv, *ml; long av, al, n = (long)w * h; pic v = place(w, h, 0, &mv, &av), l = place(w, h, 0, &ml, &al); t->raw = 1; float peak = .25f * powf(1.45f, k); t->gain[0] = 1.407f; t->gain[1] = .909f; t->gain[2] = 2.363f; static const float M[9] = {1.54f, -.47f, -.04f, -.17f, 1.17f, .005f, .1f, -1.08f, 1.96f}; memcpy(t->ccm, M, sizeof M); t->sw = 0;
        for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) { float g = .02f + peak * expf(-((x - 256.f) * (x - 256.f) + (y - 192.f) * (y - 192.f)) / (2 * 40 * 40)), col[3] = {.83f, 1.1f, .23f}, q[3], o[3]; long i = (long)y * w + x; for (int c = 0; c < 3; c++) { q[c] = fminf(g * col[c], 1) * t->gain[c]; float e = q[c] * 32766; t->r[c * n + i] = (i16)fminf(32767, e > 29490 ? 29490 + (e - 29490) / 8 : e); } colour(t, x, y, q, o); float m = max3(o), z = m > .5f ? (.5f + .45f * (1 - expf(-(m - .5f) / .45f))) / m : 1; for (int c = 0; c < 3; c++) { AT(l, x, y, c) = (i16)(u16)(o[c] * z * 16383); float u = 5920 * powf(o[c] * z + 1e-6f, .5f); t->u[c * n + i] = (i16)fminf(8191, u); AT(v, x, y, c) = (i16)fminf(4095, u * .78f); } }
        curve(t, &v); soften(t, &v, &l, 1); float a0 = 0; int up = 0, jump = 0; for (int x = 256; x < 480; x++) { float o[3]; for (int c = 0; c < 3; c++) o[c] = AT(v, x, 192, c); float y = luma(o); if (x > 256) { if (y > a0 * 1.012f + 6) up++; if (y < a0 * .94f - 6) jump++; } a0 = y; } if (up || jump) printf("lamp %.2f: brighter outwards %d, steps %d\n", peak, up, jump); ok(!up, "a lamp gets darker outwards"); ok(!jump, "a lamp has no edge"); free(mv); free(ml); gone(t); }
    printf("%d pictures (%d as GR3), %d with changes, %d with nothing over white, %d with dark places changed; %d checks, %d wrong\n", rounds, gr3, changed, same, dark_, checks, bad); return bad != 0;
}
