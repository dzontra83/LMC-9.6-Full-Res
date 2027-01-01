/* X96_529: light523.h with one thing more, 5.: where the light is only a little over white (bright hair, a nose under a lamp, a white card; the peak around it less than 1.3 times white, fading out up to 1.9), the top of the shoulder is less
 *  steep: from 0.8 of white on 0.6 as much (SOFT_..). The places at the limit of the RAW were lifted well over their surroundings there, and hair got flat patches with a hard edge. Only in the evening and indoors (t->soft, 8 in on());
 *  lamps (twice over white and more) and everything by day: bit for bit as in 523. */
/* X96_522 (after 521), the step itself: no place of a photo is lifted further than its brightest colour can hold.
 * Lamps, their light on a wall, the sun and bright windows came out as flat patches of a wrong colour with a hard edge, for two reasons:
 *  1. In the frame that a photo is laid on, green reaches its limit first; red and blue still go on (warm light 1.5 and 2.5 times as far, the sun 2.2 and 1.7 times). GCam takes such a place for white.
 *  2. GCam's local tone mapping gives red, green and blue up to 1.45 times white. Two steps later (the highlight scale, which wants 0.69 there but has a floor of 0.78, and the shadow levels, up to 1.7 times more)
 *     each colour is cut at white by itself: first red, then green, then blue. Orange light turns yellow, then white, at a sharp line, however little of it is burnt in the RAW.
 * Here, on GCam's small picture (a quarter wide, linear light, 12 bits), right after these steps: green is carried on from red and blue with the colour of the light around the place, the two steps are followed without
 * their cuts, and where the brightest colour goes over white the light is bent over a soft shoulder: half with one factor for all three colours (keeps the colour), half colour by colour (goes over yellow to white, as light
 * does on film), over a smooth map of the local peak. Where nothing goes over white nearby, nothing is touched, bit for bit. Portable C, no library functions.
 * New in 522:
 *  3. GR3 (Bento) lays the photo on a bright frame and takes the light over that frame's white from a dark one, 1.7 to 2.4 times as far. GCam's small picture has no room for that: all light over 0.9 of the bright frame's white
 *     is pressed together 8 times there. A lamp on the wall comes out as one flat patch, although nothing is burnt and nothing goes over white. Here it is spread again to what the RAW says. (521 did not know GR3's scale, 1 / bento.)
 *  4. A colour at its limit is carried on with the colour of the light itself, brought in from its own rim, no longer mixed with other lights nearby; red and blue at their limit go on with green just as green did with them. */
typedef signed short i16; typedef unsigned short u16; typedef unsigned u32;
typedef struct { int w, h, sx, sy, sc; i16 *p; } pic;                                  /* three planes; steps to the next pixel, row, colour */
enum { WHITE = 4095, GW = 320, GH = 320, SHADE = 64 * 64 * 3, WIDE = 8192, PRESSED = 29490 };      /* the maps are not larger than GW x GH cells; values of the small RAW picture over PRESSED (0.9) stand for 8 times as much */
struct tone {
    float soft;                                                                        /* 529: how much less steep the top is for things a little over white; 0: 523 */
    float knee, bend, pale, air;                                                       /* setting; air: room over light that is spread again (GR3) even if it stays under white, in the evening: a wall lit by a lamp is not white */
    int day, sunx, suny; float sun, calm;                                              /* 1: by day (the sun: see SUN_..); where the middle of the brightest light is; how much of a sun is in the photo, 0 .. 1; how far its surroundings were calmed */
    int w, h, sw, sh, raw, cut, over, cells, burnt, fits, places, spread; float peak;  /* size; lens shading map; 1: the RAW picture is there; what the photo was: values the haze step cut, its limit, cells over white, places at the RAW limit, 1: our colours fit GCam's, places over white, places spread again (GR3) */
    float grain;                                                                       /* read noise of the merged RAW as GCam's own noise model gives it, green, 32766 = white */
    float bento, end[3];                                                               /* how much further than the frame the photo is laid on the RAW goes (GR3; else 1); where each colour ends in the small RAW picture */
    float gain[3], ccm[9], shade[SHADE];                                               /* gains of the small RAW picture, colour matrix (row by row), lens shading */
    i16 *u, *r;                                                                        /* small pictures kept, closely packed: before the haze step; the RAW one before the colour step (value = 32766 x, over 0.9 an eighth as steep) */
    float f[8192];                                                                     /* what the haze step makes of a value, carried on over its cut */
    float g[GW * GH], c[3][GW * GH], t[GW * GH], dim[GW * GH];                         /* maps: peak, colour of the light around, room, by day: how much of the calming near the sun */
    u32 list[GW * GH]; i16 row[3][WIDE]; unsigned char some[WIDE], line[WIDE];
};

/* by day: a light that goes far over white (the sun, its mirror image) is drawn as in a photo without local tone mapping (measured in RawR's and Ray's photos of the same sun, 30 Dec 14:24 and 14:43, with nearly the same exposure
 * as ours): white only where it is brightest, around it a soft glow in the colour of the light that goes over into the sky without a border. GCam's local tone mapping lifts the sky beside the sun up to white instead.
 * The numbers are set on a desk picture that gives his GR1 photo of 14:17:15 back to 2 levels of 255, with his own tone curve and its new top (X96Top523). */
#define SOFT_FROM .8f
#define SOFT_FULL 1.3f
#define SOFT_NONE 1.9f
#define SUN_KNEE .6f                                                                   /* where the shoulder starts (.3 for lamps) */
#define SUN_BEND .9f                                                                   /* the light over what GCam saw, nearly as it is (its tone mapping leaves this part of the picture alone) */
#define SUN_MOST 4.f                                                                   /* light counts up to so many times white (2.5 for lamps): red and blue go on where green is at its limit, so the white core gets small */
#define SUN_FAR .35f                                                                   /* the peak reaches so far into the sky, x the larger side: / e */
#define SUN_MIX .25f                                                                   /* so much of the shoulder goes colour by colour, the rest keeps the colour (.5 for lamps) */
#define SUN_TOP .1f                                                                    /* strong colours a little darker at the top: GCam's last colour step would cut them (.125 for lamps) */
#define SUN_PALE .9f                                                                   /* from here on to white */
#define SUN_CALM .1f                                                                   /* the sky beside the sun so much calmer (not where a tenth to a third of the photo is over white: a white sky), */
#define SUN_NEAR .16f                                                                  /* / e at this x the larger side */

static inline float max3(const float *a) { float m = a[0] > a[1] ? a[0] : a[1]; return a[2] > m ? a[2] : m; }
static inline float luma(const float *a) { return .299f * a[0] + .587f * a[1] + .114f * a[2]; }
static inline float step(float a, float b, float x) { x = (x - a) / (b - a); x = x < 0 ? 0 : x > 1 ? 1 : x; return x * x * (3 - 2 * x); }
static inline float light(int v) { return v <= 0 ? 0 : v <= PRESSED ? v * (1 / 32766.f) : (PRESSED + 8.f * (v - PRESSED)) * (1 / 32766.f); }
static inline float root(float a) { return a > 0 ? __builtin_sqrtf(a) : 0; }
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
/** the light of one place in the RAW picture, linear, each colour that is at its limit carried on from the others. -> 0: none is .. 1 */
static inline float carry(const struct tone *t, long n, long i, int gw, int gh, int b, int x, int y, float *q) {
    float at[3], most = 0; for (int c = 0; c < 3; c++) { q[c] = light(t->r[c * n + i]); at[c] = step(.90f, .975f, q[c] / t->end[c]); if (at[c] > most) most = at[c]; } if (!(most > 0)) return 0;
    float red = between(t->c[0], gw, gh, b, x, y), blue = between(t->c[2], gw, gh, b, x, y), e = q[1]; if (!(red > .05f) || !(blue > .02f)) return 0;
    if (at[1] > 0) {
        float lr = .97f * t->end[0], lb = .97f * t->end[2]; int r1 = q[0] >= lr, b1 = q[2] >= lb; float er = (r1 ? lr : q[0]) / red, eb = (b1 ? lb : q[2]) / blue, z;
        if (!r1 && !b1) { float s = er < eb ? er : eb, m = root(er * eb); z = m < 1.25f * s ? m : 1.25f * s; }      /* both tell: the middle, near the smaller one */
        else if (!r1) z = er; else z = eb > er ? (eb < 2 * er ? eb : 2 * er) : er;                                 /* red at its limit too: at least that much, blue tells how much more, up to twice */
        if (z > 4 * e) z = 4 * e; if (z > e) e += (z - e) * at[1];
    }
    float wr = at[0] * (at[1] > 0 ? 1 : 1 - step(2.2f, 3.2f, red)), wb = at[2] * (at[1] > 0 ? 1 : 1 - step(2.2f, 3.2f, blue)), zr = red * e, zb = blue * e;                        /* strongly coloured light (a red lamp) stays as it is while green is fine */
    if (zr > 2.5f * q[0]) zr = 2.5f * q[0]; if (zb > 2.5f * q[2]) zb = 2.5f * q[2]; if (zr > q[0]) q[0] += (zr - q[0]) * wr; if (zb > q[2]) q[2] += (zb - q[2]) * wb; q[1] = e; return most;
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
/** the colour of the light: red and blue against green, from bright places that are not at their limit, those at the rim of a place that is at its limit above all; inside such a place it is carried in from its own rim */
static void around(struct tone *t, int gw, int gh, int b) {
    int w = t->w, h = t->h; long n = (long)w * h, m = (long)gw * gh; float *c0 = t->c[0], *c1 = t->c[1], *c2 = t->c[2], *own = t->g, *kind = t->t, g1 = 1 / t->end[1]; u32 *list = t->list; for (long i = 0; i < m; i++) { c0[i] = c1[i] = c2[i] = 0; list[i] = 0; }
    int top[3], lo = (int)(.15f * 32766 * t->end[1]); for (int c = 0; c < 3; c++) { int v = 1; while (v < 0x7fff && light(v) < .90f * t->end[c]) v++; top[c] = v; }
    for (int y = 0; y < h; y++) { const i16 *r = t->r + (long)y * w; long z = (long)(y / b) * gw; float *a = c0 + z, *d = c1 + z, *e = c2 + z; u32 *l = list + z; long up = y >= 2 ? -2L * w : 0, down = y < h - 2 ? 2L * w : 0;
        for (int x = 0; x < w; x++) { int j = x / b, v = r[n + x]; if (v < lo) continue; if (v >= top[1] || r[x] >= top[0] || r[2 * n + x] >= top[2]) { l[j] = 1; continue; }
            float g = light(v) * g1, k = g * g * g; const i16 *q = r + n + x; if (q[x >= 2 ? -2 : 0] >= top[1] || q[x < w - 2 ? 2 : 0] >= top[1] || q[up] >= top[1] || q[down] >= top[1]) k *= 12; a[j] += k * light(r[x]); d[j] += k * light(v); e[j] += k * light(r[2 * n + x]); } }
    for (long i = 0; i < m; i++) own[i] = c1[i];
    for (int c = 0; c < 3; c++) { float *a = t->c[c], *o = t->t; for (long i = 0; i < m; i++) o[i] = 0; int r = 2; float k = 1, all = 0; for (long i = 0; i < m; i++) all += a[i];
        for (int s = 0; s < 4; s++) { smooth(a, gw, gh, r, 0); smooth(a, gw, gh, r, 1); for (long i = 0; i < m; i++) o[i] += k * a[i]; k *= .02f; r *= 3; } for (long i = 0; i < m; i++) a[i] = o[i] + all / m * 1e-9f; }
    for (long i = 0; i < m; i++) { float g = c1[i]; if (g > 0) { c0[i] /= g; c2[i] /= g; } else c0[i] = c2[i] = 0; }
    int k = 0; for (long i = 0; i < m; i++) { int cut = list[i]; kind[i] = own[i] > .1f; if (cut && !(own[i] > .1f)) { kind[i] = 1; list[k++] = (u32)i; } }      /* list: cells inside, without any place that tells */
    for (int s = 0; s < 60 && k; s++) for (int q = 0; q < k; q++) {
        long i = list[s & 1 ? k - 1 - q : q]; int x = (int)(i % gw), y = (int)(i / gw); float a = 0, e = 0; int z = 0;
        if (x > 0 && kind[i - 1] > 0) { a += c0[i - 1]; e += c2[i - 1]; z++; } if (x < gw - 1 && kind[i + 1] > 0) { a += c0[i + 1]; e += c2[i + 1]; z++; } if (y > 0 && kind[i - gw] > 0) { a += c0[i - gw]; e += c2[i - gw]; z++; } if (y < gh - 1 && kind[i + gw] > 0) { a += c0[i + gw]; e += c2[i + gw]; z++; }
        if (z) { a = c0[i] + 1.6f * (a / z - c0[i]); e = c2[i] + 1.6f * (e / z - c2[i]); if (a > 0) c0[i] = a; if (e > 0) c2[i] = e; }
    }
}
/** does our colour step give what GCam's gave, where nothing is near white? Else (a crop we don't know, say) the RAW picture is left out */
static int fits(struct tone *t, const pic *lin) {
    long n = (long)t->w * t->h; float s = 0, a = 0, b = 0; int dx = t->w / 64 + 1, dy = t->h / 48 + 1;
    for (int y = dy / 2; y < t->h; y += dy) for (int x = dx / 2; x < t->w; x += dx) { float q[3], o[3], l[3]; for (int c = 0; c < 3; c++) { q[c] = light(t->r[c * n + (long)y * t->w + x]); l[c] = (u16)lin->p[(long)x * lin->sx + (long)y * lin->sy + (long)c * lin->sc] * (t->bento / 16383.f); }
        colour(t, x, y, q, o); float m = max3(l), yo = luma(o), yl = luma(l); if (m > .35f || m < .004f || !(yo > .0005f)) continue; float k = yl / yo; if (k > 4) k = 4; s++; a += k; b += k * k; }
    if (s < 40) return 1; a /= s; b = b / s - a * a; return a > .94f && a < 1.06f && b < .01f;
}
static inline float bent(float m, float kn, float P) { if (m <= kn) return m; if (m >= P) return 1; float s = (P - kn) / (1 - kn), z = (m - kn) / (P - kn); return kn + (1 - kn) * s * z / (1 + (s - 1) * z); }      /* kn .. P -> kn .. 1, slope 1 at kn */

static float decay(float x) { union { float f; u32 i; } e; float y = x * 1.44269504f, n = (float)(int)(y - .5f), d = (y - n) * .69314718f; if (n < -100) return 0; e.i = (u32)((int)n + 127) << 23; return e.f * (1 + d * (1 + d * (.5f + d * (.16666667f + d * (.04166667f + d * .00833333f))))); }      /* e ^ x, x <= 0 */
/** every cell gets at least what a brighter one has, less with the distance: x e ^ (-distance / (far x the larger side)) */
static void reach(float *F, int gw, int gh, float far) {
    float l = far * (gw > gh ? gw : gh), q = decay(-1 / l), p = decay(-1.41421356f / l);
    for (int j = 0; j < gh; j++) for (int i = 0; i < gw; i++) { float *a = F + (long)j * gw + i, v = *a; if (i && a[-1] * q > v) v = a[-1] * q; if (j) { if (a[-gw] * q > v) v = a[-gw] * q; if (i && a[-gw - 1] * p > v) v = a[-gw - 1] * p; if (i < gw - 1 && a[-gw + 1] * p > v) v = a[-gw + 1] * p; } *a = v; }
    for (int j = gh - 1; j >= 0; j--) for (int i = gw - 1; i >= 0; i--) { float *a = F + (long)j * gw + i, v = *a; if (i < gw - 1 && a[1] * q > v) v = a[1] * q; if (j < gh - 1) { if (a[gw] * q > v) v = a[gw] * q; if (i < gw - 1 && a[gw + 1] * p > v) v = a[gw + 1] * p; if (i && a[gw - 1] * p > v) v = a[gw - 1] * p; } *a = v; }
}
static inline void calm(const pic *v, const i16 *const *row, int x, int y, float E) { if (E < .9995f) for (int c = 0; c < 3; c++) v->p[(long)x * v->sx + (long)y * v->sy + (long)c * v->sc] = (i16)(row[c][x] * E + .5f); }
/** v: the finished small picture, changed in place; lin: GCam's small linear picture (16383 = white); gain: what the shadow step gives to the brightest. -> 1: something was changed */
/** the brightest place of a map and its middle: that of all places around (an eighth of the picture) that are at least `much` of it -> how bright it is */
static float middle(const float *g, int w, int h, float much, float *X, float *Y) {
    float q = 0, x = 0, y = 0, far = (float)((w > h ? w : h) / 8); for (long i = 0; i < (long)w * h; i++) if (g[i] > q) { q = g[i]; x = (float)(i % w); y = (float)(i / w); }
    for (int s = 0; q > 0 && s < 4; s++) {
        double sx = 0, sy = 0, n = 0; for (int j = 0; j < h; j++) for (int i = 0; i < w; i++) { float dx = i - x, dy = j - y; if (g[(long)j * w + i] >= much * q && dx * dx + dy * dy <= far * far) { sx += i; sy += j; n++; } }
        if (n > 0) { x = (float)(sx / n); y = (float)(sy / n); }
    }
    *X = x; *Y = y; return q;
}
static int soften(struct tone *t, const pic *v, const pic *lin, float gain) {
    int w = t->w, h = t->h, b = 4; long n = (long)w * h; while ((w + b - 1) / b > GW - 1 || (h + b - 1) / b > GH - 1) b++;
    int gw = (w + b - 1) / b, gh = (h + b - 1) / b, some = 0, burnt = 0, raw = t->raw && lin && lin->w == w && lin->h == h, near = 0, all = 0, rim = 0x7fff, press = 0, c; long m_ = (long)gw * gh; float *g = t->g, *room = t->t, top = 1, kn = t->knee, r[3], q[3], l[3], o[3]; t->cells = t->burnt = t->places = t->spread = 0; t->calm = 1; t->sun = 0; float bend = t->bend, most = 2.5f, S = t->day ? -1 : 0;      /* S: how much of a sun is in the photo (by day), 0 .. 1; -1: not known yet */ t->peak = 1; t->fits = 1; if (gw < 2 || gh < 2) return 0;
    if (!(t->bento >= 1)) t->bento = 1; for (c = 0; c < 3; c++) { t->end[c] = t->bento * t->gain[c]; if (t->end[c] > 1.7f) t->end[c] = 1.7f; }
    if (raw && !fits(t, lin)) { raw = 0; t->fits = 0; }
    if (raw) {
        press = t->bento > 1.0005f; long k = 0; for (c = 0; c < 3; c++) { int e = 1; while (e < 0x7fff && light(e) < .90f * t->end[c]) e++; if (c == 1) rim = e; const i16 *a = t->r + c * n; for (long i = 0; i < n; i++) k += a[i] >= e; }
        if (k) { near = 1; around(t, gw, gh, b); }
    }
    for (long i = 0; i < m_; i++) g[i] = room[i] = 0;
    for (int pass = 1; pass <= 2; pass++) {                                            /* 1: the peaks, 2: the shoulder */
        if (pass == 2) {                                                               /* g: how far over white, room: how much of the cell. Sparkles (under 2 % of the window of 1 / 12 of the picture around them) stay white and leave the places around them alone */
            for (long i = 0; i < m_; i++) if (room[i] > 0) { some++; room[i] /= b * b; g[i] /= b * b; } t->cells = some; t->burnt = burnt; t->peak = top; if (!some && !t->spread) return 0;
            int R = (gw > gh ? gw : gh) / 24, k; if (R < 4) R = 4; k = (R - 1) / 3; float *z = t->c[1]; if (gw + gh > 320) { smooth(g, gw, gh, 1, 0); smooth(g, gw, gh, 1, 1); } smooth(room, gw, gh, R, 0); smooth(room, gw, gh, R, 1); for (long i = 0; i < m_; i++) z[i] = 0; int e[GW]; for (int d = 0; d <= R; d++) { e[d] = 0; while ((e[d] + 1) * (e[d] + 1) + d * d <= R * R) e[d]++; }
            for (int j = 0; j < gh; j++) for (int i = 0; i < gw; i++) { float p = g[(long)j * gw + i]; if (!(p > 0)) continue; p *= step(.0016f, .019f, room[(long)j * gw + i]); if (!(p > 0)) continue;
                for (int d = -R; d <= R; d++) { if (j + d < 0 || j + d >= gh) continue; int f = e[d < 0 ? -d : d], x1 = i + f < gw - 1 ? i + f : gw - 1; float *a = z + (long)(j + d) * gw; for (int x = i - f < 0 ? 0 : i - f; x <= x1; x++) a[x] = p > a[x] ? p : a[x]; } }
            for (int s = 0; s < 3; s++) { smooth(z, gw, gh, k, 0); smooth(z, gw, gh, k, 1); } 
            if (S < 0) {                                                               /* by day: is there a sun? Then the peaks once more with its settings */
                float x_, y_, q = middle(z, gw, gh, .9f, &x_, &y_); S = t->sun = step(.3f, 1, q);
                t->sunx = (int)((x_ + .5f) * b); t->suny = (int)((y_ + .5f) * b); if (t->sunx > w - 1) t->sunx = w - 1; if (t->suny > h - 1) t->suny = h - 1;
                if (S > 0) { kn += (SUN_KNEE - kn) * S; bend += (SUN_BEND - bend) * S; most += (SUN_MOST - most) * S; for (long i = 0; i < m_; i++) g[i] = room[i] = 0; t->places = t->spread = some = burnt = 0; top = 1; pass = 0; continue; }
            }
            for (long i = 0; i < m_; i++) g[i] = 1 + z[i];
            if (S > 0) {
                float *f = t->dim, *a = room, much = SUN_CALM * (1 - step(.1f, .3f, (float)t->places / n)); for (long i = 0; i < m_; i++) { f[i] = step(.3f, 1, z[i]); a[i] = z[i] * f[i]; } reach(f, gw, gh, SUN_NEAR); reach(a, gw, gh, SUN_FAR); for (int s = 0; s < 3; s++) for (c = 0; c < 2; c++) { smooth(f, gw, gh, k, c); smooth(a, gw, gh, k, c); }
                for (long i = 0; i < m_; i++) { f[i] = 1 - much * f[i]; if (f[i] < t->calm) t->calm = f[i]; if (1 + a[i] > g[i]) g[i] = 1 + a[i]; }
            }
        }
        for (int y = 0; y < h; y++) {
            const i16 *u = t->u + (long)y * w, *rr = t->r + (long)y * w, *rg = rr + n, *rb = rg + n; const i16 *row[3] = {t->row[0], t->row[1], t->row[2]}; unsigned char *mark = t->some; int any = 0, changed = 0, over = t->over < 0x7fff ? t->over : 0x7fff;
            if (pass == 2) { int j = (2 * y + 1 - b) / (2 * b); if (j < 0) j = 0; if (j > gh - 2) j = gh - 2; const float *a = g + (long)j * gw; float p = 0; for (int i = 0; i < 2 * gw; i++) p = a[i] > p ? a[i] : p; if (p <= 1.0005f && !(press && t->line[y]) && !(S > 0)) continue; }
            get(t, v, y); const i16 *v0 = row[0], *v1 = row[1], *v2 = row[2]; i16 lim = pass == 1 ? WHITE : (i16)(kn * WHITE + 1);
            for (int x = 0; x < w; x++) mark[x] = (v0[x] >= lim) | (v1[x] >= lim) | (v2[x] >= lim);
            if (pass == 1) for (int x = 0; x < w; x++) mark[x] |= (u[x] >= over) | (u[n + x] >= over) | (u[2 * n + x] >= over);
            if (near) for (int x = 0; x < w; x++) mark[x] |= rg[x] >= rim;
            if (press) { int k = 0; for (int x = 0; x < w; x++) { unsigned char a = (rr[x] > PRESSED) | (rg[x] > PRESSED) | (rb[x] > PRESSED); mark[x] |= a; k |= a; } if (pass == 1) t->line[y] = (unsigned char)k; }
            for (int x = 0; x < w; x++) any |= mark[x]; if (!any && !(S > 0 && pass == 2)) continue;
            for (int x = 0; x < w; x++) {
                float E = 1; if (S > 0 && pass == 2) { E = between(t->dim, gw, gh, b, x, y); if (!mark[x]) { calm(v, row, x, y, E); changed |= E < .9995f; continue; } }
                if (!mark[x]) continue; float P = 1, m, wide = 0; long i = (long)y * w + x; if (press) { int z = rr[x] > rg[x] ? rr[x] : rg[x]; if (rb[x] > z) z = rb[x]; if (z > PRESSED) wide = step(.90f, 1.05f, light(z)); }      /* wide: light that GCam pressed together */
                if (pass == 2) { P = between(g, gw, gh, b, x, y); if (P <= 1.0005f) { if (!(wide > 0)) { if (E < 1) { calm(v, row, x, y, E); changed |= E < .9995f; } continue; } P = 1; } }
                uncut(t, row, n, i, x, gain, r); m = max3(r);
                if (raw && m > kn) {                                                   /* the colour of the light itself, not GCam's, which goes grey towards the limit; its brightness over what GCam saw is bent about as the tone mapping does */
                    float k = 0, near_m = step(kn, kn + .25f, m), part = step(1, 1.15f, P), yl; if (wide > part) part = wide; part = near_m * (pass == 1 ? 1 : part); if (near) k = carry(t, n, i, gw, gh, b, x, y, q); else for (c = 0; c < 3; c++) q[c] = light(t->r[c * n + i]);
                    colour(t, x, y, q, o); float ys = luma(o);
                    if (press) { for (c = 0; c < 3; c++) { int z = t->r[c * n + i]; q[c] = z > 0 ? z * (1 / 32766.f) : 0; } colour(t, x, y, q, l); yl = luma(l); }                    /* GR3: what GCam's small picture had of it */
                    else { for (c = 0; c < 3; c++) l[c] = (u16)lin->p[(long)x * lin->sx + (long)y * lin->sy + (long)c * lin->sc] * (1 / 16383.f); yl = luma(l); }
                    if (yl > .02f && ys > .02f) {
                        float z = ys / yl; z = z > 1 ? power(z, bend) : 1; if (press) { z = 1 + (z - 1) * near_m; for (c = 0; c < 3; c++) r[c] *= z; z = 1; }
                        z *= luma(r) / ys; for (c = 0; c < 3; c++) r[c] += (o[c] * z - r[c]) * part; m = max3(r); if (pass == 1 && k > 0) burnt++; if (pass == 1 && wide > 0) t->spread++;
                    }
                }
                if (m > most) { for (c = 0; c < 3; c++) r[c] *= most / m; m = most; }
                if (pass == 1) { float e = m > 1 ? m - 1 : 0, f = t->air * wide; if (e > 0) { t->places++; if (m > top) top = m; } if (f > e && m > kn) e = f; if (e > 0) { long z = (long)(y / b) * gw + x / b; g[z] += e; room[z]++; } continue; }
                if (m <= kn) { if (E < 1) { calm(v, row, x, y, E); changed |= E < .9995f; } continue; } for (c = 0; c < 3; c++) r[c] *= E; m *= E; P *= E; if (P < 1) P = 1; if (m > P) P = m; if (E < 1 && m <= kn) { for (c = 0; c < 3; c++) v->p[(long)x * v->sx + (long)y * v->sy + (long)c * v->sc] = (i16)(r[c] * WHITE + .5f); changed = 1; continue; }
                float hi = bent(m, kn, P); if (t->soft > 0 && hi > SOFT_FROM) hi = SOFT_FROM + (hi - SOFT_FROM) * (1 - t->soft * step(1, 1.05f, P) * (1 - step(SOFT_FULL, SOFT_NONE, P))); float k = hi / m, z = m > .65f ? (m - .65f) * (m - .65f) : 0, fade = step(1, 1.15f, P), p = t->pale * z / (z + .81f) * fade, low = 1, mix = .5f + (SUN_MIX - .5f) * S, tip = .125f + (SUN_TOP - .125f) * S; if (S > 0) p += (step(SUN_PALE, 1, hi) * fade - p) * S; for (c = 0; c < 3; c++) { o[c] = r[c] * k; o[c] += mix * (bent(r[c], kn, P) - o[c]); o[c] += (hi - o[c]) * p; if (o[c] < low) low = o[c]; }
                k = (1 - tip * fade * (1 - low / hi) * (hi - kn) / (1 - kn)) * WHITE;  /* GCam's last colour step has strong colours at the top earlier than grey ones */
                for (c = 0; c < 3; c++) { int j = (int)(o[c] * k + .5f); v->p[(long)x * v->sx + (long)y * v->sy + (long)c * v->sc] = (i16)(j < 0 ? 0 : j > WHITE ? WHITE : j); } changed = 1;
            }
            all |= changed;
        }
    }
    return all;
}
/** 522, evening and indoors: where the light in the RAW is no more than the noise, the sensor can't tell colours. What it says there is noise and the error of the black level, and the tone mapping lifts it 5 to 15 times: red, green
 *  or brown stains on a black screen. 1. The colour of such places is taken from all the dark places around, as far as these have any to give, so the stains are gone. 2. What is nearly black in the finished photo too fades to grey. The brightness stays.
 *  Really coloured dark places (a brown cupboard, the wall beside the lamp, a tree at night) have more light in the RAW or in the photo and keep their colour.
 *  v: the finished small picture. -> how many places are changed */
static int quiet(struct tone *t, const pic *v) {
    enum { V0 = 24, V1 = 40, MOST = 200 };                                             /* strongest colour in the finished picture (4095 = white): grey up to V0, all of its colour from V1 on */
    float s = t->grain; if (!(s >= 3)) s = 3; if (s > 60) s = 60; int w = t->w, h = t->h, b = 4, all = 0, c, some = 0, E1 = (int)(2.1f * s) + 1, R1 = (int)(2.7f * s) + 1; long n = (long)w * h; while ((w + b - 1) / b > GW - 1 || (h + b - 1) / b > GH - 1) b++;
    int gw = (w + b - 1) / b, gh = (h + b - 1) / b; long m_ = (long)gw * gh; float *g = t->g, *dim = t->t, own[MOST], real[MOST], col[V1 + 1]; unsigned char *mark = t->some; if (gw < 2 || gh < 2) return 0;
    for (int i = 0; i < MOST; i++) { own[i] = step(1.2f * s, 2.1f * s, (float)i); real[i] = step(1.6f * s, 2.7f * s, (float)i); } for (int i = 0; i <= V1; i++) col[i] = step(V0, V1, (float)i); for (long i = 0; i < m_; i++) g[i] = dim[i] = t->c[0][i] = t->c[1][i] = t->c[2][i] = 0;
    for (int y = 0; y < h; y++) {                                                      /* the dark places of each cell: how many, their light in the RAW, their colour */
        const i16 *r0 = t->r + (long)y * w, *r1 = r0 + n, *r2 = r1 + n; int any = 0; for (int x = 0; x < w; x++) mark[x] = 77 * r0[x] + 150 * r1[x] + 29 * r2[x] < E1 * 256; for (int x = 0; x < w; x++) any |= mark[x]; if (!any) continue; some = 1; get(t, v, y);
        for (int x = 0; x < w; x++) if (mark[x]) { int l = (77 * r0[x] + 150 * r1[x] + 29 * r2[x]) >> 8; float k = 1 - own[l < 0 ? 0 : l]; long z = (long)(y / b) * gw + x / b; g[z] += k; dim[z] += k * l; for (c = 0; c < 3; c++) t->c[c][z] += k * t->row[c][x]; }
    }
    if (some) { int R = (gw > gh ? gw : gh) / 20; if (R < 2) R = 2; for (int i = 0; i < 2; i++) for (c = 0; c < 5; c++) { float *a = c < 3 ? t->c[c] : c < 4 ? g : dim; smooth(a, gw, gh, R, 0); smooth(a, gw, gh, R, 1); } }
    for (int y = 0; some && y < h; y++) {
        const i16 *r0 = t->r + (long)y * w, *r1 = r0 + n, *r2 = r1 + n, *d = t->row[0], *e = t->row[1], *f = t->row[2]; int any = 0; for (int x = 0; x < w; x++) mark[x] = 77 * r0[x] + 150 * r1[x] + 29 * r2[x] < R1 * 256; for (int x = 0; x < w; x++) any |= mark[x]; if (!any) continue; get(t, v, y);
        for (int x = 0; x < w; x++) {
            if (!mark[x] || (d[x] == e[x] && e[x] == f[x])) continue; int l = (77 * r0[x] + 150 * r1[x] + 29 * r2[x]) >> 8, ch = 0; if (l < 0) l = 0; float q[3] = {d[x], e[x], f[x]}, o = luma(q), k = own[l], top;
            if (k < 1) { float u[3], z = between(g, gw, gh, b, x, y), a; if (z > .01f) { for (c = 0; c < 3; c++) u[c] = between(t->c[c], gw, gh, b, x, y); a = luma(u); if (a > .2f * z) { float sure = step(.9f * s, 1.7f * s, between(dim, gw, gh, b, x, y) / z); a = o / a; for (c = 0; c < 3; c++) { u[c] = o + (u[c] * a - o) * sure; q[c] = u[c] + (q[c] - u[c]) * k; } } } }
            top = max3(q); if (top < V1) { int i = (int)(top > 0 ? top : 0); k = col[i] + (col[i + 1] - col[i]) * (top - i); if (real[l] > k) k = real[l]; for (c = 0; c < 3; c++) q[c] = o + (q[c] - o) * k; }
            for (c = 0; c < 3; c++) { i16 z = (i16)(q[c] + .5f); if (z != t->row[c][x]) { ch = 1; v->p[(long)x * v->sx + (long)y * v->sy + (long)c * v->sc] = z; } } all += ch;
        }
    }
    return all;
}
