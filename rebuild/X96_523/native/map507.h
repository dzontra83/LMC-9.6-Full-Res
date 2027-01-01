/* X96_507 (own code), 3: the glow map of a UHDR photo of the 14 mm. X96_445 / X96_497 correct the lens in the finished picture; the map that says how many times brighter each place may shine on an HDR screen is
 * made before that and stayed as the camera sees it: 150 px beside its place (50 MP) at the sides, 400 in the corners. Lamps there had no glow, dark places next to them had it.
 * The same vivo calibration as uw497.h (place), for the map's own size; its values are steps of brightness, so the mean of two neighbours is right. */
static int glow(u8 *p, int w, int h, int xs, int ys, int n, int W, int H, u8 *old) {
    if ((W != 8192 && W != 4096) || H < 1024 || H > W * 3 / 4) return -1;                              /* the pictures uw497.h knows */
    const float a = (float)W / w, b = (float)H / h; if (a < 1 || a > 32 || b > 1.02f * a || a > 1.02f * b) return -1;
    const float k1 = -0.051307f, k2 = 0.015171f, p1 = 0.000123f, p2 = 0.000357f, k5 = -0.023536f, k6 = 0.014256f, s = W / 4096.f, fx = 1698.182744f * s, fy = 1696.500137f * s, cx = 2042.360233f * s, cy = 1548.313918f * s - (W * 3 / 4 - H) * .5f; int m = 0;
    for (int y = 0; y < h; y++) for (int x = 0; x < w; x++) for (int c = 0; c < n; c++) old[((i64)y * w + x) * n + c] = p[(i64)y * ys + x * xs + c];
    for (int y = 0; y < h; y++) {
        const float v = ((y + .5f) * b - .5f - cy) / fy;
        for (int x = 0; x < w; x++) {
            const float u = ((x + .5f) * a - .5f - cx) / fx, r2 = u * u + v * v, g = (1.f + r2 * (k1 + k2 * r2)) / (1.f + r2 * r2 * (k5 + k6 * r2));
            float ox = (cx + (u * g + 2 * p1 * u * v + p2 * (r2 + 2 * u * u)) * fx + .5f) / a - .5f, oy = (cy + (v * g + p1 * (r2 + 2 * v * v) + 2 * p2 * u * v) * fy + .5f) / b - .5f;
            ox = ox < 0 ? 0 : ox > w - 1 ? w - 1 : ox; oy = oy < 0 ? 0 : oy > h - 1 ? h - 1 : oy; m += (ox - x) * (ox - x) + (oy - y) * (oy - y) > .25f;
            int ix = (int)ox, iy = (int)oy; ix = ix > w - 2 ? w - 2 : ix; iy = iy > h - 2 ? h - 2 : iy; const int ex = (int)((ox - ix) * 256 + .5f), ey = (int)((oy - iy) * 256 + .5f); const u8 *q = old + ((i64)iy * w + ix) * n, *r = q + (i64)w * n;
            for (int c = 0; c < n; c++) p[(i64)y * ys + x * xs + c] = (u8)(((256 - ey) * ((256 - ex) * q[c] + ex * q[c + n]) + ey * ((256 - ex) * r[c] + ex * r[c + n]) + 32768) >> 16);
        }
    }
    return m;
}
