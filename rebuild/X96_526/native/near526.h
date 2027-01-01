/* X96_526 (own code): frames of a burst lined up on near things too, for quad frames (GR1).
 *
 * What GCam does. It lines the frames up in tiles of 16 x 16 pixels, one vector each, on a grey picture (red + 2 green + blue as the sensor gives them). When the hand moves a little, a near thing (a star on the tree, twigs, a flower) moves
 * against what is behind it, by up to ten pixels in a burst. In such places many tiles get a wrong vector: some follow the wall behind, and a red thread before a grey wall can be just as bright in that grey picture, so there is nothing to
 * hold on to. Its test for things that moved lets such frames through, because it allows a lot where there is much texture. They are mixed in one to nine pixels off: threads get frayed edges, dark blotches, or go soft.
 *
 * What is done here, after GCam's own alignment, frame by frame:
 *  0. A quick look at every second tile across and down, in whole numbers: does the frame, moved by GCam's vector, look like the first one there, but for the noise and a little of its texture? Blocks of 8 x 8 tiles in which it does not go through
 *     the steps below, the loudest first, up to a fixed number a frame.
 *  1. Every tile with texture is compared with the first frame through GCam's vector, on green, red and blue, each without its slow part (the mean of 9 x 9 places) and each counted by its own noise. What fits stays, to the bit.
 *  2. A tile that does not fit tries the vectors of the tiles around, then all whole steps up to 6 places round the middle one; the best is made exact (Gauss-Newton). It is taken when at least 40 % of the misfit beyond the noise goes away.
 *  3. A thread tells its vector only across itself. So the tiles that were changed, and those beside them, share what they know with the tiles around that have nearly the same vector, each counting across its own edges.
 * The window of 16 x 16 places lies round the middle of the place where the merge uses the vector (GCam's lies 4.5 places lower and further right).
 *
 * Every block is worked out with one tile more all round and from GCam's vectors alone: the same result for any number of threads, in any order, and on every computer (sums in eight lanes, no fused steps).
 * One place = one 2 x 2 group of the quad frame. Numbers in READMEX96_526.md. */
#ifndef NEAR526_H
#define NEAR526_H
typedef unsigned short u16_; typedef unsigned char u8_;
enum { TS = 8, WIN = 16, HPR = 4, BIN = 2, EDGE = HPR + BIN, BT = 8, RIM = 1, NT = BT + 2 * RIM, SEEK = 6, FAR526 = 16,        /* places in a tile, of the window; mean and colour filter; tiles in a block, more all round; search; how far from the block's middle vector */
    BW = NT * TS + WIN - TS + 2, AW = BW + 2 * FAR526 + 2, RW = AW + 2 * EDGE };                                              /* the first frame's piece, the other frame's, with what the filters need */
#define FIT526 1.25f                                                                   /* misfit of a tile that fits: 1 is the noise alone */
#define OWN526 .01f                                                                    /* and this much of its texture */
#define TEX526 .5f                                                                     /* a tile with less texture (noise = 1) is left alone */
#define GONE526 .6f
#define SURE526 .2f                                                                    /* at least so much of the noise must go, for a vector from beside; */
#define SEEN526 .4f                                                                    /* and for one out of the search, where chance has many tries */
#define JOIN526 1.f
#define RB526 .25f                                                                     /* red and blue against green */
#define LIKE526 .746f                                                                  /* neighbours in the noise of the filtered pictures */
static const float VAR526[3] = {.477f, .948f, .948f};                                  /* their noise, in noises of one pixel (a place is the sum of 4) */

/** a raw frame: first value, pixels to the next row, size, black, where its tiles begin (GCam moves the grid from frame to frame), 1 if the first place is green */
struct raw526 { const u16_ *p; long row; int w, h; float black; int ox, oy, green; };
/** GCam's vectors: x at p[y * ty + x * tx], y `next` further */
struct flow526 { float *p; long tx, ty, next; };
#define DARK526 6.f                                                                    /* a pixel's noise (variance, raw steps) = s x (light + 6): the sensor's own share in the dark goes with the gain like the light's */
struct count526 { long looked, off, new_, us; };
struct room526 {
    float raw[RW * RW], f[6][RW * RW + 16], v[RW + 16], b[3][BW * BW], a[3][AW * AW];
    float ux[NT * NT], uy[NT * NT], c[NT * NT], wx[NT * NT], wy[NT * NT], wc[NT * NT], e[NT * NT], H[3][NT * NT], n[3][NT * NT], m[3][NT * NT]; u8_ moved[NT * NT], was[NT * NT];
};
static inline int cl526(int x, int n) { return x < 0 ? 0 : x >= n ? n - 1 : x; }
static inline float mx526(float a, float b) { return a > b ? a : b; }
static inline float mn526(float a, float b) { return a < b ? a : b; }
static inline float ab526(float a) { return a < 0 ? -a : a; }
static inline int fl526(float x) { int i = (int)x; return i - (x < (float)i); }

/** the three pictures of a piece: n x m places from (x0, y0) on; o: rows of `s`. Each colour is filled in by 1 4 6 4 1 across and down over its own places: always centred, the same share everywhere. Then minus its mean over 9 x 9. In raw steps, sums of 4 pixels */
static void look526(const struct raw526 *r, float k, int x0, int y0, int n, int m, float *const o[3], int s, struct room526 *t) {
    const int W = r->w / 2, H = r->h / 2, nn = n + 2 * EDGE, mm = m + 2 * EDGE, X = x0 - EDGE, Y = y0 - EDGE; const float bl = 4 * r->black; float *restrict h = t->raw;
    for (int y = 0; y < mm; y++) { int q = Y + y; q = cl526(q < 0 ? -q : q >= H ? 2 * (H - 1) - q : q, H); const u16_ *restrict a = r->p + 2 * (long)q * r->row, *restrict b = a + r->row; float *restrict d = h + (long)y * nn;      /* mirrored round a place: every colour stays where it is */
        if (X >= 0 && X + nn <= W) { a += 2 * X; b += 2 * X; for (int x = 0; x < nn; x++) d[x] = ((float)(a[2 * x] + a[2 * x + 1] + b[2 * x] + b[2 * x + 1]) - bl) * k; }
        else for (int x = 0; x < nn; x++) { int i = X + x; i = cl526(i < 0 ? -i : i >= W ? 2 * (W - 1) - i : i, W); d[x] = ((float)(a[2 * i] + a[2 * i + 1] + b[2 * i] + b[2 * i + 1]) - bl) * k; } }
    /* across: S from the places of the own column's colour (1 6 1), T from those between (4 4) */
    const int gn = nn - 4, gm = mm - 4; float *restrict S = t->f[0], *restrict T = t->f[1];
    for (int y = 0; y < mm; y++) { const float *restrict a = h + (long)y * nn; float *restrict p = S + (long)y * gn, *restrict q = T + (long)y * gn; for (int x = 0; x < gn; x++) { p[x] = a[x] + 6 * a[x + 2] + a[x + 4]; q[x] = 4 * (a[x + 1] + a[x + 3]); } }
    for (int y = 0; y < gm; y++) {
        const float *restrict p0 = S + (long)y * gn, *restrict p1 = p0 + gn, *restrict p2 = p1 + gn, *restrict p3 = p2 + gn, *restrict p4 = p3 + gn, *restrict q0 = T + (long)y * gn, *restrict q1 = q0 + gn, *restrict q2 = q1 + gn, *restrict q3 = q2 + gn, *restrict q4 = q3 + gn;
        float *restrict G = t->f[2] + (long)y * gn, *restrict R = t->f[3] + (long)y * gn, *restrict B = t->f[4] + (long)y * gn; const int py = (Y + 2 + y) & 1, px = (X + 2) & 1;
        for (int x = 0; x < gn; x++) { const float ss = p0[x] + 6 * p2[x] + p4[x], ts = q0[x] + 6 * q2[x] + q4[x], st = 4 * (p1[x] + p3[x]), tt = 4 * (q1[x] + q3[x]); const int g = ((x + px + py) & 1) ^ r->green, u = py;       /* g: 1 green here; u: the row of blue */
            G[x] = (g ? ss + tt : ts + st) * (2 / 256.f); const float own = g ? ts : ss, oth = g ? st : tt; R[x] = (u ? oth : own) * (4 / 256.f); B[x] = (u ? own : oth) * (4 / 256.f); }
    }
    for (int c = 0; c < 3; c++) {
        const float *restrict g = t->f[2 + c]; float *restrict v = t->v, *restrict z = t->f[5]; for (int x = 0; x < gn; x++) { float q = 0; for (int y = 0; y < 2 * HPR; y++) q += g[(long)y * gn + x]; v[x] = q; }
        for (int y = 0; y < m; y++) { const float *restrict in = g + (long)(y + 2 * HPR) * gn, *restrict ou = g + (long)y * gn, *restrict mid = g + (long)(y + HPR) * gn + HPR; float *restrict q = o[c] + (long)y * s;
            for (int x = 0; x < gn; x++) v[x] += in[x]; for (int x = 0; x < gn - 1; x++) z[x] = v[x] + v[x + 1]; for (int x = 0; x < gn - 3; x++) z[x] += z[x + 2]; for (int x = 0; x < n; x++) q[x] = mid[x] - (z[x] + z[x + 4] + v[x + 8]) * (1 / 81.f); for (int x = 0; x < gn; x++) v[x] -= ou[x]; }
    }
}
/** sums are kept in eight lanes and added up in one fixed order: they can be worked out side by side and still come out the same everywhere */
static inline float lanes526(const float *q) { return ((q[0] + q[4]) + (q[2] + q[6])) + ((q[1] + q[5]) + (q[3] + q[7])); }
static inline float even526(float f) { return 1 - 2 * (1 - LIKE526) * f * (1 - f); }    /* what is left of the noise between two places */
/** how far tile t (its window at b) is off with the vector (vx, vy) counted from the piece's own middle: 1 = noise alone */
static float misfit526(const struct room526 *r, int t, float vx, float vy) {
    const int y = t / NT, x = t % NT; const float px = vx + FAR526, py = vy + FAR526; if (!(px >= 0 && py >= 0 && px < 2 * FAR526 + 1 && py < 2 * FAR526 + 1)) return 1e30f; const int ix = (int)px, iy = (int)py; const float fx = px - ix, fy = py - iy, A = (1 - fx) * (1 - fy), B = fx * (1 - fy), C = (1 - fx) * fy, D = fx * fy, even = even526(fx) * even526(fy); float q = 0;
    for (int c = 0; c < 3; c++) { const float *restrict b = r->b[c] + (long)(y * TS + 1) * BW + x * TS + 1, *restrict a = r->a[c] + (long)(y * TS + 1 + iy) * AW + x * TS + 1 + ix; float e[8] = {0, 0, 0, 0, 0, 0, 0, 0};
        for (int j = 0; j < WIN; j++, a += AW, b += BW) { float d[WIN]; for (int i = 0; i < WIN; i++) d[i] = A * a[i] + B * a[i + 1] + C * a[i + AW] + D * a[i + AW + 1] - b[i]; for (int i = 0; i < 8; i++) e[i] += d[i] * d[i] + d[i + 8] * d[i + 8]; }
        q += (c ? RB526 : 2.f) * lanes526(e) / (r->n[c][t] + r->m[c][t] * even); }
    return q * (1 / ((2 + 2 * RB526) * WIN * WIN));
}
/** the same at whole steps, one colour only: sum of squares, given up above `most` */
static inline float whole526(const float *restrict a, const float *restrict b, float most) { float e[8] = {0, 0, 0, 0, 0, 0, 0, 0}, s = 0; for (int j = 0; j < WIN; j += 4) { for (int k = 0; k < 4; k++, a += AW, b += BW) { float d[WIN]; for (int i = 0; i < WIN; i++) d[i] = a[i] - b[i]; for (int i = 0; i < 8; i++) e[i] += d[i] * d[i] + d[i + 8] * d[i + 8]; } s = lanes526(e); if (s > most) return s; } return s; }
/** Gauss-Newton from (x, y) on; the better place and its misfit */
static void exact526(const struct room526 *r, int t, float *x, float *y, float *c) {
    const int ty = t / NT, tx = t % NT; const float la = .03f * (r->H[0][t] + r->H[2][t]) + 2.f, a = r->H[0][t] + la, d = r->H[2][t] + la, m = r->H[1][t], det = 1 / (a * d - m * m); float vx = *x, vy = *y;
    for (int it = 0; it < 4; it++) {
        const float px = vx + FAR526, py = vy + FAR526; if (!(px >= 0 && py >= 0 && px < 2 * FAR526 + 1 && py < 2 * FAR526 + 1)) return; const int ix = (int)px, iy = (int)py; const float fx = px - ix, fy = py - iy, A = (1 - fx) * (1 - fy), B = fx * (1 - fy), C = (1 - fx) * fy, D = fx * fy; float r1 = 0, r2 = 0;
        for (int k = 0; k < 3; k++) { const float *restrict b = r->b[k] + (long)(ty * TS + 1) * BW + tx * TS + 1, *restrict p = r->a[k] + (long)(ty * TS + 1 + iy) * AW + tx * TS + 1 + ix; float s1[8] = {0, 0, 0, 0, 0, 0, 0, 0}, s2[8] = {0, 0, 0, 0, 0, 0, 0, 0};
            for (int j = 0; j < WIN; j++, p += AW, b += BW) { float u[WIN], v[WIN]; for (int i = 0; i < WIN; i++) { const float e = A * p[i] + B * p[i + 1] + C * p[i + AW] + D * p[i + AW + 1] - b[i]; u[i] = e * (b[i + 1] - b[i - 1]); v[i] = e * (b[i + BW] - b[i - BW]); } for (int i = 0; i < 8; i++) { s1[i] += u[i] + u[i + 8]; s2[i] += v[i] + v[i + 8]; } }
            const float w = (k ? RB526 : 1.f) * 1.f / (r->n[k][t] + r->m[k][t]); r1 += w * lanes526(s1); r2 += w * lanes526(s2); }
        float sx = (d * r1 - m * r2) * det, sy = (a * r2 - m * r1) * det; const float l = mx526(ab526(sx), ab526(sy)); if (l > 1) { sx /= l; sy /= l; } const float nx = vx - sx, ny = vy - sy, q = misfit526(r, t, nx, ny); if (q >= *c + .02f) return; vx = nx; vy = ny; if (q < *c) { *c = q; *x = nx; *y = ny; } if (l < .03f) return;
    }
}
/** the mean light of a piece (every fourth place and row), raw steps of one pixel above black */
static float light526(const struct raw526 *r, int x0, int y0, int n, int m) {
    const int W = r->w / 2, H = r->h / 2; float s = 0; long k = 0; if (x0 < 0) { n += x0; x0 = 0; } if (y0 < 0) { m += y0; y0 = 0; } if (x0 + n > W) n = W - x0; if (y0 + m > H) m = H - y0;
    for (int y = 0; y + 1 < m; y += 4) { const u16_ *a = r->p + 2 * (long)(y0 + y) * r->row + 2 * x0; const u16_ *b = a + r->row + r->row; int q = 0; for (int x = 0; x + 1 < n; x += 4) { q += a[2 * x] + a[2 * x + 2] + b[2 * x] + b[2 * x + 2]; k += 4; } s += (float)q; }
    return k ? s / (float)k - r->black : 0;
}
/** one block: B the first frame, A the other, sn: their noise; vx, vy: GCam's vectors, tw x th; what changes goes to `out` */
static void block526(const struct raw526 *B, const struct raw526 *A, float sn, const float *vx, const float *vy, int tw, int th, const struct flow526 *out, int bx, int by, struct room526 *r, struct count526 *k) {
    const int X = bx * BT - RIM, Y = by * BT - RIM, X0 = X * TS - (WIN - TS) / 2 - A->ox - 1, Y0 = Y * TS - (WIN - TS) / 2 - A->oy - 1; float *const pb[3] = {r->b[0], r->b[1], r->b[2]}; look526(B, 1, X0, Y0, BW, BW, pb, BW, r);
    /* what every tile knows by itself */
    const int nn = BW + 2 * EDGE; float mx = 0, my = 0, far = 0; int some = 0, here = 0; float lb = light526(B, X0, Y0, BW, BW);
    for (int t = 0; t < NT * NT; t++) { const int x = X + t % NT, y = Y + t / NT; r->e[t] = -1; r->c[t] = 0; r->ux[t] = r->uy[t] = 0; r->moved[t] = 0; if (x < 0 || y < 0 || x >= tw || y >= th) continue; r->ux[t] = vx[(long)y * tw + x]; r->uy[t] = vy[(long)y * tw + x]; mx += r->ux[t]; my += r->uy[t]; r->e[t] = 0; here++; }
    if (!here) return; const int cx = fl526(mx / here + .5f), cy = fl526(my / here + .5f); const float la = light526(A, X0 + cx, Y0 + cy, BW, BW); float g = la > .5f && lb > .5f ? lb / la : 1; g = mn526(mx526(g, .02f), 50);
    for (int t = 0; t < NT * NT; t++) { if (r->e[t] < 0) continue; const int tx = t % NT, ty = t / NT; r->ux[t] -= cx; r->uy[t] -= cy;
        float l[4] = {0, 0, 0, 0}; { const float *h = r->raw + (long)(ty * TS + 1 + EDGE) * nn + tx * TS + 1 + EDGE; for (int j = 0; j < WIN; j += 2, h += 2 * nn) { float a = 0, b = 0, c = 0, d = 0; for (int i = 0; i < WIN; i += 2) { a += h[i]; b += h[i + 1]; c += h[nn + i]; d += h[nn + i + 1]; } l[0] += a; l[1] += b; l[2] += c; l[3] += d; } }
        const int p = ((Y0 + ty * TS + 1) & 1) * 2 + ((X0 + tx * TS + 1) & 1), gr = B->green ? (p == 0 || p == 3) : (p == 1 || p == 2); const float w = 1.f / (4 * 64); const float L[3] = {(gr ? l[0] + l[3] : l[1] + l[2]) * .5f * w, (gr ? l[1] : l[0]) * w, (gr ? l[2] : l[3]) * w}; float e = 0, h0 = 0, h1 = 0, h2 = 0;
        for (int c = 0; c < 3; c++) { const float li = mx526(L[c], 0), nb = VAR526[c] * sn * (li + DARK526) + 1e-6f, na = nb; r->n[c][t] = nb; r->m[c][t] = na;
            const float *restrict q = r->b[c] + (long)(ty * TS + 1) * BW + tx * TS + 1; float z[4][8]; for (int i = 0; i < 8; i++) z[0][i] = z[1][i] = z[2][i] = z[3][i] = 0;
            for (int j = 0; j < WIN; j++, q += BW) { float gx[WIN], gy[WIN]; for (int i = 0; i < WIN; i++) { gx[i] = .5f * (q[i + 1] - q[i - 1]); gy[i] = .5f * (q[i + BW] - q[i - BW]); } for (int i = 0; i < 8; i++) { z[0][i] += q[i] * q[i] + q[i + 8] * q[i + 8]; z[1][i] += gx[i] * gx[i] + gx[i + 8] * gx[i + 8]; z[2][i] += gx[i] * gy[i] + gx[i + 8] * gy[i + 8]; z[3][i] += gy[i] * gy[i] + gy[i + 8] * gy[i + 8]; } }
            const float s = lanes526(z[0]), a = lanes526(z[1]), m = lanes526(z[2]), d = lanes526(z[3]);
            const float f = (c ? RB526 : 1.f) / (.5f * (r->n[c][t] + na)), ns = WIN * WIN * nb * .35f; h0 += mx526(a - ns, 0) * f; h1 += m * f; h2 += mx526(d - ns, 0) * f; e += (c ? RB526 : 2.f) * (s / (WIN * WIN * r->n[c][t]) - 1); }
        r->e[t] = mx526(e / (2 + 2 * RB526), 0); r->H[0][t] = h0; r->H[1][t] = h1; r->H[2][t] = h2; if (r->e[t] > TEX526) { const float q = mx526(ab526(r->ux[t]), ab526(r->uy[t])); some++; if (q < FAR526) far = mx526(far, q); } }
    if (!some) return;
    /* does GCam's vector fit? Only as much of the other frame as its vectors reach */
    const int R = (int)far + 1, L = FAR526 - R; float *const pa[3] = {r->a[0] + (long)L * AW + L, r->a[1] + (long)L * AW + L, r->a[2] + (long)L * AW + L}; look526(A, g, X0 + cx - R, Y0 + cy - R, BW + 2 * R + 1, BW + 2 * R + 1, pa, AW, r); int off = 0;
    for (int t = 0; t < NT * NT; t++) { if (!(r->e[t] > TEX526)) continue; r->c[t] = misfit526(r, t, r->ux[t], r->uy[t]); const int tx = t % NT, ty = t / NT, core = tx >= RIM && ty >= RIM && tx < NT - RIM && ty < NT - RIM, no = r->c[t] < 1e29f && r->c[t] > FIT526 + OWN526 * r->e[t]; off += no; if (core) { k->looked++; k->off += no; } }
    if (!off) return;
    if (R < FAR526) { float *const pf[3] = {r->a[0], r->a[1], r->a[2]}; look526(A, g, X0 + cx - FAR526, Y0 + cy - FAR526, AW - 1, AW - 1, pf, AW, r); }
    for (int pass = 0; pass < 3; pass++) {
        int fresh = 0; for (int t = 0; t < NT * NT; t++) { r->wx[t] = r->ux[t]; r->wy[t] = r->uy[t]; r->wc[t] = r->c[t]; r->was[t] = r->moved[t] == pass; fresh += r->was[t]; } if (pass && !fresh) break;       /* later only what has just been found nearby */
        for (int t = 0; t < NT * NT; t++) { const float c0 = r->wc[t], x0 = r->wx[t], y0 = r->wy[t]; if (!(r->e[t] > TEX526) || c0 > 1e29f || c0 < FIT526 + OWN526 * r->e[t]) continue; const int tx = t % NT, ty = t / NT; float best = c0, x = x0, y = y0, sure = SURE526;
            for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { const int o = t + j * NT + i; if ((!i && !j) || tx + i < 0 || ty + j < 0 || tx + i >= NT || ty + j >= NT || r->e[o] < 0 || !(pass == 0 || r->was[o]) || ab526(r->wx[o] - x) + ab526(r->wy[o] - y) < .1f) continue; const float c = misfit526(r, t, r->wx[o], r->wy[o]); if (c < best) { best = c; x = r->wx[o]; y = r->wy[o]; } }
            if (pass == 0 && !(best < FIT526 + OWN526 * r->e[t])) { /* all whole steps round the middle of the tiles around, on the colour that shows most here */
                float ax = 0, ay = 0; int n = 0; for (int j = mx526(ty - 3, 0); j <= mn526(ty + 3, NT - 1); j++) for (int i = mx526(tx - 3, 0); i <= mn526(tx + 3, NT - 1); i++) { const int o = j * NT + i; if (r->e[o] < 0) continue; ax += r->wx[o]; ay += r->wy[o]; n++; }
                const int qx = fl526(ax / n + .5f), qy = fl526(ay / n + .5f); float s[3] = {0, 0, 0}; for (int c = 0; c < 3; c++) { const float *restrict q = r->b[c] + (long)(ty * TS + 1) * BW + tx * TS + 1; float z[8] = {0, 0, 0, 0, 0, 0, 0, 0}; for (int j = 0; j < WIN; j++, q += BW) for (int i = 0; i < 8; i++) z[i] += q[i] * q[i] + q[i + 8] * q[i + 8]; s[c] = (lanes526(z) / (WIN * WIN * r->n[c][t]) - 1) * (c ? RB526 : 2.f); } const int c = s[0] >= s[1] && s[0] >= s[2] ? 0 : s[1] >= s[2] ? 1 : 2;
                const float *b = r->b[c] + (long)(ty * TS + 1) * BW + tx * TS + 1; float low = 1e30f; int lx = 0, ly = 0; for (int j = qy - SEEK; j <= qy + SEEK; j++) for (int i = qx - SEEK; i <= qx + SEEK; i++) { if (i < -FAR526 || j < -FAR526 || i > FAR526 || j > FAR526) continue; const float q = whole526(r->a[c] + (long)(ty * TS + 1 + FAR526 + j) * AW + tx * TS + 1 + FAR526 + i, b, low); if (q < low) { low = q; lx = i; ly = j; } }
                if (low < 1e29f) { const float q = misfit526(r, t, (float)lx, (float)ly); if (q + SEEN526 - SURE526 < best) { best = q; x = (float)lx; y = (float)ly; sure = SEEN526; } } }
            if (x == x0 && y == y0) continue; exact526(r, t, &x, &y, &best);
            if (best - 1 < GONE526 * (c0 - 1) && c0 - best > sure) { r->ux[t] = x; r->uy[t] = y; r->c[t] = best; r->moved[t] = (u8_)(pass + 1); } }
    }
    for (int pass = 0; pass < 2; pass++) {
        for (int t = 0; t < NT * NT; t++) { r->wx[t] = r->ux[t]; r->wy[t] = r->uy[t]; r->wc[t] = r->c[t]; r->was[t] = r->moved[t]; }
        for (int t = 0; t < NT * NT; t++) { const int tx = t % NT, ty = t / NT; if (!(r->e[t] > TEX526) || r->wc[t] > 1e29f) continue; int any = 0; float a = 0, b = 0, d = 0, p = 0, q = 0; const float x0 = r->wx[t], y0 = r->wy[t];
            for (int j = -1; j <= 1; j++) for (int i = -1; i <= 1; i++) { if (tx + i < 0 || ty + j < 0 || tx + i >= NT || ty + j >= NT) continue; const int o = t + j * NT + i; any |= r->was[o]; if (!(r->e[o] > TEX526)) continue; const float dx = r->wx[o] - x0, dy = r->wy[o] - y0, m = (dx * dx + dy * dy) / (JOIN526 * JOIN526); if (m > 1 || r->wc[o] > 3) continue;
                const float w = (1 - m) / (mx526(r->wc[o], 1) * (1 + OWN526 * r->e[o])), h0 = w * r->H[0][o], h1 = w * r->H[1][o], h2 = w * r->H[2][o]; a += h0; b += h1; d += h2; p += h0 * r->wx[o] + h1 * r->wy[o]; q += h1 * r->wx[o] + h2 * r->wy[o]; }
            if (!any) continue; const float l = .01f * (a + d) + 1e-6f; a += l; d += l; p += l * x0; q += l * y0; const float det = 1 / (a * d - b * b), x = (d * p - b * q) * det, y = (a * q - b * p) * det; if (!(ab526(x - x0) < JOIN526 && ab526(y - y0) < JOIN526)) continue; const float c = misfit526(r, t, x, y); if (c < r->wc[t] * 1.06f + .02f) { r->ux[t] = x; r->uy[t] = y; r->c[t] = c; if (ab526(x - x0) + ab526(y - y0) > .02f) r->moved[t] = 1; } }
    }
    for (int j = RIM; j < NT - RIM; j++) for (int i = RIM; i < NT - RIM; i++) { const int t = j * NT + i; if (!r->moved[t] || r->e[t] < 0) continue; float *o = out->p + (long)(Y + j) * out->ty + (long)(X + i) * out->tx; o[0] = r->ux[t] + (float)cx; o[out->next] = r->uy[t] + (float)cy; k->new_++; }
}

/* ---- the quick look, for every tile of every frame ----
 * Green and red + blue in whole numbers of 16 bits; windows of 16 x 16 places side by side, so every place is looked at once. Only where it finds something the exact step above is taken. */
typedef short i16_;
enum { QT = 16, QN = QT * TS, QB = 8, QP = QN + 2 * QB, QF = 20, QM = QN + 2 * QF + 1, QW = QM + 4 + 7, PER = QT / 2 };       /* tiles in a block, its places; how far a frame's grid may be moved; the first frame's piece; how far a vector may be from the middle one; the other's piece; with what the filters need; windows in a row */
struct small526 { u16_ h[QW * QW], s[QW * QW], t[QW * QW], p[2][QW * QW], v[2][QW * QW]; i16_ b[2][QP * QP], a[2][QM * QM]; };
#define QVAR526 .446f                                                                  /* noise of these pictures, in noises of one pixel */
#define QFIT526 .4f                                                                    /* a window calls for the exact step when its misfit is this much over the noise, */
#define QOWN526 .03f                                                                   /* plus this much of its texture */
#define QRB526 .5f
enum { BINS526 = 640 };
/** two pictures of n x m places from (x0, y0) on: green and red + blue (both 4 x a sum of 4 pixels), each minus its mean over 8 x 8. k: times this / 4096 */
static void small526(const struct raw526 *r, unsigned k, int x0, int y0, int n, int m, i16_ *const o[2], int st, struct small526 *t) {
    const int W = r->w / 2, H = r->h / 2, nn = n + 11, mm = m + 11, X = x0 - 5, Y = y0 - 5; u16_ *restrict h = t->h;
    for (int y = 0; y < mm; y++) { int q = Y + y; q = cl526(q < 0 ? -q : q >= H ? 2 * (H - 1) - q : q, H); const u16_ *restrict a = r->p + 2 * (long)q * r->row, *restrict b = a + r->row; u16_ *restrict d = h + (long)y * nn;
        if (X >= 0 && X + nn <= W) { a += 2 * X; b += 2 * X; for (int x = 0; x < nn; x++) d[x] = (u16_)(a[2 * x] + a[2 * x + 1] + b[2 * x] + b[2 * x + 1]); }
        else for (int x = 0; x < nn; x++) { int i = X + x; i = cl526(i < 0 ? -i : i >= W ? 2 * (W - 1) - i : i, W); d[x] = (u16_)(a[2 * i] + a[2 * i + 1] + b[2 * i] + b[2 * i + 1]); }
        if (k != 4096) for (int x = 0; x < nn; x++) { const unsigned q = ((unsigned)d[x] * k) >> 12; d[x] = (u16_)(q < 4095 ? q : 4095); } }
    const int gn = nn - 4, gm = mm - 4;
    for (int y = 0; y < mm; y++) { const u16_ *restrict a = h + (long)y * nn; u16_ *restrict p = t->s + (long)y * gn, *restrict q = t->t + (long)y * gn; for (int x = 0; x < gn; x++) { p[x] = (u16_)((u16_)(a[x] + a[x + 4] + 6 * a[x + 2] + 2) >> 2); q[x] = (u16_)(a[x + 1] + a[x + 3]); } }
    for (int y = 0; y < gm; y++) {
        const u16_ *restrict p0 = t->s + (long)y * gn, *restrict p1 = p0 + gn, *restrict p2 = p1 + gn, *restrict p3 = p2 + gn, *restrict p4 = p3 + gn, *restrict q0 = t->t + (long)y * gn, *restrict q1 = q0 + gn, *restrict q2 = q1 + gn, *restrict q3 = q2 + gn, *restrict q4 = q3 + gn; const int odd = (X + Y + y) & 1; u16_ *restrict G = t->p[odd ^ r->green] + (long)y * gn, *restrict M = t->p[odd ^ r->green ^ 1] + (long)y * gn;     /* the first place of the row: green or not */
        for (int x = 0; x < gn; x++) { const u16_ ss = (u16_)(p0[x] + p4[x] + 6 * p2[x]), ts = (u16_)(q0[x] + q4[x] + 6 * q2[x]), s_ = (u16_)(4 * (p1[x] + p3[x])), tt = (u16_)(4 * (q1[x] + q3[x])); const u16_ a = (u16_)((ss + tt + 1) >> 1), b = (u16_)((ts + s_ + 1) >> 1); M[x] = (u16_)(x & 1 ? b : a); G[x] = (u16_)(x & 1 ? a : b); }
    }
    for (int c = 0; c < 2; c++) {     /* the mean of 8 x 8 in halves, never more than 16 bits */
        u16_ *restrict u = t->v[0], *restrict v = t->v[1]; const u16_ *restrict g = t->p[c];
        for (int y = 0; y < gm; y++) { const u16_ *restrict q = g + (long)y * gn; u16_ *restrict a = v + (long)y * gn, *restrict b = u + (long)y * gn; for (int x = 0; x < gn - 1; x++) b[x] = (u16_)((q[x] + q[x + 1] + 1) >> 1); for (int x = 0; x < gn - 3; x++) a[x] = (u16_)((b[x] + b[x + 2] + 1) >> 1); for (int x = 0; x < n; x++) b[x] = (u16_)((a[x] + a[x + 4] + 1) >> 1); }
        for (int y = 0; y < gm - 1; y++) { const u16_ *restrict a = u + (long)y * gn, *restrict b = a + gn; u16_ *restrict d = v + (long)y * gn; for (int x = 0; x < n; x++) d[x] = (u16_)((a[x] + b[x] + 1) >> 1); }
        for (int y = 0; y < gm - 3; y++) { const u16_ *restrict a = v + (long)y * gn, *restrict b = a + 2 * gn; u16_ *restrict d = u + (long)y * gn; for (int x = 0; x < n; x++) d[x] = (u16_)((a[x] + b[x] + 1) >> 1); }
        for (int y = 0; y < m; y++) { const u16_ *restrict q = g + (long)(y + 3) * gn + 3, *restrict a = u + (long)y * gn, *restrict b = a + 4 * gn; i16_ *restrict d = o[c] + (long)y * st; for (int x = 0; x < n; x++) d[x] = (i16_)((q[x] >> 2) - (((a[x] + b[x] + 1) >> 1) >> 2)); }
    }
}
/** a frame to be compared: its raw picture, GCam's vectors, what is known of the noise (0: nothing yet) */
struct other526 { struct raw526 r; const float *vx, *vy; float s; };
/** one block (bx, by): the first frame against each of n others. Noise known: `ask`, how much each BT x BT tiles ask for the exact step (nx in a row). Not known: `hist` gets the misfits of green against the light */
static void quick526(const struct raw526 *B, const struct other526 *A, int n, int tw, int th, int bx, int by, float *const *ask, int nx, int *const *hist, struct small526 *t) {
    const int X = bx * QT, Y = by * QT, X0 = X * TS - (WIN - TS) / 2, Y0 = Y * TS - (WIN - TS) / 2; i16_ *const pb[2] = {t->b[0], t->b[1]}, *const pa[2] = {t->a[0], t->a[1]}; const float lb = light526(B, X0, Y0, QN, QN); small526(B, 4096, X0 - QB, Y0 - QB, QP, QP, pb, QP, t);
    for (int o = 0; o < n; o++) {
        const struct other526 *A_ = A + o; const int ox = A_->r.ox, oy = A_->r.oy; float e[PER * PER], l[PER * PER]; u8_ in[PER * PER]; float mx = 0, my = 0; int k = 0;
        for (int j = 0; j < PER; j++) for (int i = 0; i < PER; i++) { const int w = j * PER + i, x = X + 2 * i, y = Y + 2 * j; in[w] = 0; if (x >= tw || y >= th) continue; l[w] = mx526(light526(B, X0 + 16 * i - ox, Y0 + 16 * j - oy, WIN, WIN), 0);
            if (A_->s > 0) { float g[2]; for (int c = 0; c < 2; c++) { const i16_ *restrict b = t->b[c] + (long)(16 * j + QB - oy) * QP + 16 * i + QB - ox; float q = 0; for (int v = 0; v < WIN; v++, b += QP) { int s = 0; for (int u = 0; u < WIN; u++) s += (b[u] >> 2) * (b[u] >> 2); q += (float)s; } g[c] = q * (1.f / (WIN * WIN)); }       /* in sums of 4 pixels, as the misfit x 1 / 16 */
                e[w] = (2 * g[0] + QRB526 * g[1]) / (QVAR526 * A_->s * (l[w] + DARK526) * (2 + QRB526)) - 1; if (!(e[w] > TEX526)) continue; }
            in[w] = 1; mx += A_->vx[(long)y * tw + x]; my += A_->vy[(long)y * tw + x]; k++; }
        if (!k) continue; const int cx = fl526(mx / k + .5f), cy = fl526(my / k + .5f); float far = 0;
        for (int w = 0; w < PER * PER; w++) if (in[w]) { const long q = (long)(Y + 2 * (w / PER)) * tw + X + 2 * (w % PER); const float d = mx526(ab526(A_->vx[q] - cx), ab526(A_->vy[q] - cy)); if (d < QF) far = mx526(far, d); else in[w] = 0; }
        const float la = light526(&A_->r, X0 + cx - ox, Y0 + cy - oy, QN, QN); float g = la > .25f && lb > .25f ? lb / la : 1; g = mn526(g, 15); const int R = (int)far + 1, M = QN + 2 * R + 1; small526(&A_->r, g > .98f && g < 1.02f ? 4096 : (unsigned)(g * 4096), X0 - ox + cx - R, Y0 - oy + cy - R, M, M, pa, QM, t);
        for (int w = 0; w < PER * PER; w++) if (in[w]) { const int i = w % PER, j = w / PER; const long q = (long)(Y + 2 * j) * tw + X + 2 * i; const float px = A_->vx[q] - cx + R, py = A_->vy[q] - cy + R; const int ix = (int)px, iy = (int)py; const float fx = px - ix, fy = py - iy; const int c1 = (int)(fx * (1 - fy) * 64 + .5f), c2 = (int)((1 - fx) * fy * 64 + .5f), c3 = (int)(fx * fy * 64 + .5f), c0 = 64 - c1 - c2 - c3; float d[2];
            for (int c = 0; c < 2; c++) { const i16_ *restrict b = t->b[c] + (long)(16 * j + QB - oy) * QP + 16 * i + QB - ox, *restrict a = t->a[c] + (long)(16 * j + iy) * QM + 16 * i + ix; float z[8] = {0, 0, 0, 0, 0, 0, 0, 0};
                for (int v = 0; v < WIN; v++, a += QM, b += QP) { const i16_ *restrict a1 = a + QM; float s[WIN]; for (int u = 0; u < WIN; u++) { const float f = (float)(((c0 * a[u] + c1 * a[u + 1] + c2 * a1[u] + c3 * a1[u + 1] + 32) >> 6) - b[u]); s[u] = f * f; } for (int u = 0; u < 8; u++) z[u] += s[u] + s[u + 8]; } d[c] = lanes526(z) * (1.f / (16 * WIN * WIN)); }
            const float u = 1 / (QVAR526 * (1 + even526(fx) * even526(fy)) * (l[w] + DARK526));
            if (!(A_->s > 0)) { union { float f; int i; } z; z.f = d[0] * u; hist[o][z.f > 0 ? cl526((z.i - (100 << 23)) >> 19, BINS526) : 0]++; continue; }                       /* bins of a sixteenth of a power of two, from 2^-27 on */
            const float a = (2 * d[0] + QRB526 * d[1]) * u / (A_->s * (2 + QRB526)) - 1 - QOWN526 * e[w]; if (a > QFIT526) ask[o][(long)((Y + 2 * j) / BT) * nx + (X + 2 * i) / BT] += mn526(a, 8); }
    }
}
/** the noise out of the misfits of many windows: the tenth part with the smallest. -> s of DARK526's line */
static float level526(const int *hist) { long k = 0, c = 0; int b = 0; for (int i = 0; i < BINS526; i++) k += hist[i]; if (k < 100) return 0; for (; b < BINS526 - 1 && c + hist[b] <= k / 10; b++) c += hist[b]; union { float f; int i; } q; q.i = (100 << 23) + (b << 19) + (1 << 18); return q.f * (1 / .74f); }       /* the tenth lowest of values that scatter by a fifth lies a quarter too low */
/** places for a look at the noise: n blocks spread over all bx x by */
static inline int spot526(int i, int n, int all) { return (int)(((long)i * 2 + 1) * all / (2 * n)); }
/** the blocks that ask, at most `most`: those that ask loudest. -> how many */
static int pick526(const float *ask, int n, int most, int *list) {
    enum { BINS = 256 }; int hist[BINS]; for (int i = 0; i < BINS; i++) hist[i] = 0; int k = 0; for (int i = 0; i < n; i++) if (ask[i] > 0) { hist[cl526((int)(ask[i] * 4), BINS)]++; k++; }
    int b = 0; while (k > most && b < BINS - 1) k -= hist[b++]; int c = 0; for (int i = 0; i < n && c < most; i++) if (ask[i] > 0 && cl526((int)(ask[i] * 4), BINS) >= b) list[c++] = i; return c;
}
#endif
