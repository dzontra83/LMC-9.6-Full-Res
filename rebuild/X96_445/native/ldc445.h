/* X96_445 mode 4: ultra-wide (14 mm, camera 4) lens distortion correction on GCam's final RGB, in place.
 * vivo's own factory calibration for this lens (/vendor/camera3rd/nti/LDC_packdata.dat, read by the stock
 * previewDC / VAS distortion engine; woiRect 0,0,4096,3072), OpenCV rational model in sensor orientation:
 *   fx 1698.182744, fy 1696.500137, cx 2042.360233, cy 1548.313918 (4096 x 3072; x2 for 8192 x 6144)
 *   k1 -0.051307, k2 0.015171, p1 0.000123, p2 0.000357, k3 0, k4 0, k5 -0.023536, k6 0.014256
 * Checked against the owner's 10 checkerboard shots (JPEG is the buffer rotated 180 degrees): RMS 2.21 px, better than
 * our own fit (2.45 px). A corrected pixel (x, y) = ((px - cx) / fx, (py - cy) / fy) samples the camera image at
 *   g = (1 + k1 r^2 + k2 r^4) / (1 + k5 r^4 + k6 r^6),  xd = x g + 2 p1 x y + p2 (r^2 + 2 x^2),  yd = y g + p1 (r^2 + 2 y^2) + 2 p2 x y.
 * Same intrinsics in and out: corners cropped (g >= 0.918), never empty. In place: rows above cy top-down, rows below
 * bottom-up. A source row is always within 1 px "outward" of its output row (max 0.49 px measured), so a ring of the
 * last originals per pass plus a saved band around cy is enough. Returns rows written, < 0 = refused. */
#define LDC_MAXROW 32768
#define LDC_R 8          /* ring rows per pass */
#define LDC_S 8          /* saved band = cy +- LDC_S */
static unsigned char ldc_tmp[LDC_MAXROW], ldc_ring[LDC_R][LDC_MAXROW], ldc_band[2 * LDC_S + 1][LDC_MAXROW];

typedef struct { const unsigned char *p; int ys, h, y, mid, top; } ldc_src;

static const unsigned char *ldc_rowp(const ldc_src *s, int r) {
    if (r < 0) r = 0;
    if (r > s->h - 1) r = s->h - 1;
    if (s->top) {
        if (r < s->y) { if (r < s->y - (LDC_R - 1)) r = s->y - (LDC_R - 1); if (r < 0) r = 0; return ldc_ring[r % LDC_R]; }
        return s->p + (long)r * s->ys;                       /* rows >= y not written yet */
    }
    if (r > s->y) { if (r > s->y + (LDC_R - 1)) r = s->y + (LDC_R - 1); return ldc_ring[r % LDC_R]; }
    if (r <= s->mid) { if (r < s->mid - LDC_S) r = s->mid - LDC_S; if (r < 0) r = 0; return ldc_band[r - (s->mid - LDC_S)]; }
    return s->p + (long)r * s->ys;
}

static void ldc_row(const ldc_src *S, int w, int xs, int cs, float fx, float fy, float cx, float cy) {
    const float k1 = -0.051307f, k2 = 0.015171f, p1 = 0.000123f, p2 = 0.000357f, k5 = -0.023536f, k6 = 0.014256f;
    float y = (S->y - cy) / fy, yy = y * y, ifx = 1.0f / fx;
    for (int px = 0; px < w; px++) {
        float x = (px - cx) * ifx, r2 = x * x + yy;
        float g = (1.0f + r2 * (k1 + k2 * r2)) / (1.0f + r2 * r2 * (k5 + k6 * r2));
        float xd = x * g + 2.0f * p1 * x * y + p2 * (r2 + 2.0f * x * x);
        float yd = y * g + p1 * (r2 + 2.0f * yy) + 2.0f * p2 * x * y;
        float sx = cx + xd * fx, sy = cy + yd * fy;
        if (sx < 0) sx = 0; if (sx > w - 1) sx = (float)(w - 1);
        if (sy < 0) sy = 0; if (sy > S->h - 1) sy = (float)(S->h - 1);
        int x0 = (int)sx, y0 = (int)sy;
        int fxw = (int)((sx - x0) * 256.0f + 0.5f), fyw = (int)((sy - y0) * 256.0f + 0.5f);
        if (fxw == 256) { x0++; fxw = 0; }
        if (fyw == 256) { y0++; fyw = 0; }
        if (x0 > w - 1) x0 = w - 1;
        if (y0 > S->h - 1) y0 = S->h - 1;
        int x1 = x0 + 1 < w ? x0 + 1 : x0, y1 = (fyw && y0 + 1 < S->h) ? y0 + 1 : y0;
        const unsigned char *r0 = ldc_rowp(S, y0), *r1 = ldc_rowp(S, y1);
        const unsigned char *a = r0 + (long)x0 * xs, *b = r0 + (long)x1 * xs, *c = r1 + (long)x0 * xs, *d = r1 + (long)x1 * xs;
        unsigned char *o = ldc_tmp + (long)px * xs;
        for (int k = 0; k < 3; k++) {
            int t = a[k * cs] * (256 - fxw) + b[k * cs] * fxw, u = c[k * cs] * (256 - fxw) + d[k * cs] * fxw;
            o[k * cs] = (unsigned char)((t * (256 - fyw) + u * fyw + 32768) >> 16);
        }
    }
}

static void ldc_copy(unsigned char *dst, const unsigned char *src, int n) { for (int i = 0; i < n; i++) dst[i] = src[i]; }

static int ldc_rgb(unsigned char *p, int w, int h, int xs, int ys, int cs) {
    if (!p) return -2;
    /* sensor-orientation landscape buffer only: 8192 x 6144 (50 MP) or 4096 x 3072 (12 MP), centred crops allowed */
    if (!(w == 8192 || w == 4096) || h < 64 || h > w * 3 / 4 || cs < 1 || 2 * cs >= xs) return -3;
    if (ys < w * xs || ys > LDC_MAXROW) return -4;
    float s = w / 4096.0f;
    float fx = 1698.182744f * s, fy = 1696.500137f * s, cx = 2042.360233f * s;
    float cy = 1548.313918f * s - (w * 3 / 4 - h) * 0.5f;      /* a 16:9 output is a centred crop of 4:3 */
    int mid = (int)cy, n = 0, rowb = w * xs;
    if (mid < LDC_S || mid > h - 1 - LDC_S) return -6;
    for (int i = 0; i <= 2 * LDC_S; i++) ldc_copy(ldc_band[i], p + (long)(mid - LDC_S + i) * ys, rowb);
    ldc_src S = { p, ys, h, 0, mid, 1 };
    for (int y = 0; y <= mid; y++) {                           /* top part, top-down */
        S.y = y; ldc_row(&S, w, xs, cs, fx, fy, cx, cy);
        unsigned char *row = p + (long)y * ys;
        ldc_copy(ldc_ring[y % LDC_R], row, rowb); ldc_copy(row, ldc_tmp, rowb); n++;
    }
    S.top = 0;
    for (int y = h - 1; y > mid; y--) {                        /* bottom part, bottom-up */
        S.y = y; ldc_row(&S, w, xs, cs, fx, fy, cx, cy);
        unsigned char *row = p + (long)y * ys;
        ldc_copy(ldc_ring[y % LDC_R], row, rowb); ldc_copy(row, ldc_tmp, rowb); n++;
    }
    return n;
}
