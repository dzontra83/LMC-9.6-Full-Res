/* X96_276 highlight colour rebuild (opt-in, Download/x96_hl276_on.txt or the app's Experimental list).
   On a 50 MP quad RAW16 frame (10-bit, black 64, white 1023) before GCam / ER: 4x4 blocks (one 2x2 cell per CFA
   colour) whose cells reach the clip level get the colour of the nearest unclipped bright blocks (the glow around
   a lamp), propagated into the clipped area. Clipped cells are rebuilt with that colour ratio and the whole block
   is kept just below white, so the brightest part of a lamp keeps its hue instead of turning white. Blocks that are
   not clipped are not touched. Clipped areas whose bounding box exceeds HL_MAXB blocks (a blown sky) are left alone.
   Returns the number of rebuilt blocks, 0 when nothing is clipped, < 0 when skipped (-1 args, -2 area too big). */
#define HL_BLACK 64.f
#define HL_WHITE 1023
#define HL_CLIP 1000              /* a cell with a pixel >= this is clipped */
#define HL_MAXB 640               /* max bounding box of clipped blocks (+ margin), in blocks per side */
#define HL_MARGIN 24              /* blocks searched around the clipped area for the glow colour */
#define HL_CAP (0.94f * (HL_WHITE - HL_BLACK))
static float hl_ratio[HL_MAXB * HL_MAXB][4];
static unsigned char hl_state[HL_MAXB * HL_MAXB];      /* 0 none, 1 glow (ratio known), 2 clipped, 3 clipped + ratio filled */
static int hl_list[HL_MAXB * HL_MAXB];

static void hl_cells(const unsigned char* base, int rs, int bx, int by, float m[4], int clip[4]) {
    for (int c = 0; c < 4; c++) {
        int cy = (c >> 1) * 2, cx = (c & 1) * 2, mx = 0, s = 0;
        for (int dy = 0; dy < 2; dy++) {
            const u16* r = (const u16*)(base + (i64)rs * (by * 4 + cy + dy)) + bx * 4 + cx;
            for (int dx = 0; dx < 2; dx++) { int v = r[dx]; s += v; if (v > mx) mx = v; }
        }
        m[c] = s * 0.25f - HL_BLACK; if (m[c] < 0) m[c] = 0; clip[c] = mx >= HL_CLIP;
    }
}

static int hl_run(unsigned char* base, int rs, int w, int h) {
    if (!base || w < 16 || h < 16 || rs < w * 2) return -1;
    int BW = w / 4, BH = h / 4, x0 = BW, y0 = BH, x1 = -1, y1 = -1;
    for (int by = 0; by < BH; by++) {                              /* 1. bounding box of clipped blocks (fast scan) */
        for (int y = by * 4; y < by * 4 + 4; y++) {
            const u16* r = (const u16*)(base + (i64)rs * y);
            for (int x = 0; x < w; x++) if (r[x] >= HL_CLIP) {
                int bx = x >> 2; if (bx < x0) x0 = bx; if (bx > x1) x1 = bx; if (by < y0) y0 = by; if (by > y1) y1 = by;
            }
        }
    }
    if (x1 < 0) return 0;
    x0 -= HL_MARGIN; y0 -= HL_MARGIN; x1 += HL_MARGIN; y1 += HL_MARGIN;
    if (x0 < 0) x0 = 0; if (y0 < 0) y0 = 0; if (x1 >= BW) x1 = BW - 1; if (y1 >= BH) y1 = BH - 1;
    int gw = x1 - x0 + 1, gh = y1 - y0 + 1;
    if (gw > HL_MAXB || gh > HL_MAXB) return -2;
    int nl = 0;
    for (int gy = 0; gy < gh; gy++) for (int gx = 0; gx < gw; gx++) {   /* 2. classify blocks */
        float m[4]; int cl[4], i = gy * gw + gx; hl_cells(base, rs, x0 + gx, y0 + gy, m, cl);
        hl_state[i] = 0;
        if (cl[0] | cl[1] | cl[2] | cl[3]) { hl_state[i] = 2; hl_list[nl++] = i; continue; }
        float mx = m[0]; for (int c = 1; c < 4; c++) if (m[c] > mx) mx = m[c];
        if (mx > 0.30f * (HL_WHITE - HL_BLACK)) { hl_state[i] = 1; for (int c = 0; c < 4; c++) hl_ratio[i][c] = m[c] / mx; }
    }
    for (int it = 0; it < 2 * HL_MARGIN + 64; it++) {              /* 3. carry the glow colour into the clipped area */
        int changed = 0;
        for (int k = 0; k < nl; k++) {
            int i = hl_list[k]; if (hl_state[i] != 2) continue;
            int gy = i / gw, gx = i % gw, n = 0; float acc[4] = {0, 0, 0, 0};
            for (int dy = -1; dy <= 1; dy++) for (int dx = -1; dx <= 1; dx++) {
                int yy = gy + dy, xx = gx + dx; if ((!dx && !dy) || yy < 0 || xx < 0 || yy >= gh || xx >= gw) continue;
                int j = yy * gw + xx; if (hl_state[j] != 1 && hl_state[j] != 3) continue;
                for (int c = 0; c < 4; c++) acc[c] += hl_ratio[j][c]; n++;
            }
            if (n) { for (int c = 0; c < 4; c++) hl_ratio[i][c] = acc[c] / n; hl_state[i] = 4; changed++; }
        }
        for (int k = 0; k < nl; k++) if (hl_state[hl_list[k]] == 4) hl_state[hl_list[k]] = 3;   /* filled this pass */
        if (!changed) break;
    }
    int done = 0;
    for (int k = 0; k < nl; k++) {                                  /* 4. rebuild */
        int i = hl_list[k]; if (hl_state[i] != 3) continue;
        int bx = x0 + i % gw, by = y0 + i / gw; float m[4], t[4], *r = hl_ratio[i]; int cl[4];
        hl_cells(base, rs, bx, by, m, cl);
        float rmx = 0; for (int c = 0; c < 4; c++) if (r[c] > rmx) rmx = r[c];
        if (rmx <= 0.f) continue;
        float s = 0, su = 0; int nu = 0;
        for (int c = 0; c < 4; c++) if (r[c] > 0.05f * rmx) {
            float e = m[c] / r[c];
            if (cl[c]) { if (e > s) s = e; } else { su += e; nu++; }  /* clipped: lower bound; unclipped: estimate */
        }
        if (nu) { float e = su / nu; if (e > s) s = e; }
        float mx = 0;
        for (int c = 0; c < 4; c++) { t[c] = cl[c] ? s * r[c] : m[c]; if (t[c] > mx) mx = t[c]; }
        float k2 = mx > HL_CAP ? HL_CAP / mx : 1.f;
        for (int c = 0; c < 4; c++) {
            float f = m[c] > 1.f ? t[c] * k2 / m[c] : 1.f;
            int cy = (c >> 1) * 2, cx = (c & 1) * 2;
            for (int dy = 0; dy < 2; dy++) {
                u16* row = (u16*)(base + (i64)rs * (by * 4 + cy + dy)) + bx * 4 + cx;
                for (int dx = 0; dx < 2; dx++) {
                    float v = HL_BLACK + (row[dx] - HL_BLACK) * f;
                    if (v < HL_BLACK) v = HL_BLACK; if (v > HL_WHITE) v = HL_WHITE;
                    row[dx] = (u16)(v + 0.5f);
                }
            }
        }
        done++;
    }
    return done;
}
