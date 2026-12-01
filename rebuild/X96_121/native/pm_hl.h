/* P350: two fixes on the merged Bayer row pair (RGGB cells: row 0 = R Gr, row 1 = Gb B), applied in pm_fin before
   the output scale. V = merged values (black 64 included), C = 2 where the reference pixel is clipped.
   1. Green balance (PM_GEQ): the quad sub-pixels do not respond alike to light from steep angles (flare around a lamp
      on the UW), so Gr and Gb end up a few % apart and GCam's demosaic turns that into a 2-px green / magenta maze.
      Per cell the ratio eps = sum(Gr - Gb) / sum((Gr + Gb) / 2) over +-PM_GEQR cells of the row pair, from cells
      whose difference is explained by noise plus 10 % (edges and texture are left out of the estimate); |eps| <= 0.1
      is removed (Gr - eps g / 2, Gb + eps g / 2). Detail is untouched: the correction is a smooth per-area offset.
   2. Highlight roll-off (PM_HLR): where two colours of a cell are at or near clip the hue is not known any more (the
      clipped one is too low), and the third colour alone gave cyan rims with a ragged edge around LED headlights.
      The unclipped colours are pushed toward white by s = smoothstep((second brightest - PM_HLR0) / (1020 - PM_HLR0)),
      so the clipped core fades smoothly into the lamp's real colour. Only for near-neutral light (P350b: the darkest
      colour above PM_HLLO; P350 turned a red traffic light's R+G-clipped halo pink), smoothed over 5 cells and two
      row pairs (P350 left a speckled edge). */
#ifndef PM_GEQ
#define PM_GEQ 1
#endif
#ifndef PM_GEQR
#define PM_GEQR 6
#endif
#ifndef PM_HLR
#define PM_HLR 0                                           /* P350C: off - pushing near-clip cells toward white gave GCam green rings (wall spot) and pink halos */
#endif
#ifndef PM_HLR0
#define PM_HLR0 880.f
#endif
#ifndef PM_HLLO
#define PM_HLLO 250.f                                      /* P350b: darkest colour of the cell must be above this .. */
#endif
#ifndef PM_HLLW
#define PM_HLLW 200.f                                      /* .. ramping in over this many codes (near-neutral light) */
#endif
static int pm_geq_n, pm_hlr_n;                     /* log: cells corrected */
static void pm_hl_cells(float (*V)[8192], unsigned char (*C)[8192], int w, int nr, float va, float vb, float* tp, int first) {
    if (nr < 2) return;
    int nc = w >> 1; if (nc > 4096) nc = 4096;
    if (PM_GEQ) {
        float dd[4096], gg[4096];
        for (int c = 0; c < nc; ++c) {
            int x = 2 * c; dd[c] = 0.f; gg[c] = 0.f;
            if (C[0][x] == 2 || C[0][x + 1] == 2 || C[1][x] == 2 || C[1][x + 1] == 2) continue;
            float gr = V[0][x + 1] - 64.f, gb = V[1][x] - 64.f, g = 0.5f * (gr + gb), d = gr - gb;
            if (g < 8.f) continue;
            float var = 2.f * (va * g + vb);
            if (d * d > 9.f * var + 0.01f * g * g) continue;       /* edge / texture: not used for the estimate */
            dd[c] = d; gg[c] = g;
        }
        float sd = 0.f, sg = 0.f; int r = PM_GEQR, nz = 0;
        for (int c = 0; c < r && c < nc; ++c) { sd += dd[c]; sg += gg[c]; }
        for (int c = 0; c < nc; ++c) {
            int a = c + r; if (a < nc) { sd += dd[a]; sg += gg[a]; }
            int b = c - r - 1; if (b >= 0) { sd -= dd[b]; sg -= gg[b]; }
            int x = 2 * c;
            if (sg < 32.f || C[0][x + 1] == 2 || C[1][x] == 2) continue;
            float eps = sd / sg; if (eps > 0.1f) eps = 0.1f; if (eps < -0.1f) eps = -0.1f;
            float g = 0.5f * ((V[0][x + 1] - 64.f) + (V[1][x] - 64.f)); if (g < 0.f) g = 0.f;
            float k = 0.5f * eps * g; V[0][x + 1] -= k; V[1][x] += k;
            if (k > 0.5f || k < -0.5f) ++nz;
        }
        __atomic_fetch_add(&pm_geq_n, nz, __ATOMIC_SEQ_CST);
    }
    if (PM_HLR) {
        /* t per cell from the second-brightest colour, gated by the darkest one (a near-neutral light only: a red
           traffic light or sodium lamp with two colours clipped keeps its colour), then smoothed over 5 cells and
           with the previous row pair (no per-cell speckle at the transition) */
        float tt[4096]; int nz = 0;
        for (int c = 0; c < nc; ++c) {
            int x = 2 * c;
            float R = C[0][x] == 2 ? 1023.f : V[0][x], B = C[1][x + 1] == 2 ? 1023.f : V[1][x + 1];
            float g1 = C[0][x + 1] == 2 ? 1023.f : V[0][x + 1], g2 = C[1][x] == 2 ? 1023.f : V[1][x], G = g1 > g2 ? g1 : g2;
            float hi = R > G ? R : G, lo = R > G ? G : R, sec = B > hi ? hi : (B > lo ? B : lo), mn = B < lo ? B : lo;
            float t = (sec - PM_HLR0) * (1.f / (1020.f - PM_HLR0)); t = t < 0.f ? 0.f : (t > 1.f ? 1.f : t);
            float u = (mn - PM_HLLO) * (1.f / PM_HLLW); u = u < 0.f ? 0.f : (u > 1.f ? 1.f : u);
            tt[c] = t * u * u * (3.f - 2.f * u);
        }
        float sm = 0.f;
        for (int c = 0; c < 2 && c < nc; ++c) sm += tt[c];
        for (int c = 0; c < nc; ++c) {
            if (c + 2 < nc) sm += tt[c + 2]; if (c - 3 >= 0) sm -= tt[c - 3];
            int lo_ = c - 2 < 0 ? 0 : c - 2, hi_ = c + 2 >= nc ? nc - 1 : c + 2;
            float th = sm / (float)(hi_ - lo_ + 1), tv = first ? th : 0.5f * (th + tp[c]);
            tp[c] = th;
            if (tv <= 0.002f) continue;
            float s = tv * tv * (3.f - 2.f * tv); int x = 2 * c;
            for (int j = 0; j < 2; ++j) for (int i = 0; i < 2; ++i) if (C[j][x + i] != 2) V[j][x + i] += s * (1023.f - V[j][x + i]);
            ++nz;
        }
        __atomic_fetch_add(&pm_hlr_n, nz, __ATOMIC_SEQ_CST);
    }
}
