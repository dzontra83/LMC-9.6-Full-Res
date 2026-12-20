/* X96_445 mode 4: ultra-wide (14 mm, camera 4) lens distortion correction on GCam's final RGB, in place.
 * Model (Android LENS_DISTORTION convention, radial only, centre principal point so it does not depend on a 0/180 degree
 * rotation of the buffer): a corrected pixel at normalised (x, y) = ((px - cx) / f, (py - cy) / f) samples the
 * camera image at (cx + (px - cx) * g, cy + (py - cy) * g), g = 1 + k1 r^2 + k2 r^4, r^2 = x^2 + y^2.
 * Measured 2026-12-20 from 10 checkerboard shots (50 MP, 8192 x 6144): f = 3369.56 px at 8192 wide, k1 = -0.040415,
 * k2 = 0.012913, RMS 2.4 px. Same focal length as the image: corners are slightly cropped, no empty borders.
 * 0.96 < g <= 1 over the whole frame, so every source pixel is at least as close to the centre (in x and in y) as its
 * output pixel. That allows in-place work: the top half top-down and the bottom half bottom-up, one row buffer for the
 * row being written and one saved copy of the centre row (the only row both halves read). Returns rows written, < 0 =
 * refused. */
#define LDC_MAXROW 32768
static unsigned char ldc_tmp[LDC_MAXROW], ldc_mid[LDC_MAXROW];

static void ldc_row(const unsigned char *p, int w, int h, int xs, int ys, int cs, int y, float cx, float cy, float inv_f,
                    float k1, float k2, int mid, int lo_ok, int hi_ok) {
    float yn = (y - cy) * inv_f, yn2 = yn * yn;
    for (int x = 0; x < w; x++) {
        float xn = (x - cx) * inv_f, r2 = xn * xn + yn2, g = 1.0f + r2 * (k1 + k2 * r2);
        float sx = cx + (x - cx) * g, sy = cy + (y - cy) * g;
        if (sx < 0) sx = 0; if (sx > w - 1) sx = (float)(w - 1);
        if (sy < 0) sy = 0; if (sy > h - 1) sy = (float)(h - 1);
        int x0 = (int)sx, y0 = (int)sy;
        int fx = (int)((sx - x0) * 256.0f + 0.5f), fy = (int)((sy - y0) * 256.0f + 0.5f);
        int x1 = x0 + 1 < w ? x0 + 1 : x0, y1 = y0 + 1 < h ? y0 + 1 : y0;
        if (fy == 256) { y0 = y1; fy = 0; }
        if (fx == 256) { x0 = x1; fx = 0; }
        if (fy == 0) y1 = y0;                        /* never touch a row that is not needed */
        if (y1 > hi_ok) y1 = y0;                     /* bottom pass: rows below are already written */
        if (y0 < lo_ok) y0 = lo_ok;                  /* safety: never read a written row */
        if (y1 < lo_ok) y1 = lo_ok;
        const unsigned char *r0 = y0 == mid ? ldc_mid : p + (long)y0 * ys;
        const unsigned char *r1 = y1 == mid ? ldc_mid : p + (long)y1 * ys;
        const unsigned char *a = r0 + (long)x0 * xs, *b = r0 + (long)x1 * xs, *c = r1 + (long)x0 * xs, *d = r1 + (long)x1 * xs;
        unsigned char *o = ldc_tmp + (long)x * xs;
        for (int k = 0; k < 3; k++) {
            int t = a[k * cs] * (256 - fx) + b[k * cs] * fx, u = c[k * cs] * (256 - fx) + d[k * cs] * fx;
            o[k * cs] = (unsigned char)((t * (256 - fy) + u * fy + 32768) >> 16);
        }
    }
}

static int ldc_rgb(unsigned char *p, int w, int h, int xs, int ys, int cs) {
    if (!p) return -2;
    int big = w > h ? w : h;                         /* landscape or portrait buffer */
    if (!(big == 8192 || big == 4096) || w < 16 || h < 16 || cs < 1 || 2 * cs >= xs) return -3;
    if (ys < w * xs || ys > LDC_MAXROW) return -4;
    float s = big / 8192.0f, inv_f = 1.0f / (3369.56f * s), k1 = -0.040415f, k2 = 0.012913f;
    float cx = (w - 1) * 0.5f, cy = (h - 1) * 0.5f;
    int mid = (int)cy, n = 0;
    for (int i = 0; i < ys; i++) ldc_mid[i] = p[(long)mid * ys + i];
    for (int y = 0; y <= mid; y++) {                 /* top half, reads rows >= y only */
        ldc_row(p, w, h, xs, ys, cs, y, cx, cy, inv_f, k1, k2, mid, y, h - 1);
        unsigned char *row = p + (long)y * ys;
        for (int i = 0; i < w * xs; i++) row[i] = ldc_tmp[i];
        n++;
    }
    for (int y = h - 1; y > mid; y--) {              /* bottom half, reads rows mid..y only (mid from the saved copy) */
        ldc_row(p, w, h, xs, ys, cs, y, cx, cy, inv_f, k1, k2, mid, mid, y);
        unsigned char *row = p + (long)y * ys;
        for (int i = 0; i < w * xs; i++) row[i] = ldc_tmp[i];
        n++;
    }
    return n;
}
