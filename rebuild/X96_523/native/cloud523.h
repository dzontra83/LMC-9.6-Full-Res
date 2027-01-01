/* X96_507 (own code), 2: bright clouds keep the colour of the light and fade to white (class X96Fine507, outdoors by day only). X96_523: half as much beside the sun, its glow stays warm (F.sun).
 * Measured on his and Martin's photos: between warm white and the blue of the sky lies a straight line, green = 0.52 red + 0.48 blue; that is the colour of daylight. Up to half brightness clouds and sky lie on it. The brighter
 * they are, the more green they have on top of it, 4 to 8 levels at 175, 8 to 10 at 204, 13 at 224, 21 near white: clouds turn yellow, their edges towards the blue greenish. In other apps the colour stays and gets weaker
 * towards white, as in a slide. Here 90 % of the green on top goes, from 150 of 255 on, all of it from 215, and 45 % of the warm colour, from 165 on, all of it from 235, more where red would have to go over 255. Brightness
 * stays. No borders: it works by how much green there is too much, not by hue, so yellow, grey and blue go into one another as smoothly as before.
 * How much of it: by the colour of the light (F.sky), all of it in daylight, nothing of it when the light itself is golden, at sunset.
 * Left alone: skin (hue under 27 degrees), the blue of the sky, strong colours (saturation over 0.5; from 0.3 on less and less), what is green or yellow by itself (leaves, a copper roof, paint: more than twice the green that
 * clouds of this brightness have on top (most), or more green than red by 24), everything darker. */
static inline float ramp(float x, float a, float r) { float t = (x - a) * r; t = t < 0 ? 0 : t > 1 ? 1 : t; return t * t * (3 - 2 * t); }

#define KEEP .5f                                                                       /* beside the sun so much of what goes elsewhere stays */
/** 523: how much of the warm colour goes at this place, .45 as in 507; less towards the sun: half of it beside it, all of it from a third of the width on */
static float gone(int x, int y) { if (!(F.sun > 0)) return .45f; const float d = ((float)(x - F.sx) * (x - F.sx) + (float)(y - F.sy) * (y - F.sy)) * F.sr; return .45f * (1 - KEEP * F.sun * (1 - ramp(d, 0, 1))); }
/** m (at most 16) pixels, 0 to 255; warmth: how much of the warm colour goes -> how many changed by more than two levels */
static int clouds(float *restrict R, float *restrict G, float *restrict B, int m, const float warmth) {
    float top = 0; for (int i = 0; i < m; i++) { const float y = .2126f * R[i] + .7152f * G[i] + .0722f * B[i]; top = top > y ? top : y; }
    if (top < 151) return 0; float n = 0;
    for (int i = 0; i < m; i++) {
        const float r = R[i], g = G[i], b = B[i], y = .2126f * r + .7152f * g + .0722f * b, warm = r - b, green = g - .52f * r - .48f * b, hi = r > g ? (r > b ? r : b) : (g > b ? g : b), lo = r < g ? (r < b ? r : b) : (g < b ? g : b), most = y > 150 ? 4 + .12f * (y - 150) : 4;
        const float pale = F.sky * (1 - ramp(hi - lo, .30f * hi, 1 / (.20f * hi + 1e-3f))) * (1 - ramp(g - r, 8, 1 / 16.f)) * (1 - ramp(green, most, .83f / most)), w = pale * ramp(y, 165, 1 / 70.f), g2 = green > 0 ? green * (1 - .9f * pale * ramp(y, 150, 1 / 65.f)) : green;
        const float c = warm > 0 ? warm * (1 - warmth * w * ramp((g - b) / (warm > 1 ? warm : 1), .46f, 1 / .14f)) : warm, room = (255 - y + .7152f * g2) * (1 / .4155f), c2 = c < room ? c : room, b2 = y - .5845f * c2 - .7152f * g2, d = b2 - b;
        R[i] = b2 + c2; G[i] = b2 + .52f * c2 + g2; B[i] = b2; n += d > 2 ? 1.f : 0.f;
    }
    return (int)n;
}

/** the same for rows a to e, columns x0 to x1 of the picture */
static int sky(int a, int e, int x0, int x1) {
    int n = 0;
    for (int y = a; y < e; y++) for (int x = x0; x < x1; x += 16) {
        const int m = x1 - x < 16 ? x1 - x : 16; u8 *restrict p = F.p + (i64)y * F.ys + 3 * x; int top = 0; for (int i = 0; i < m; i++) { const int v = 54 * p[3 * i] + 183 * p[3 * i + 1] + 19 * p[3 * i + 2]; top = top > v ? top : v; }
        if (top < 151 * 256) continue; float R[16], G[16], B[16]; for (int i = 0; i < m; i++) { R[i] = p[3 * i]; G[i] = p[3 * i + 1]; B[i] = p[3 * i + 2]; }
        const int c = clouds(R, G, B, m, gone(x + 8, y)); n += c;
        for (int i = 0; i < m; i++) { p[3 * i] = (u8)(int)(fmin_(fmax_(R[i], 0), 255) + .5f); p[3 * i + 1] = (u8)(int)(fmin_(fmax_(G[i], 0), 255) + .5f); p[3 * i + 2] = (u8)(int)(fmin_(fmax_(B[i], 0), 255) + .5f); }
    }
    return n;
}
