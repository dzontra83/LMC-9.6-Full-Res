/* X96_526 (from 524): GCam's list of example scenes, taught what the owner likes. The part that is plain arithmetic, the same on a phone and in the test (test/list526.c, run by test/check526.py). Own code, written from what GCam's library does.
 *
 * GCam finds the exposure of a photo by example: its library holds scenes with the brightness that people chose for them, 5008 for the highlights and 23839 for the room ("start_release.dat", 2024/08/27). A scene is 28 numbers:
 * the logarithm of the light in slices from the darkest to the brightest, relative to the mean, times 1024: 12 of the brightest colour, 8 of the luminance, 8 of the brightest colour in a coarser picture. The scenes that are
 * most alike count, by how alike they are; the mean of their brightness (T, 0..255) is what the photo gets. Every photo's report says it: "long AE: conf 7.4/40 .. T-value: 118.9".
 *
 * Taught, in memory only:
 *  1. The owner's good photos with lights in little light got 95 on GCam's scale, GCam wanted 112 for them; his "not so good" ones of the same places were brighter. So in scenes with lights in the picture and little light the
 *     brightness of GCam's examples is drawn towards what the good photos got: ASK of GCam becomes GET, BEND of every difference stays, never brighter than it was. Lights: the brightest 2 % (12th number) stand 1.9 (not at all)
 *     to 2.4 (fully) over the mean, in the logarithm to base e. Little light: log_scene_brightness under 1.8 (fully) to 3 (not at all). Scenes with faces: two thirds of it. A white wall, a cat, daylight: as they were.
 *  2. His own photos as examples beside GCam's (own526.inc), each with a dozen cut-outs, so that they are found again from another place (X96_524/test/scene524.py makes them). For scenes with faces only those that had people in them.
 *
 * New in 526: how much of it (0 to 1). His good photos were taken under lamps. A room by day with a window in it looks the same to GCam, which does not know the colour of the light, and came out darker too (31 Dec). Now the share goes by the
 * colour of the light: all of it under lamps, none in daylight, in between in proportion; X96Learn524.much says how much. An example of ours then has a brightness between what he likes and what GCam's own list says to it. */
#pragma once
typedef unsigned int u32; typedef unsigned char u8; typedef short i16;
typedef struct { float t, light, mean, clip; int face; float portrait, more[2]; i16 h[28]; } scene;      /* as in GCam's list */
_Static_assert(sizeof(scene) == 88 && __builtin_offsetof(scene, h) == 32, "scene");
#define ASK 115.f
#define GET 106.f
#define BEND .35f
#define FACE (2 / 3.f)
#define MINE -524.f                                                                                      /* portrait gain of our examples: GCam leaves out what is not over 0 */
static const struct { int from, n; } PART[3] = {{0, 12}, {12, 8}, {20, 8}};
/* how much each number counts, highlights and room; GCam works them out at its start (0x5afce30) */
static const unsigned short COUNT[2][28] = {
    {21, 127, 386, 868, 1643, 2779, 4346, 6413, 9049, 12324, 16306, 21065, 20, 238, 906, 2280, 4612, 8155, 13165, 19895, 25, 293, 1120, 2816, 5697, 10074, 16263, 24576},
    {21065, 20586, 20107, 19629, 19150, 18671, 18192, 17714, 17235, 16756, 16277, 15799, 19895, 19184, 18474, 17763, 17052, 16342, 15631, 14921, 24576, 23698, 22820, 21943, 21065, 20187, 19309, 18432}};

static float ramp524(float v, float a, float b) { v = (v - a) / (b - a); return v < 0 ? 0 : v > 1 ? 1 : v; }
/** the brightness of one of GCam's examples for the room, taught; much: 0 as it was, 1 fully */
static float taught526(const scene *s, float much) {
    if (!(s->t > 0)) return s->t;
    float w = much * ramp524(s->h[11] / 1024.f, 1.9f, 2.4f) * (1 - ramp524(s->light, 1.8f, 3.f)) * (s->face == 1 ? FACE : 1), d = GET + BEND * (s->t - ASK) - s->t; return d < 0 ? s->t + w * d : s->t;
}
/** how alike two scenes are, 0 to 40, as GCam does it (0x5afc530); room 0: for the highlights, 1: for the room */
static float like524(const scene *a, const scene *b, int room) {
    float d = a->light - b->light, c = a->clip < b->clip ? b->clip : a->clip, near = room ? 2.f : 2.5f; if (d < 0) d = -d;
    if (!(d <= near) || (room && a->face != b->face)) return 0;
    c = c < 0 ? 11 : (1 - (c > 1 ? 1 : c)) * 11; int q = (int)(c + .5f), by = 0; if (q < 1) q = 1;         /* burnt places: so many of the brightest numbers say nothing */
    if (!room) { int k = (int)((q + 1) * .95f + .5f); if (k > 11) k = 11; by = a->h[k] - b->h[k]; }        /* highlights are compared from the bright end */
    u32 sum = 0, all = 0; const unsigned short *w = COUNT[room];
    for (int p = 0; p < 3; p++) { int n = q >= 11 ? PART[p].n - 1 : PART[p].n * q / 12; for (int i = PART[p].from; i <= PART[p].from + n; i++) { int e = a->h[i] - b->h[i] - by; sum += w[i] * (u32)(e < 0 ? -e : e); all += w[i]; } }
    float s = 1 / ((float)sum / (float)all / 1024 + .025f); if (!room && a->face != b->face) s *= .7f;
    d = (near - d) * (room ? 2.5f : 2.f); return s * (d > 1 ? 1 : d);
}
struct found { float t, best, own, share; };                                                             /* brightness; best likeness of GCam's examples and of ours; how much ours count */
/** GCam's search (0x5a842f8 ..): the list lies in the order of its light */
static struct found find524(const scene *l, int n, const scene *a, int room) {
    struct found r = {128, 0, 0, 0}; float near = room ? 2.f : 2.5f, best = 0, part = room ? .56f : .38f, sum = 0, own = 0, t = 0; int i = 0, k = n;
    while (k > 0) { int m = k >> 1; if (l[i + m].light < a->light - near) { i += m + 1; k -= m + 1; } else k = m; }
    for (k = i; k < n && l[k].light <= a->light + near; k++) if (l[k].t > 0) { float s = like524(a, l + k, room); if (l[k].portrait == MINE) { if (s > r.own) r.own = s; } else if (s > r.best) r.best = s; }
    best = r.best > r.own ? r.best : r.own; if (!(best > 0)) return r;
    float x = 1 / (1 - part), z = x / (best + .001f);
    for (k = i; k < n && l[k].light <= a->light + near; k++) if (l[k].t > 0) {
        float s = like524(a, l + k, room); if (s < part * best) continue; s = 1 - x + z * s; if (s < 0) s = 0; s *= s; sum += s; t += s * l[k].t; if (l[k].portrait == MINE) own += s;
    }
    if (sum < .001f) sum = .001f; r.t = t / sum; r.share = own / sum; return r;
}
/** GCam's list for the room, taught, and ours in it, in the order of their light. to: room for n + m; asked: what GCam's own list says to ours. With another share only brightnesses change, so GCam may be reading */
static void mix526(scene *to, const scene *l, int n, const scene *own, const float *asked, int m, float much) {
    int i = 0, k = 0; while (i < n || k < m) { scene s; if (k >= m || (i < n && l[i].light <= own[k].light)) { s = l[i++]; s.t = taught526(&s, much); } else { s = own[k]; s.t = asked[k] + much * (s.t - asked[k]); k++; } *to++ = s; }
}
