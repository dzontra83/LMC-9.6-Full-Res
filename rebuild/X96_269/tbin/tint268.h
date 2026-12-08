/* X96_268 (own code, GPL-3.0 with libtbin): green tint removed from GCam 9.6's final RGB (owner 2026-12-07 23:15: "the
   same green I was seeing in the dark pictures" on shots with light sources; the X96_247-250 white-balance shift only runs
   in really dark frames without a light source).
   Measurement (every 4th pixel / row, luma 20..200): u = ln(B/G), v = ln(R/G) in 1/100 units; near-neutral samples only
   (|u|, |v| < 0.35, so wood, skin, red objects don't count). Warm / cool light moves (u, v) along roughly v = -0.75 u
   (the black-body line in this gamma space: 2700-4000 K whites measure 0.58-0.85); green / magenta is the normal to
   it, n = (0.6, 0.8). s = median of n . (u, v) over the near-neutral samples; s < 0 = green, > 0 = magenta.
   Correction: the normal component only, s n, so the warmth of lamps stays: R x exp(-0.8 s), B x exp(-0.6 s), all three
   gains divided so grey keeps its luma. Applied when >= 2 % of the samples are near-neutral and s <= -0.01 (green only:
   the owner's tele shot measured +0.03 and is left alone), s clamped at -0.12; fades out above luma 200 (to 0 at 250) and below 10 (0 at 4), as the 248 shader does.
   rf_tint_last: s x 1000 (0 = not applied), read by N.t(). */
static int rf_tint_last;
static float rf_ln100[256]; static int rf_ln_ok;
static float rf_exp(float x) { return 1.0f + x + x * x / 2.0f + x * x * x / 6.0f + x * x * x * x / 24.0f; }   /* |x| <= 0.1 */
static void rf_tint(unsigned char* p, int w, int h, int xs, int ys, int cs) {
    rf_tint_last = 0;
    if (!rf_ln_ok) {                                                     /* no libm: ln by halving + atanh series */
        for (int i = 0; i < 256; i++) {
            double x = i < 1 ? 0.5 : (double)i, e = 0; while (x > 1.5) { x *= 0.5; e += 1; } while (x < 0.75) { x *= 2; e -= 1; }
            double z = (x - 1) / (x + 1), z2 = z * z, t = z, sm = 0; for (int k = 1; k < 30; k += 2) { sm += t / k; t *= z2; }
            rf_ln100[i] = (float)(100.0 * (2 * sm + e * 0.69314718055994531));
        }
        rf_ln_ok = 1;
    }
    unsigned hist[181]; for (int i = 0; i < 181; ++i) hist[i] = 0;
    unsigned tot = 0, n = 0;
    for (int y = 2; y < h; y += 4) {
        const unsigned char* r = p + (i64)y * ys;
        for (int x = 2; x < w; x += 4) {
            const unsigned char* q = r + (i64)x * xs; int R = q[0], G = q[cs], B = q[2 * cs]; ++tot;
            int Y = (77 * R + 150 * G + 29 * B + 128) >> 8;
            if (Y < 20 || Y > 200) continue;
            float u = rf_ln100[B] - rf_ln100[G], v = rf_ln100[R] - rf_ln100[G];
            if (u <= -35.0f || u >= 35.0f || v <= -35.0f || v >= 35.0f) continue;
            float s = 0.6f * u + 0.8f * v;                                 /* within +-49 */
            ++hist[(int)(s + 90.5f)]; ++n;
        }
    }
    if (!tot || n * 50 < tot) return;
    unsigned a = 0; int mi = 90;
    for (int i = 0; i < 181; ++i) { a += hist[i]; if (2 * a >= n) { mi = i; break; } }
    float s = (float)(mi - 90) / 100.0f;
    if (s > -0.01f) return;                                             /* green only (owner's complaint); magenta left alone */
    if (s < -0.12f) s = -0.12f;
    float gR = rf_exp(-0.8f * s), gB = rf_exp(-0.6f * s), k = (77.0f * gR + 150.0f + 29.0f * gB) / 256.0f;
    int qR = (int)(gR / k * 4096.0f + 0.5f), qG = (int)(4096.0f / k + 0.5f), qB = (int)(gB / k * 4096.0f + 0.5f);
    int wt[256];                                                          /* x256: fade in shadows and highlights */
    for (int Y = 0; Y < 256; ++Y) {
        int f = Y <= 4 ? 0 : Y >= 10 ? 256 : (Y - 4) * 256 / 6;
        if (Y > 200) f = Y >= 250 ? 0 : f * (250 - Y) / 50;
        wt[Y] = f;
    }
    for (int y = 0; y < h; ++y) {
        unsigned char* r = p + (i64)y * ys;
        for (int x = 0; x < w; ++x) {
            unsigned char* q = r + (i64)x * xs; int R = q[0], G = q[cs], B = q[2 * cs];
            int f = wt[(77 * R + 150 * G + 29 * B + 128) >> 8]; if (!f) continue;
            int R2 = (R * qR + 2048) >> 12, G2 = (G * qG + 2048) >> 12, B2 = (B * qB + 2048) >> 12;
            R2 = R + (((R2 - R) * f) >> 8); G2 = G + (((G2 - G) * f) >> 8); B2 = B + (((B2 - B) * f) >> 8);
            q[0] = (unsigned char)(R2 < 0 ? 0 : R2 > 255 ? 255 : R2); q[cs] = (unsigned char)(G2 < 0 ? 0 : G2 > 255 ? 255 : G2);
            q[2 * cs] = (unsigned char)(B2 < 0 ? 0 : B2 > 255 ? 255 : B2);
        }
    }
    rf_tint_last = (int)(s * 1000.0f + (s < 0 ? -0.5f : 0.5f));
}
