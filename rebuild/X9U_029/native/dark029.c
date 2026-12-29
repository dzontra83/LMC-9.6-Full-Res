/* X9U_029 (own code): the darkest places of a finished 50 MP night picture. DB, 28 Dec, 21:40: "Strange patches", "it is not regular noise". What is there has no more than a few of 255 steps of brightness, the grain of the
 * picture is stronger than that, and everything below black is cut off: grain is left where a place is by chance a little above black, round spots of some 20 pixels, and nothing at all next to them.
 *  1. cells of 8 x 8 pixels: mean colour, and how much neighbours in it differ (the grain).
 *  2. the means are smoothed over their surroundings, four times, wider each time (up to 130 pixels); a neighbour that is brighter, darker or of another colour by more than the grain can make does not count, so edges stay.
 *  3. where the smoothed brightness is under 12 of 255 (all of it under 5), the grain is strong against it a pixel becomes the smoothed colour. Fractions are spread by chance over the pixels, so there are no steps.
 *     Cells with a part of a light in them (over 40, six such pixels together with the cells around) keep all their pixels.
 * Brighter places, dark places without such grain: not one pixel changes. Two halves at the same time, room comes from the caller. */
typedef unsigned char u8; typedef unsigned u32; typedef long long i64;
#define JNI(t, n) __attribute__((visibility("default"))) t Java_X96Dark029_##n
#define C 8
#define CW 1024                                                                /* cells in a row, at most */
#define MARK 32                                                                /* of 65536: threshold of the weight */
static struct { u8 *p; int w, h, xs, ys, cw, ch, from; float *g[2][3], *d[2]; } J;   /* g: means (r g b) before and after a pass; d: grain, then the weight */
static inline float ramp(float x, float a, float b) { float t = (x - a) / (b - a); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
static inline int cl(int x, int n) { return x < 0 ? 0 : x >= n ? n - 1 : x; }

/** means and grain of the cells of rows a to b -> how many are dark */
static int cells(int a, int b) {
    int n = 0; const int xs = J.xs;
    for (int y = a; y < b; y++) for (int x = 0; x < J.cw; x++) {
        const u8 *q = J.p + (i64)y * C * J.ys + (i64)x * C * xs; int r = 0, g = 0, l = 0, d = 0;
        for (int j = 0; j < C; j++, q += J.ys) { int o = 0; for (int i = 0; i < C; i++) { const int R = q[i * xs], G = q[i * xs + 1], B = q[i * xs + 2], v = 77 * R + 150 * G + 29 * B; r += R; g += G; l += B; if (i) d += v > o ? v - o : o - v; o = v; } }
        const int k = y * CW + x; const float R = r / 64.f, G = g / 64.f, B = l / 64.f; J.g[0][0][k] = R; J.g[0][1][k] = G; J.g[0][2][k] = B; J.d[0][k] = d / (56.f * 256); n += .3f * R + .59f * G + .11f * B < 12;
    }
    return n;
}

/** pass k: 5 x 5 cells, 2^k apart, from g[k & 1] to the other; the first three also the grain */
static void smooth(int k, int a, int b) {
    static const float K[3] = {.375f, .25f, .0625f}; static const float P[4] = {1, .7f, .49f, .343f}; const int s = 1 << k, w = J.cw, h = J.ch; float **f = J.g[k & 1], **t = J.g[~k & 1];
    for (int y = a; y < b; y++) {
        float *restrict R = t[0] + y * CW, *restrict G = t[1] + y * CW, *restrict B = t[2] + y * CW, *restrict E = J.d[~k & 1] + y * CW; const float *restrict r0 = f[0] + y * CW, *restrict g0 = f[1] + y * CW, *restrict b0 = f[2] + y * CW;
        float T[CW], n[CW]; for (int x = 0; x < w; x++) { const float Y = .3f * r0[x] + .59f * g0[x] + .11f * b0[x]; float c = 1.6f - .12f * Y; c = c > .7f ? c : .7f; c *= 2 * P[k]; c = c > .35f ? c : .35f; if (k < 2) { const float m = (k ? .3f : .5f) * J.d[k & 1][y * CW + x]; c = c > m ? c : m; } T[x] = 1 / (24 * c * c); R[x] = G[x] = B[x] = n[x] = 0; if (k < 3) E[x] = 0; }
        for (int j = -2; j <= 2; j++) for (int i = -2; i <= 2; i++) {
            const int yy = cl(y + j * s, h), dx = i * s; const float q = K[i < 0 ? -i : i] * K[j < 0 ? -j : j], *restrict r = f[0] + yy * CW, *restrict g = f[1] + yy * CW, *restrict l = f[2] + yy * CW, *restrict e = J.d[k & 1] + yy * CW; const int lo = dx < 0 ? -dx : 0, hi = dx > 0 ? w - dx : w;
#define ONE(xx) { const float dr = r[xx] - r0[x], dg = g[xx] - g0[x], db = l[xx] - b0[x]; float z = 1 - (dr * dr + dg * dg + db * db) * T[x]; z = z > 0 ? z : 0; z *= z; z *= z * q; R[x] += z * r[xx]; G[x] += z * g[xx]; B[x] += z * l[xx]; n[x] += z; }
            for (int x = 0; x < lo; x++) ONE(0) for (int x = lo; x < hi; x++) ONE(x + dx) for (int x = hi; x < w; x++) ONE(w - 1)
            if (k < 3) for (int x = 0; x < w; x++) E[x] += q * e[cl(x + dx, w)];
        }
        for (int x = 0; x < w; x++) { const float z = 1 / n[x]; R[x] *= z; G[x] *= z; B[x] *= z; }                                  /* its own place always counts, n > 0 */
    }
}

/** how much of the smoothed colour the cells of rows a to b take; how many of their pixels are over 40 (in a plane that is free now) */
static int weight(int a, int b) {
    int n = 0; for (int y = a; y < b; y++) for (int x = 0; x < J.cw; x++) {
        const int k = y * CW + x; const float Y = .3f * J.g[0][0][k] + .59f * J.g[0][1][k] + .11f * J.g[0][2][k], e = J.d[1][k], w = (1 - ramp(Y, 5, 12)) * ramp(e, .3f * Y, .1f + .6f * Y); int top = 0;
        const u8 *q = J.p + (i64)y * C * J.ys + (i64)x * C * J.xs; for (int j = 0; j < C; j++, q += J.ys) for (int i = 0; i < C; i++) { const u8 *s = q + i * J.xs; top += 77 * s[0] + 150 * s[1] + 29 * s[2] > 40 * 256; }
        J.d[0][k] = w; J.g[1][0][k] = top; n += w > .1f;
    }
    return n;
}
/** cells with a part of a light: 1 in another free plane */
static int lights(int a, int b) {
    const float *c = J.g[1][0]; int n = 0; for (int y = a; y < b; y++) for (int x = 0; x < J.cw; x++) {
        const int k = y * CW + x; float s = 0; if (c[k] > 0) for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) s += c[cl(y + j, J.ch) * CW + cl(x + i, J.cw)]; J.g[1][1][k] = s > 5; n += s > 5;
    }
    return n;
}

/** the pixels of cell rows a to b; the last ones go on to the edge of the picture */
static int apply(int a, int b) {
    u32 z[16]; for (int i = 0; i < 16; i++) z[i] = (88172645u + 7919u * (u32)a) * (2u * (u32)i + 1) | 1u; int n = 0; const int xs = J.xs, w = J.cw; const int y1 = b == J.ch ? J.h : b * C;
    for (int y = a * C; y < y1; y++) {
        const float v = (y + .5f) / C - .5f; const int k = v < 0 ? -1 : (int)v, u0 = cl(k, J.ch) * CW, u1 = cl(k + 1, J.ch) * CW; const float fy = v - k; float q[4][CW + 1]; int any = 0;
        const float *D = J.d[0]; for (int x = 0; x < w; x++) any |= D[u0 + x] > 0 | D[u1 + x] > 0;
        if (!any) continue;
        for (int c = 0; c < 4; c++) { const float *s = c < 3 ? J.g[0][c] : D; for (int x = 0; x < w; x++) q[c][x] = s[u0 + x] + fy * (s[u1 + x] - s[u0 + x]); q[c][w] = q[c][w - 1]; }
        u8 *o = J.p + (i64)y * J.ys; const float *lit = J.g[1][1] + cl(y / C, J.ch) * CW;
        for (int x = -1; x < w; x++) {                                       /* between the middles of cell x and x + 1 */
            const int l = x < 0 ? 0 : x; if (!(q[3][l] > 0 || q[3][x + 1] > 0)) continue;
            const int p0 = x < 0 ? 0 : x * C + C / 2, p1 = x == w - 1 ? J.w : x * C + C / 2 + C; for (int i = 0; i < 16; i++) { z[i] ^= z[i] << 13; z[i] ^= z[i] >> 17; z[i] ^= z[i] << 5; }
            for (int i = p0; i < p1; i++) {
                float t = (i + .5f) / C - .5f - x; t = t > 1 ? 1 : t; if (lit[cl(i / C, w)] > 0) continue; const float m = q[3][l] + t * (q[3][x + 1] - q[3][l]); if (m <= MARK / 65536.f) continue; const float r = (z[i & 15] >> 8) * (1.f / 16777216); u8 *e = o + (i64)i * xs; n++;
                for (int c = 0; c < 3; c++) { const float s = q[c][l] + t * (q[c][x + 1] - q[c][l]), f = e[c] + m * (s - e[c]) + r; e[c] = f > 255 ? 255 : (u8)f; }
            }
        }
    }
    return n;
}

/** room: 8 planes of 1024 x cells down x 4 bytes. -> 0: this kind of picture is known */
JNI(int, start)(void *env, void *cls, i64 p, int w, int h, int xs, int ys, int cs, void *room) {
    J.p = 0; const int cw = w / C, ch = h / C; if (!p || cw < 16 || ch < 16 || cw > CW || !(xs == 3 || xs == 4) || cs != 1 || ys < w * xs || !room) return 1;
    void **t = *(void ***)env; float *b = ((float *(*)(void *, void *))t[230])(env, room); const i64 n = ((i64 (*)(void *, void *))t[231])(env, room); if (!b || n < (i64)CW * ch * 4 * 8) return 2;      /* GetDirectBufferAddress, ...Capacity */
    (void)cls; J.p = (u8 *)p; J.w = w; J.h = h; J.xs = xs; J.ys = ys; J.cw = cw; J.ch = ch; for (int i = 0; i < 8; i++) { float *q = b + (i64)CW * ch * i; if (i < 6) J.g[i / 3][i % 3] = q; else J.d[i - 6] = q; } return 0;
}
/** k 0 cells -> dark ones; 1 to 4 smooth; 5 weight -> cells that change; 6 lights -> cells that keep all; 7 the pixels -> how many. Every step in two halves */
JNI(int, step)(void *env, void *cls, int k, int half) {
    (void)env; (void)cls; if (!J.p) return 0; const int m = J.ch / 2, a = half ? m : 0, b = half ? J.ch : m;
    if (k == 0) return cells(a, b); if (k >= 1 && k <= 4) { smooth(k - 1, a, b); return 0; } if (k == 5) return weight(a, b); if (k == 6) return lights(a, b); if (k == 7) return apply(a, b); J.p = 0; return 0;
}
