/* X96_497 (own code): warm light keeps its tone on the way to white. The finished picture, in place, after the noise reduction.
 * A warm lamp is red > green > blue. Near white red is at the top first and stays there while green goes on rising: gold turns lemon yellow, then white. The tone of the light itself does not change with
 * brightness, so it is read next to such a place, where nothing is at the top yet: h = (G - B) / (R - B), where green stands between blue and red (0 red, 1 yellow). Then green goes back to there; red and blue
 * stay. Only from yellow back to gold, never the other way.
 *  1. gather: per cell (16 x 16 at 50 MP, 8 x 8 at 12 MP) the h of what is warm, bright and not at the top. Real red things (h under about .4) do not count.
 *  2. around: the h that is valid for a cell: the nearest such places first, then wider and wider. No use where several colours are mixed: a flower, a toy, a screen.
 *  3. how far a bright place is from that h, judged for the whole neighbourhood: very far = something else is going on -> all of it stays as it is, no patches.
 *  4. apply. */
#define GS 512                                                                                      /* cells in a row, and rows at most */
#define RS 130                                                                                      /* the coarse grid: 4 x 4 cells */
static struct { int w, h, xs, ys, cs, c, cw, ch, rw, rh; u8 *p; } J;
static float cell[4][GS * GS], small[4][RS * RS]; static u8 hot[GS][GS];

static inline float ramp(float x, float a, float b) { float t = (x - a) * (1 / (b - a)); t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }
static inline float most(float a, float b) { return a > b ? a : b; }
static inline float least(float a, float b) { return a < b ? a : b; }

/** n (8 at most) pixels as floats */
static inline void take(const u8 *p, float *restrict r, float *restrict g, float *restrict b, int n) { const int xs = J.xs, cs = J.cs; for (int i = 0; i < n; i++) { r[i] = p[i * xs]; g[i] = p[i * xs + cs]; b[i] = p[i * xs + 2 * cs]; } }

/** any of 8 pixels with red or green over v */
static inline int over(const u8 *p, int v) {
#ifdef __aarch64__
    if (J.xs == 3) { uint8x8x3_t a = vld3_u8(p); return vmaxv_u8(vmax_u8(a.val[0], a.val[1])) > v; }
#endif
    int m = 0; for (int i = 0; i < 8; i++) { const u8 *q = p + i * J.xs; if (q[0] > m) m = q[0]; if (q[J.cs] > m) m = q[J.cs]; } return m > v;
}

/** -> cells with something near the top */
static int gather(void) {
    int n = 0; const float each = 2.f / (J.c * J.c);
    for (int k = 0; k < 4; k++) for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) cell[k][GS * y + x] = 0;
    for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) hot[y][x] = 0;
    for (int y = 0; y < J.h; y += 2) {
        const u8 *p = J.p + (i64)y * J.ys; const int cy = y / J.c;
        for (int x = 0; x + 8 <= J.w; x += 8) {
            const u8 *q = p + x * J.xs; if (!over(q, 140)) continue;
            float r[8], g[8], b[8]; take(q, r, g, b, 8); const int i = GS * cy + x / J.c; float a0 = 0, a1 = 0, a2 = 0, a3 = 0;
            if (over(q, 212)) hot[cy][x / J.c] = 1;
            for (int k = 0; k < 8; k++) {
                float d = most(r[k] - b[k], 1), h = (g[k] - b[k]) / d, w = ramp(r[k], 140, 210) * (1 - ramp(r[k], 228, 239)) * ramp(d, 8, 20) * ramp(h, .36f, .44f); w = r[k] >= g[k] ? w : 0;
                float v = w * least(d, 60); a0 += v; a1 += v * h; a2 += v * h * h; a3 += w;
            }
            cell[0][i] += a0 * each; cell[1][i] += a1 * each; cell[2][i] += a2 * each; cell[3][i] += a3 * each;
        }
    }
    for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) n += hot[y][x];
    return n;
}

/** 4 x 4 cells -> one */
static void shrink(const float *a, float *o) {
    for (int y = 0; y < J.rh; y++) for (int x = 0; x < J.rw; x++) {
        float s = 0; for (int j = 0; j < 4; j++) for (int i = 0; i < 4; i++) { int u = 4 * y + j, v = 4 * x + i; if (u >= J.ch) u = J.ch - 1; if (v >= J.cw) v = J.cw - 1; s += a[GS * u + v]; } o[RS * y + x] = s * (1.f / 16);
    }
}
/** mean over 2 r + 1, both ways, in place; w x h with rows st apart, edges go on */
static void box(float *a, int w, int h, int st, int r, float *t) {
    const float k = 1.f / (2 * r + 1);
    for (int y = 0; y < h; y++) {
        float *p = a + st * y, s = p[0] * (r + 1); for (int i = 1; i <= r; i++) s += p[i < w ? i : w - 1]; for (int x = 0; x < w; x++) { t[x] = s * k; s += p[x + r + 1 < w ? x + r + 1 : w - 1] - p[x - r > 0 ? x - r : 0]; }
        for (int x = 0; x < w; x++) p[x] = t[x];
    }
    static float ring[16][GS]; float s[GS];                                                           /* r is 6 at most: the originals of the last rows */
    for (int x = 0; x < w; x++) { s[x] = a[x] * (r + 1); for (int i = 0; i < 16; i++) ring[i][x] = a[x]; }
    for (int i = 1; i <= r; i++) for (int x = 0; x < w; x++) s[x] += a[st * (i < h ? i : h - 1) + x];
    for (int y = 0; y < h; y++) {
        float *p = a + st * y, *last = ring[y & 15]; const float *in = y + r + 1 < h ? p + st * (r + 1) : 0; int o = y - r > 0 ? y - r : 0;
        for (int x = 0; x < w; x++) last[x] = p[x];
        const float *out = ring[o & 15], *end = in ? in : h - 1 - y > 0 ? a + st * (h - 1) : last;
        for (int x = 0; x < w; x++) { p[x] = s[x] * k; s[x] += end[x] - out[x]; }
    }
}

/** value of a coarse map at cell x, y */
static inline float at(const float *a, int x, int y) {
    float u = (x + .5f) * .25f - .5f, v = (y + .5f) * .25f - .5f; if (u < 0) u = 0; if (v < 0) v = 0; int i = (int)u, j = (int)v; float f = u - i, g = v - j; int i1 = i + 1 < J.rw ? i + 1 : i, j1 = j + 1 < J.rh ? j + 1 : j;
    return (a[RS * j + i] * (1 - f) + a[RS * j + i1] * f) * (1 - g) + (a[RS * j1 + i] * (1 - f) + a[RS * j1 + i1] * f) * g;
}

/** cell[]: 0 the tone h that is valid here, 1 how much it is to be trusted; 2 and 3 are used up */
static void around(void) {
    static float big[4][RS * RS]; float t[GS];
    for (int k = 0; k < 4; k++) { shrink(cell[k], small[k]); for (int i = 0; i < 3; i++) box(cell[k], J.cw, J.ch, GS, 1, t); }
    for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) {                                       /* the nearest: about 1.5 cells */
        const int i = GS * y + x; float d = cell[0][i] + 1e-6f, h = cell[1][i] / d, u = __builtin_sqrtf(most(cell[2][i] / d - h * h, 0)), w = ramp(cell[3][i], .0075f, .03f); cell[0][i] = w * h; cell[1][i] = w * u; cell[2][i] = 1 - w;
    }
    static const struct { int r, n; float need; } WIDE[3] = {{1, 2, .03f}, {2, 3, .02f}, {6, 3, .01f}};   /* about 4, 10 and 26 cells */
    for (int s = 0; s < 3; s++) {
        for (int k = 0; k < 4; k++) { for (int i = 0; i < RS * RS; i++) big[k][i] = small[k][i]; for (int i = 0; i < WIDE[s].n; i++) box(big[k], J.rw, J.rh, RS, WIDE[s].r, t); }
        for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) {
            const int i = GS * y + x; if (cell[2][i] <= 0) continue;
            float d = at(big[0], x, y) + 1e-6f, h = at(big[1], x, y) / d, u = __builtin_sqrtf(most(at(big[2], x, y) / d - h * h, 0)), w = ramp(at(big[3], x, y), WIDE[s].need * .25f, WIDE[s].need) * cell[2][i]; cell[0][i] += w * h; cell[1][i] += w * u; cell[2][i] -= w;
        }
    }
    for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) { const int i = GS * y + x; float c = 1 - cell[2][i], e = most(c, 1e-6f); cell[0][i] /= e; cell[1][i] = c * (1 - ramp(cell[1][i] / e, .08f, .14f)); }
}

/** places too far from the tone round them: trust 0 */
static void judge(void) {
    float t[GS]; for (int k = 2; k < 4; k++) for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) cell[k][GS * y + x] = 0;
    for (int y = 0; y < J.h; y += 2) {
        const u8 *p = J.p + (i64)y * J.ys; const int cy = y / J.c;
        for (int x = 0; x + 8 <= J.w; x += 8) {
            const int i = GS * cy + x / J.c; if (!hot[cy][x / J.c]) continue;
            float r[8], g[8], b[8], a0 = 0, a1 = 0, h0 = cell[0][i]; take(p + x * J.xs, r, g, b, 8);
            for (int k = 0; k < 8; k++) { float m = most(r[k], g[k]), d = most(m - b[k], 1), w = ramp(m, 212, 236) * ramp(r[k] - g[k], -22, -8) * least(d, 60), o = most((g[k] - b[k]) / d - h0, 0); w = d > 4 ? w * o : 0; a0 += w * o; a1 += w; }
            cell[2][i] += a0; cell[3][i] += a1;
        }
    }
    for (int k = 2; k < 4; k++) { shrink(cell[k], small[k]); for (int i = 0; i < 2; i++) box(small[k], J.rw, J.rh, RS, 1, t); }
    const float each = 2.f / (J.c * J.c);
    for (int y = 0; y < J.ch; y++) for (int x = 0; x < J.cw; x++) cell[1][GS * y + x] *= 1 - ramp((at(small[2], x, y) * each + 1e-7f) / (at(small[3], x, y) * each + 1e-6f), .3f, .4f);
}

/** -> pixels changed */
static int apply(void) {
    int n = 0; const int c = J.c, half = c / 2; const float ic = 1.f / c;
    for (int y = 0; y < J.h; y++) {
        const int cy = y / c; int any = 0; for (int x = 0; x < J.cw; x++) any |= hot[cy][x]; if (!any) { y = (cy + 1) * c - 1; continue; }
        float v = (y + .5f) * ic - .5f; int j = v < 0 ? 0 : (int)v; float fy = v < 0 ? 0 : v - j; int j1 = j + 1 < J.ch ? j + 1 : j; const float *h0 = cell[0] + GS * j, *h1 = cell[0] + GS * j1, *t0 = cell[1] + GS * j, *t1 = cell[1] + GS * j1; u8 *p = J.p + (i64)y * J.ys;
        for (int x = 0; x < J.w; x += half) {
            int cx = x / c; if (!hot[cy][cx]) continue;
            int a = x % c ? cx : cx - 1, b = a + 1; float f = x % c ? .5f * ic : .5f + .5f * ic; if (a < 0) a = 0; if (b >= J.cw) b = J.cw - 1;
            float ha = h0[a] + fy * (h1[a] - h0[a]), hb = h0[b] + fy * (h1[b] - h0[b]), ta = t0[a] + fy * (t1[a] - t0[a]), tb = t0[b] + fy * (t1[b] - t0[b]); if (ta <= 0 && tb <= 0) continue;
            const int m = J.w - x < half ? J.w - x : half; float r[8], g[8], bl[8], nr[8], ng[8]; u8 *q = p + x * J.xs; take(q, r, g, bl, m); int ch = 0;
            for (int k = 0; k < m; k++) {
                float s = f + k * ic, h = ha + s * (hb - ha), t = ta + s * (tb - ta), top = most(r[k], g[k]), d = most(top - bl[k], 1); t *= ramp(top, 212, 236) * ramp(r[k] - g[k], -22, -8) * ramp(d, 3, 12);
                nr[k] = r[k] + t * (top - r[k]) + .5f; ng[k] = g[k] - t * most((g[k] - bl[k]) / d - h, 0) * d + .5f;
            }
            for (int k = 0; k < m; k++) { int u = (int)nr[k], w = (int)ng[k]; ch += (u != (int)r[k]) | (w != (int)g[k]); q[k * J.xs] = (u8)u; q[k * J.xs + J.cs] = (u8)w; }
            n += ch;
        }
    }
    return n;
}

/** -> pixels changed; -1: this kind of picture is not known */
static int warm(u8 *p, int w, int h, int xs, int ys, int cs) {
    if (!p || w < 256 || h < 256 || w > 8192 || h > 8192 || (cs == 1 ? xs < 3 : xs != 1) || cs < 1 || (i64)ys < (i64)w * xs) return -1;
    J.p = p; J.w = w; J.h = h; J.xs = xs; J.ys = ys; J.cs = cs; J.c = w > 4096 || h > 4096 ? 16 : 8; J.cw = (w + J.c - 1) / J.c; J.ch = (h + J.c - 1) / J.c; J.rw = (J.cw + 3) / 4; J.rh = (J.ch + 3) / 4;
    if (!gather()) return 0;
    around(); judge(); return apply();
}
