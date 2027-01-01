/* X96_521, the step itself: no place of a photo is lifted further than its brightest colour can hold.
 * Lamps, their light on a wall, the sun and bright windows came out as flat patches of a wrong colour with a hard edge, for two reasons:
 *  1. In the frame that a photo is laid on, green reaches its limit first; red and blue still go on (warm light 1.5 and 2.5 times as far, the sun 2.2 and 1.7 times). GCam takes such a place for white.
 *  2. GCam's local tone mapping gives red, green and blue up to 1.45 times white. Two steps later (the highlight scale, which wants 0.69 there but has a floor of 0.78, and the shadow levels, up to 1.7 times more)
 *     each colour is cut at white by itself: first red, then green, then blue. Orange light turns yellow, then white, at a sharp line, however little of it is burnt in the RAW.
 * Here, on GCam's small picture (a quarter wide, linear light, 12 bits), right after these steps: green is carried on from red and blue with the colour of the light around the place, the two steps are followed without
 * their cuts, and where the brightest colour goes over white the light is bent over a soft shoulder: half with one factor for all three colours (keeps the colour), half colour by colour (goes over yellow to white, as light
 * does on film), over a smooth map of the local peak. Where nothing goes over white nearby, nothing is touched, bit for bit. Portable C, no library functions. */
typedef signed short i16; typedef unsigned short u16; typedef unsigned u32;
typedef struct { int w, h, sx, sy, sc; i16 *p; } pic;                                  /* three planes; steps to the next pixel, row, colour */
enum { WHITE = 4095, GW = 320, GH = 320, SHADE = 64 * 64 * 3, WIDE = 8192 };           /* the maps are not larger than GW x GH cells */
struct tone {
    float knee, bend, pale;                                                            /* setting */
    int w, h, sw, sh, raw, cut, over, cells, burnt, fits, places; float peak;          /* size; lens shading map; 1: the RAW picture is there; what the photo was: values the haze step cut, its limit, cells over white, places at the RAW limit, 1: our colours fit GCam's, places over white */
    float gain[3], ccm[9], shade[SHADE];                                               /* gains of the small RAW picture, colour matrix (row by row), lens shading */
    i16 *u, *r;                                                                        /* small pictures kept, closely packed: before the haze step; the RAW one before the colour step (value = 32766 x, over 0.9 an eighth as steep) */
    float f[8192];                                                                     /* what the haze step makes of a value, carried on over its cut */
    float g[GW * GH], c[3][GW * GH], t[GW * GH];                                       /* maps: peak, colour of the light around, room */
    i16 row[3][WIDE]; unsigned char some[WIDE];
};

static inline float max3(const float *a) { float m = a[0] > a[1] ? a[0] : a[1]; return a[2] > m ? a[2] : m; }
static inline float luma(const float *a) { return .299f * a[0] + .587f * a[1] + .114f * a[2]; }
static inline float step(float a, float b, float x) { x = (x - a) / (b - a); x = x < 0 ? 0 : x > 1 ? 1 : x; return x * x * (3 - 2 * x); }
static inline float light(int v) { return v <= 0 ? 0 : v <= 29490 ? v * (1 / 32766.f) : (29490 + 8.f * (v - 29490)) * (1 / 32766.f); }
/** a ^ b for a from 1 on, good to 1 / 10000 */
static inline float power(float a, float b) {
    union { float f; u32 i; } x = {a}; float e = (float)((int)(x.i >> 23) - 127), m; x.i = (x.i & 0x7fffff) | 0x3f800000; m = x.f; if (m > 1.41421356f) { m *= .5f; e++; }
    float s = (m - 1) / (m + 1), q = s * s, l = (e + s * (2.88539081f + q * (.96178865f + q * (.57720332f + q * .4342559f)))) * b, n = (float)(int)(l + (l < 0 ? -.5f : .5f)), d = l - n;
    x.i = (u32)((int)n + 127) << 23; return x.f * (1 + d * (.69314718f + d * (.24022651f + d * (.05550411f + d * (.00961813f + d * .00133336f)))));
}
/** one row of a picture into t->row[c] */
static void get(struct tone *t, const pic *v, int y) { for (int c = 0; c < 3; c++) { const i16 *a = v->p + (long)y * v->sy + (long)c * v->sc; i16 *o = t->row[c]; int w = v->w, s = v->sx; if (s == 1) for (int x = 0; x < w; x++) o[x] = a[x]; else for (int x = 0; x < w; x++) o[x] = a[(long)x * s]; } }

/** the haze step as a table: t->u = the picture before it, v = after it. t->cut: how many values it cut; t->over: the first value that comes out over white */
static void curve(struct tone *t, const pic *v) {
    long n = (long)v->w * v->h; int cut = 0, last = 0; float *f = t->f; for (int i = 0; i < 8192; i++) f[i] = -1;
    for (int y = 0; y < v->h; y++) { get(t, v, y); for (int c = 0; c < 3; c++) { const i16 *a = t->u + c * n + (long)y * v->w, *b = t->row[c]; for (int x = 0; x < v->w; x++) { int p = a[x], q = b[x]; p = p < 0 ? 0 : p > 8191 ? 8191 : p; if (q >= WHITE) cut++; else { f[p] = q; if (p > last) last = p; } } } }
    t->cut = cut; if (last < 64) { for (int i = 0; i < 8192; i++) f[i] = i; t->over = WHITE; return; }
    float s = 0, sx = 0, sy = 0, xx = 0, xy = 0, m = last * .875f; for (int i = last * 3 / 4; i <= last; i++) if (f[i] >= 0) { float z = i - m; s++; sx += z; sy += f[i]; xx += z * z; xy += z * f[i]; }
    float d = s * xx - sx * sx, k = f[last] / last; if (s >= 8 && d > 0) { float q = (s * xy - sx * sy) / d; if (q > .2f && q < 4) k = q; }
    int p = 0; if (f[0] < 0) f[0] = 0; for (int i = 1; i <= last; i++) { if (f[i] < 0) continue; for (int j = p + 1; j < i; j++) f[j] = f[p] + (f[i] - f[p]) * (j - p) / (i - p); p = i; }
    for (int i = last + 1; i < 8192; i++) { float q = f[last] + k * (i - last); f[i] = cut && q < WHITE ? WHITE : q; }
    int o = 8192; for (int i = 8191; i >= 0 && f[i] >= WHITE; i--) o = i; t->over = o;
}
/** the finished colour of one place without the two cuts, white = 1; i: the place in the packed pictures; gain: what the shadow step gives to the brightest */
static inline void uncut(const struct tone *t, const i16 *const *v, long n, long i, int x, float gain, float *r) {
    float a[3], in[3], g; int c, best = -1, o[3];
    for (c = 0; c < 3; c++) { int q = t->u[c * n + i]; a[c] = t->f[q < 0 ? 0 : q > 8191 ? 8191 : q]; in[c] = a[c] < WHITE ? a[c] : WHITE; o[c] = v[c][x]; if (o[c] < WHITE && in[c] >= 16 && (best < 0 || in[c] > in[best])) best = c; }
    g = best < 0 ? (gain > 1 ? gain : 1) : o[best] / in[best];
    for (c = 0; c < 3; c++) { r[c] = in[c] >= WHITE || o[c] >= WHITE ? a[c] * g : o[c]; if (o[c] >= WHITE && r[c] < WHITE) r[c] = WHITE; r[c] *= 1.f / WHITE; }
}
static inline float between(const float *g, int gw, int gh, int b, int x, int y) {     /* a map between its cells */
    float fx = (x + .5f) / b - .5f, fy = (y + .5f) / b - .5f; if (fx < 0) fx = 0; if (fy < 0) fy = 0; int i = (int)fx, j = (int)fy; if (i > gw - 2) i = gw - 2; if (j > gh - 2) j = gh - 2; fx -= i; fy -= j; if (fx > 1) fx = 1; if (fy > 1) fy = 1;
    const float *a = g + (long)j * gw + i, *d = a + gw; return (a[0] * (1 - fx) + a[1] * fx) * (1 - fy) + (d[0] * (1 - fx) + d[1] * fx) * fy;
}
/** the light of one place in the RAW picture, linear, green (and red, blue) carried on where they are at their limit. -> 0: green is not .. 1 */
static inline float carry(const struct tone *t, long n, long i, int gw, int gh, int b, int x, int y, float *q) {
    for (int c = 0; c < 3; c++) q[c] = light(t->r[c * n + i]);
    float cg = step(.90f, .975f, q[1] / t->gain[1]); if (!(cg > 0)) return 0;
    float red = between(t->c[0], gw, gh, b, x, y), blue = between(t->c[2], gw, gh, b, x, y), lr = .97f * t->gain[0], lb = .97f * t->gain[2]; if (lb > 1.65f) lb = 1.65f; if (lr > 1.65f) lr = 1.65f; if (!(red > .05f) || !(blue > .02f)) return 0;
    int r1 = q[0] >= lr, b1 = q[2] >= lb; float er = (r1 ? lr : q[0]) / red, eb = (b1 ? lb : q[2]) / blue, e;
    if (!r1) e = !b1 && eb < er ? eb : er; else e = eb > er ? (eb < 2 * er ? eb : 2 * er) : er;      /* both tell: the smaller one; red at its limit too: at least that much, blue tells how much more, up to twice */
    if (e > 4 * q[1]) e = 4 * q[1]; if (e < q[1]) e = q[1]; e = q[1] + (e - q[1]) * cg;
    if (r1 && red * e > q[0]) q[0] += (red * e - q[0]) * cg; if (b1 && blue * e > q[2]) q[2] += (blue * e - q[2]) * cg; q[1] = e; return cg;
}
/** light of the RAW picture with lens shading and colour matrix -> linear light, white = 1 */
static inline void colour(const struct tone *t, int x, int y, const float *q, float *l) {
    float s[3] = {1, 1, 1}; int w = t->w, h = t->h; if (t->sw > 1 && t->sh > 1 && w > 1 && h > 1) { float fx = x * (t->sw - 1.f) / (w - 1), fy = y * (t->sh - 1.f) / (h - 1); int i = (int)fx, j = (int)fy; if (i > t->sw - 2) i = t->sw - 2; if (j > t->sh - 2) j = t->sh - 2; fx -= i; fy -= j;
        for (int c = 0; c < 3; c++) { const float *a = t->shade + (j * t->sw + i) * 3 + c, *d = a + 3 * t->sw; s[c] = (a[0] * (1 - fx) + a[3] * fx) * (1 - fy) + (d[0] * (1 - fx) + d[3] * fx) * fy; } }
    for (int c = 0; c < 3; c++) { l[c] = t->ccm[3 * c] * q[0] * s[0] + t->ccm[3 * c + 1] * q[1] * s[1] + t->ccm[3 * c + 2] * q[2] * s[2]; if (l[c] < 0) l[c] = 0; }
}
static void smooth(float *g, int w, int h, int r, int down) {                          /* mean of 2 r + 1 cells, one way; the rim goes on outside */
    float b[GW]; int n = down ? h : w, m = down ? w : h, s = down ? w : 1, next = down ? 1 : w; float k = 1.f / (2 * r + 1);
    for (int j = 0; j < m; j++) { float *l = g + (long)j * next; float q = 0; for (int i = -r; i <= r; i++) q += l[(long)(i < 0 ? 0 : i >= n ? n - 1 : i) * s];
        for (int i = 0; i < n; i++) { b[i] = q * k; if (i % 16 == 15) { q = 0; for (int e = i + 1 - r; e <= i + 1 + r; e++) q += l[(long)(e < 0 ? 0 : e >= n ? n - 1 : e) * s]; } else { int o = i - r, p = i + r + 1; q += l[(long)(p >= n ? n - 1 : p) * s] - l[(long)(o < 0 ? 0 : o) * s]; } } for (int i = 0; i < n; i++) l[(long)i * s] = b[i] > 0 ? b[i] : 0; }      /* added up anew every 16 cells: no error builds up */
}
/** the colour of the light around: red and blue against green, from bright places that are not at their limit; places without any get it from further away */
static void around(struct tone *t, int gw, int gh, int b) {
    int w = t->w, h = t->h; long n = (long)w * h, m = (long)gw * gh; float *c0 = t->c[0], *c1 = t->c[1], *c2 = t->c[2], g1 = 1 / t->gain[1]; for (long i = 0; i < m; i++) c0[i] = c1[i] = c2[i] = 0;
    for (int y = 0; y < h; y++) { const i16 *r = t->r + (long)y * w; float *a = c0 + (long)(y / b) * gw, *d = c1 + (long)(y / b) * gw, *e = c2 + (long)(y / b) * gw; int lo = (int)(.15f * 32766 * t->gain[1]);
        for (int x = 0; x < w; x++) { if (r[n + x] < lo) continue; float g = light(r[n + x]) * g1; if (g > .9f) continue; float p = light(r[x]), q = light(r[2 * n + x]); if (p > .95f * t->gain[0] || q > .95f * t->gain[2]) continue; float k = g * g * g; int j = x / b; a[j] += k * p; d[j] += k * g * t->gain[1]; e[j] += k * q; } }
    for (int c = 0; c < 3; c++) { float *a = t->c[c], *o = t->t; for (long i = 0; i < m; i++) o[i] = 0; int r = 2; float k = 1, all = 0; for (long i = 0; i < m; i++) all += a[i];
        for (int s = 0; s < 4; s++) { smooth(a, gw, gh, r, 0); smooth(a, gw, gh, r, 1); for (long i = 0; i < m; i++) o[i] += k * a[i]; k *= .02f; r *= 3; } for (long i = 0; i < m; i++) a[i] = o[i] + all / m * 1e-9f; }
    for (long i = 0; i < m; i++) { float g = c1[i]; if (g > 0) { c0[i] /= g; c2[i] /= g; } else c0[i] = c2[i] = 0; }
}
/** does our colour step give what GCam's gave, where nothing is near white? Else (a crop we don't know, say) the RAW picture is left out */
static int fits(struct tone *t, const pic *lin) {
    long n = (long)t->w * t->h; float s = 0, a = 0, b = 0; int dx = t->w / 64 + 1, dy = t->h / 48 + 1;
    for (int y = dy / 2; y < t->h; y += dy) for (int x = dx / 2; x < t->w; x += dx) { float q[3], o[3], l[3]; for (int c = 0; c < 3; c++) { q[c] = light(t->r[c * n + (long)y * t->w + x]); l[c] = (u16)lin->p[(long)x * lin->sx + (long)y * lin->sy + (long)c * lin->sc] * (1 / 16383.f); }
        colour(t, x, y, q, o); float m = max3(l), yo = luma(o), yl = luma(l); if (m > .35f || m < .004f || !(yo > .0005f)) continue; float k = yl / yo; if (k > 4) k = 4; s++; a += k; b += k * k; }
    if (s < 40) return 1; a /= s; b = b / s - a * a; return a > .94f && a < 1.06f && b < .01f;
}
static inline float bent(float m, float kn, float P) { if (m <= kn) return m; if (m >= P) return 1; float s = (P - kn) / (1 - kn), z = (m - kn) / (P - kn); return kn + (1 - kn) * s * z / (1 + (s - 1) * z); }      /* kn .. P -> kn .. 1, slope 1 at kn */

/** v: the finished small picture, changed in place; lin: GCam's small linear picture (16383 = white); gain: what the shadow step gives to the brightest. -> 1: something was changed */
static int soften(struct tone *t, const pic *v, const pic *lin, float gain) {
    int w = t->w, h = t->h, b = 4; long n = (long)w * h; while ((w + b - 1) / b > GW - 1 || (h + b - 1) / b > GH - 1) b++;
    int gw = (w + b - 1) / b, gh = (h + b - 1) / b, some = 0, burnt = 0, raw = t->raw && lin && lin->w == w && lin->h == h, near = 0, rim = 0x7fff, c; long m_ = (long)gw * gh; float *g = t->g, *room = t->t, top = 1, kn = t->knee, r[3], q[3], l[3], o[3]; t->cells = t->burnt = t->places = 0; t->peak = 1; t->fits = 1; if (gw < 2 || gh < 2) return 0;
    if (raw && !fits(t, lin)) { raw = 0; t->fits = 0; }
    if (raw) { rim = 1; while (rim < 0x7fff && light(rim) < .90f * t->gain[1]) rim++; const i16 *a = t->r + n; long k = 0; for (long i = 0; i < n; i++) k += a[i] >= rim; if (k) { near = 1; around(t, gw, gh, b); } }
    for (long i = 0; i < m_; i++) g[i] = room[i] = 0;
    for (int pass = 1; pass <= 2; pass++) {                                            /* 1: the peaks, 2: the shoulder */
        if (pass == 2) {                                                               /* g: how far over white, room: how much of the cell. Sparkles (under 2 % of the window of 1 / 12 of the picture around them) stay white and leave the places around them alone */
            for (long i = 0; i < m_; i++) if (room[i] > 0) { some++; room[i] /= b * b; } t->cells = some; t->burnt = burnt; t->peak = top; if (!some) return 0;
            int R = (gw > gh ? gw : gh) / 24, k; if (R < 4) R = 4; k = (R - 1) / 3; float *z = t->c[1]; smooth(room, gw, gh, R, 0); smooth(room, gw, gh, R, 1); for (long i = 0; i < m_; i++) z[i] = 0; int e[GW]; for (int d = 0; d <= R; d++) { e[d] = 0; while ((e[d] + 1) * (e[d] + 1) + d * d <= R * R) e[d]++; }
            for (int j = 0; j < gh; j++) for (int i = 0; i < gw; i++) { float p = g[(long)j * gw + i]; if (!(p > 0)) continue; p *= step(.0016f, .019f, room[(long)j * gw + i]); if (!(p > 0)) continue;
                for (int d = -R; d <= R; d++) { if (j + d < 0 || j + d >= gh) continue; int f = e[d < 0 ? -d : d], x1 = i + f < gw - 1 ? i + f : gw - 1; float *a = z + (long)(j + d) * gw; for (int x = i - f < 0 ? 0 : i - f; x <= x1; x++) a[x] = p > a[x] ? p : a[x]; } }
            for (int s = 0; s < 3; s++) { smooth(z, gw, gh, k, 0); smooth(z, gw, gh, k, 1); } for (long i = 0; i < m_; i++) g[i] = 1 + z[i];
        }
        for (int y = 0; y < h; y++) {
            const i16 *u = t->u + (long)y * w, *rg = near ? t->r + n + (long)y * w : 0; const i16 *row[3] = {t->row[0], t->row[1], t->row[2]}; unsigned char *mark = t->some; int any = 0, changed = 0, over = t->over < 0x7fff ? t->over : 0x7fff;
            if (pass == 2) { int j = (2 * y + 1 - b) / (2 * b); if (j < 0) j = 0; if (j > gh - 2) j = gh - 2; const float *a = g + (long)j * gw; float p = 0; for (int i = 0; i < 2 * gw; i++) p = a[i] > p ? a[i] : p; if (p <= 1.0005f) continue; }
            get(t, v, y); const i16 *v0 = row[0], *v1 = row[1], *v2 = row[2]; i16 lim = pass == 1 ? WHITE : (i16)(kn * WHITE + 1);
            for (int x = 0; x < w; x++) mark[x] = (v0[x] >= lim) | (v1[x] >= lim) | (v2[x] >= lim);
            if (pass == 1) for (int x = 0; x < w; x++) mark[x] |= (u[x] >= over) | (u[n + x] >= over) | (u[2 * n + x] >= over);
            if (near) for (int x = 0; x < w; x++) mark[x] |= rg[x] >= rim;
            for (int x = 0; x < w; x++) any |= mark[x]; if (!any) continue;
            for (int x = 0; x < w; x++) {
                if (!mark[x]) continue; float P = 1, m; long i = (long)y * w + x; if (pass == 2) { P = between(g, gw, gh, b, x, y); if (P <= 1.0005f) continue; }
                uncut(t, row, n, i, x, gain, r); m = max3(r);
                if (raw && m > kn) {                                                   /* the colour of the light itself, not GCam's, which goes grey towards the limit; its brightness over what GCam saw is bent about as the tone mapping does */
                    float k = 0, part = step(kn, kn + .25f, m) * (pass == 1 ? 1 : step(1, 1.15f, P)); if (near && rg[x] >= rim) k = carry(t, n, i, gw, gh, b, x, y, q); else for (c = 0; c < 3; c++) q[c] = light(t->r[c * n + i]);
                    colour(t, x, y, q, o); for (c = 0; c < 3; c++) l[c] = (u16)lin->p[(long)x * lin->sx + (long)y * lin->sy + (long)c * lin->sc] * (1 / 16383.f); float yl = luma(l), ys = luma(o);
                    if (yl > .02f && ys > .02f) { float z = ys / yl; z = luma(r) / ys * (z > 1 ? power(z, t->bend) : 1); for (c = 0; c < 3; c++) r[c] += (o[c] * z - r[c]) * part; m = max3(r); if (pass == 1 && k > 0) burnt++; }
                }
                if (m > 2.5f) { for (c = 0; c < 3; c++) r[c] *= 2.5f / m; m = 2.5f; }
                if (pass == 1) { if (m > 1) { long z = (long)(y / b) * gw + x / b; if (m - 1 > g[z]) g[z] = m - 1; room[z]++; t->places++; if (m > top) top = m; } continue; }
                if (m <= kn) continue; if (m > P) P = m;
                float hi = bent(m, kn, P), k = hi / m, z = m > .65f ? (m - .65f) * (m - .65f) : 0, fade = step(1, 1.15f, P), p = t->pale * z / (z + .81f) * fade, low = 1; for (c = 0; c < 3; c++) { o[c] = .5f * (r[c] * k + bent(r[c], kn, P)); o[c] += (hi - o[c]) * p; if (o[c] < low) low = o[c]; }
                k = (1 - .125f * fade * (1 - low / hi) * (hi - kn) / (1 - kn)) * WHITE;  /* GCam's last colour step has strong colours at the top earlier than grey ones */
                for (c = 0; c < 3; c++) { int j = (int)(o[c] * k + .5f); v->p[(long)x * v->sx + (long)y * v->sy + (long)c * v->sc] = (i16)(j < 0 ? 0 : j > WHITE ? WHITE : j); } changed = 1;
            }
            (void)changed;
        }
    }
    return 1;
}
