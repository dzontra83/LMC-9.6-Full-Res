/* X96_253: burst noise statistics (log + merge model) and the black-level fix, out of the JNI part of tbin.c so the
   host tests run them (N.f calls them as before; pfin.h runs them on the worker threads). */
#define NB_GX 64
#define NB_GY 48
#define NZ_N 512
static u16 nz_prev[NB_GX * NB_GY * NZ_N];
static int nz_have, nz_frames; static i64 nz_prevsum;
static char nz_txt[800];
static float nz_m[NB_GX * NB_GY], nz_v[NB_GX * NB_GY];
static void nz_puti(char** p, i64 v) { char t[24]; int n = 0; if (v < 0) { *(*p)++ = '-'; v = -v; } do { t[n++] = (char)('0' + v % 10); v /= 10; } while (v); while (n) *(*p)++ = t[--n]; }
static void nz_puts(char** p, const char* s) { while (*s) *(*p)++ = *s++; }
static void nz_reset(void) { nz_have = 0; }
static void nz_measure(const u16* d, int w, int h) {
    char* o = nz_txt; nz_txt[0] = 0;
    int nb = 0; i64 tot = 0;
    for (int by = 0; by < NB_GY; ++by) for (int bx = 0; bx < NB_GX; ++bx) {
        int x0 = bx * 128 + 48, y0 = by * 128 + 48; if (x0 + 32 > w || y0 + 32 > h) continue;
        u16* pv = nz_prev + (i64)(by * NB_GX + bx) * NZ_N; int k = 0; i64 s = 0, sd = 0, sd2 = 0; int clip = 0;
        for (int y = 0; y < 32; ++y) for (int x = (y & 1) ^ 1; x < 32; x += 2) {
            int v = d[(i64)(y0 + y) * OW + x0 + x]; if (v >= 1000) clip = 1;
            s += v; int df = v - pv[k]; sd += df; sd2 += (i64)df * df; pv[k] = (u16)v; ++k;
        }
        tot += s;
        if (nz_have && !clip) { float m = (float)s / k, md = (float)sd / k; nz_m[nb] = m; nz_v[nb] = ((float)sd2 / k - md * md) * 0.5f; ++nb; }
    }
    int was = nz_have; i64 ps = nz_prevsum; nz_prevsum = tot; nz_have = 1;
    if (!was) { nz_frames = 1; nz_puts(&o, "noise first"); *o = 0; return; }
    if (ps <= 0 || (tot - ps) * 10 > ps || (ps - tot) * 10 > ps) { nz_frames = 1; nz_puts(&o, "noise newburst"); *o = 0; return; }
    ++nz_frames;
    /* 12 signal bins over x in (0, 1) (log spaced from 0.004), 25th percentile of the variance in each */
    double sw = 0, sx = 0, sy = 0, sxx = 0, sxy = 0; int used = 0;
    for (int b = 0; b < 12; ++b) {
        float lo = 0.004f, hi = 0.004f; for (int i = 0; i < b; ++i) lo *= 1.6f; hi = lo * 1.6f;
        static float tmp[NB_GX * NB_GY]; int n = 0; double xs = 0;
        for (int i = 0; i < nb; ++i) { float x = (nz_m[i] - 64.f) / 959.f; if (x >= lo && x < hi) { tmp[n++] = nz_v[i]; xs += x; } }
        if (n < 6) continue;
        int q = n / 4; /* partial selection of the q-th smallest */
        { int lo2 = 0, hi2 = n - 1;                                  /* quickselect: tmp[q] = q-th smallest */
          while (lo2 < hi2) { float pv2 = tmp[(lo2 + hi2) >> 1]; int i = lo2, j = hi2;
            while (i <= j) { while (tmp[i] < pv2) ++i; while (tmp[j] > pv2) --j; if (i <= j) { float t = tmp[i]; tmp[i] = tmp[j]; tmp[j] = t; ++i; --j; } }
            if (q <= j) hi2 = j; else if (q >= i) lo2 = i; else break; } }
        double x = xs / n, y = 1.045 * tmp[q] / (959.0 * 959.0)   /* 25th pct of a 512-sample variance ~ 0.957 of the mean */, wgt = n / (y * y + 1e-18);
        sw += wgt; sx += wgt * x; sy += wgt * y; sxx += wgt * x * x; sxy += wgt * x * y; ++used;
        if (used <= 12) { nz_puts(&o, used == 1 ? "noise bins" : ""); nz_puts(&o, " "); nz_puti(&o, (i64)(x * 1000)); nz_puts(&o, ":"); nz_puti(&o, (i64)(y * 1e9)); }
    }
    if (used >= 2) {
        double den = sw * sxx - sx * sx, S = den != 0 ? (sw * sxy - sx * sy) / den : 0, O = (sy - S * sx) / sw;
        nzS = S; nzO = O; nzfit = S > 0 && O > -1e-3;                    /* P246: the merge's noise model */
        nz_puts(&o, " | fit S="); nz_puti(&o, (i64)(S * 1e9)); nz_puts(&o, "e-9 O="); nz_puti(&o, (i64)(O * 1e9)); nz_puts(&o, "e-9 frames=");
        nz_puti(&o, nz_frames);
    } else nz_puts(&o, "noise nofit");
    *o = 0;
}
/* log (bl_fix line): ' ergpu=rc,ms,ok/frames[,err][ chk=ndiff/maxdiff] pool=busy/made'; rc 1 = off (x96_ergpu252_off.txt) */
static void q_gpu_log(char** o) {
    if (q_grc == 1 && !q_gfr) return;
    nz_puts(o, " ergpu="); nz_puti(o, q_grc); nz_puts(o, ","); nz_puti(o, q_gms); nz_puts(o, ","); nz_puti(o, q_gok); nz_puts(o, "/"); nz_puti(o, q_gfr);
    if (q_gerr) { nz_puts(o, ","); nz_puti(o, q_gerr); }
    if (q_gndiff >= 0) { nz_puts(o, " chk="); nz_puti(o, q_gndiff); nz_puts(o, "/"); nz_puti(o, q_gmaxd); }
    nz_puts(o, " pool="); nz_puti(o, q_inuse()); nz_puts(o, "/"); nz_puti(o, q_mapped());   /* X96_253 rev 4: busy / made */
    if (q_gwms != -2) { nz_puts(o, " warm="); nz_puti(o, q_gwrc); nz_puts(o, ","); nz_puti(o, q_gwms); q_gwms = -2; }   /* X96_253, once */
    q_gfr = 0; q_gok = 0; q_gerr = 0; q_gndiff = -1; q_gmaxd = -1;
}

#ifndef BLFIX
#define BLFIX 1
#endif
#define BL_T 64
static float bl_m[(OW / BL_T) * (OH / BL_T)][4]; static float bl_l[(OW / BL_T) * (OH / BL_T)];
/* X96_253: bl_fix split for the worker threads (pfin.h): bl_setup, bl_sums per tile row, bl_decide (log + offsets;
   0 = kept), then the dither, whose generator steps only on changed pixels: bl_count_row gives each row's step count,
   so every row can start from a jump ahead of the frame seed (bl_dither_row). bl_fix = all of it in sequence. */
static int bl_gx, bl_gy, bl_ip[4];
static void bl_setup(void) {
    /* X96_053D: active area only (qj.w x qj.h, e.g. 8160 x 6144 on tele): the padding columns at the right edge hold
       ~20 DN dummy data and pulled the estimate to -22 DN (053C log: every shot 'kept'). */
    int aw = qj.w > 0 && qj.w <= OW ? qj.w : OW, ah = qj.h > 0 && qj.h <= OH ? qj.h : OH;
    bl_gx = aw / BL_T; bl_gy = ah / BL_T;
}
static void bl_sums(const u16* d, int ty) {
    for (int tx = 0; tx < bl_gx; ++tx) { int n = ty * bl_gx + tx;
        i64 sm[4] = { 0, 0, 0, 0 };
        for (int y = 0; y < BL_T; ++y) { const u16* r = d + (i64)(ty * BL_T + y) * OW + tx * BL_T; int c0 = (y & 1) << 1;
            unsigned s0 = 0, s1 = 0;                     /* X96_251: per-row 32-bit sums (same totals; was hand-patched NEON) */
            for (int x = 0; x < BL_T; x += 2) { s0 += r[x]; s1 += r[x + 1]; }
            sm[c0] += s0; sm[c0 + 1] += s1; }
        float k = 1.f / (BL_T * BL_T / 4);
        for (int c = 0; c < 4; ++c) bl_m[n][c] = (float)sm[c] * k;
        bl_l[n] = bl_m[n][0] + bl_m[n][1] + bl_m[n][2] + bl_m[n][3];
    }
}
static int bl_decide(void) {
    char* o = nz_txt; while (*o) ++o; if (o > nz_txt + 720) o = nz_txt + 720;
    int n = bl_gx * bl_gy;
    int want = n / 100; if (want < 8) want = 8;
    double acc[4] = { 0, 0, 0, 0 }; float lsum = 0.f;
    for (int i = 0; i < want; ++i) { int b = 0; for (int j = 1; j < n; ++j) if (bl_l[j] < bl_l[b]) b = j;
        for (int c = 0; c < 4; ++c) acc[c] += bl_m[b][c]; lsum += bl_l[b]; bl_l[b] = 1e30f; }
    float dl[4]; int ok = lsum / want <= 4 * 64 + 8;
    for (int c = 0; c < 4; ++c) { dl[c] = (float)(acc[c] / want) - 64.f; if (dl[c] < -1.f || dl[c] > 3.f) ok = 0; }
    nz_puts(&o, " | bl R/Gr/Gb/B x100="); for (int c = 0; c < 4; ++c) { nz_puti(&o, (i64)(dl[c] * 100.f)); nz_puts(&o, c < 3 ? "/" : ""); }
    /* X96_270: covered-lens dump (owner 06:49, ISO 2399): black is 64.45 / 64.48 / 64.48 / 64.22, i.e. 64; the estimate
       above reads scene light (06:49: +1.9 / +2.3 / +2.3 / +0.6 'fixed') and pulled more green than blue out of the ER
       shadows. Off by default; Download/x96_blfix270_on.txt restores it. */
    if (ok && !q_gmarker("/storage/emulated/0/Download/x96_blfix270_on.txt")) { nz_puts(&o, " off(270)"); q_gpu_log(&o); *o = 0; return 0; }
    nz_puts(&o, ok ? " fixed" : " kept"); q_gpu_log(&o); *o = 0;
    if (!ok) return 0;
    for (int c = 0; c < 4; ++c) bl_ip[c] = dl[c] > 0.f ? (int)(dl[c] * 65536.f + 0.5f) : 0;
    return 1;
}
static int bl_count_row(const u16* d, int y) {
    const u16* r = d + (i64)y * OW; int c0 = (y & 1) << 1, n = 0;
    for (int x = 0; x < OW; ++x) { int c = c0 + (x & 1); if (bl_ip[c] && r[x] < 1023) ++n; }
    return n;
}
static void bl_dither_row(u16* d, int y, unsigned* rngp) {
    const int* ip = bl_ip; unsigned rng = *rngp;
    typedef unsigned bv4 __attribute__((vector_size(16)));
    const bv4 A = {1664525u, 1664525u * 1664525u, 1664525u * 1664525u * 1664525u, 1664525u * 1664525u * 1664525u * 1664525u};
    const bv4 C = {1013904223u, 1013904223u * (1664525u + 1u), 1013904223u * (1664525u * 1664525u + 1664525u + 1u),
                   1013904223u * (1664525u * 1664525u * 1664525u + 1664525u * 1664525u + 1664525u + 1u)};
    { u16* r = d + (i64)y * OW; int c0 = (y & 1) << 1;
        int i0 = ip[c0], i1 = ip[c0 + 1], both = i0 && i1, x = 0;
        if (both) for (; x + 4 <= OW; x += 4) {
            if (r[x] >= 1023 || r[x + 1] >= 1023 || r[x + 2] >= 1023 || r[x + 3] >= 1023) {
                for (int k = 0; k < 4; ++k) { int c = c0 + ((x + k) & 1); int v = r[x + k]; if (v >= 1023) continue;
                    rng = rng * 1664525u + 1013904223u; int sub = (ip[c] + (int)(rng >> 16)) >> 16;
                    int ov = v - sub; r[x + k] = (u16)(ov < 0 ? 0 : ov); }
                continue;
            }
            bv4 rv = A * rng + C; rng = rv[3];
            for (int k = 0; k < 4; ++k) { int sub = ((k & 1 ? i1 : i0) + (int)(rv[k] >> 16)) >> 16; int ov = (int)r[x + k] - sub; r[x + k] = (u16)(ov < 0 ? 0 : ov); }
        }
        for (; x < OW; ++x) { int c = c0 + (x & 1); if (!ip[c]) continue; int v = r[x]; if (v >= 1023) continue;
            rng = rng * 1664525u + 1013904223u; int sub = (ip[c] + (int)(rng >> 16)) >> 16;
            int ov = v - sub; r[x] = (u16)(ov < 0 ? 0 : ov); } }
    *rngp = rng;
}
static void bl_fix(u16* d) {
    bl_setup();
    for (int ty = 0; ty < bl_gy; ++ty) bl_sums(d, ty);
    if (!bl_decide()) return;
    unsigned rng = 0x9e3779b9u;
    for (int y = 0; y < OH; ++y) bl_dither_row(d, y, &rng);
}
