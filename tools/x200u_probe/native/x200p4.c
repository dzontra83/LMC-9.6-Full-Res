/* X200 probe v4 native part: CPU look at a 50 MP RAW16 frame held in a GPU_DATA_BUFFER HardwareBuffer.
   v4 (after v3: the main's centre crop was clipped to 1023 everywhere, corners near black): a whole-frame preview
   (8x8 box average), whole-frame statistics, and the 512x512 crop / quad test taken from the best-exposed tile
   instead of the centre. Freestanding: no libc, only libnativewindow (AHardwareBuffer) and the JNI function table.
   int W.nat(HardwareBuffer hb, int[32] out, byte[524288] crop, byte[1572864] preview): 0 ok, -1 no buffer, -2 lock.
   out: 0 width, 1 height, 2 stride (px), 3 format, 4 usage (low 32), 5 lock rc,
        6..9 best tile's centre 256x256 sums of |neighbour difference|: H inside 2x2, H across, V inside, V across,
        10..14 64x64 means TL TR BL BR C, 15 crop x, 16 crop y, 17 verdict (1 = 2x2 quad pattern),
        18 min, 19 max, 20 permille >= 1020, 21 permille <= 70, 22 mean (every 4th pixel, every 4th row),
        23 preview width, 24 preview height, 25 best tile's share of well-exposed samples (permille).
   crop: 512x512 RAW16 little-endian from the best tile. preview: (w/8) x (h/8) RAW16 little-endian, 8x8 means. */
typedef struct { unsigned w, h, layers, format; unsigned long long usage; unsigned stride, rfu0; unsigned long long rfu1; } Desc;
extern void* AHardwareBuffer_fromHardwareBuffer(void* env, void* obj);
extern void AHardwareBuffer_describe(const void* b, Desc* d);
extern int AHardwareBuffer_lock(void* b, unsigned long long usage, int fence, const void* rect, void** out);
extern int AHardwareBuffer_unlock(void* b, int* fence);
typedef void (*SetI)(void*, void*, int, int, const int*);
typedef void (*SetB)(void*, void*, int, int, const signed char*);
static int mean64(const unsigned short* p, int st, int x0, int y0) {
    int s = 0; for (int y = 0; y < 64; ++y) for (int x = 0; x < 64; ++x) s += p[(long)(y0 + y) * st + x0 + x];
    return s / 4096;
}
static unsigned short prow[1024];
__attribute__((visibility("default"))) int Java_x_W_nat(void** env, void* thiz, void* hb, void* outArr, void* cropArr, void* prevArr) {
    (void)thiz; int o[32]; for (int i = 0; i < 32; ++i) o[i] = 0;
    SetI seti = (SetI)((void**)*env)[211]; SetB setb = (SetB)((void**)*env)[208];
    void* b = AHardwareBuffer_fromHardwareBuffer(env, hb);
    if (!b) { seti(env, outArr, 0, 32, o); return -1; }
    Desc d; AHardwareBuffer_describe(b, &d);
    o[0] = (int)d.w; o[1] = (int)d.h; o[2] = (int)d.stride; o[3] = (int)d.format; o[4] = (int)d.usage;
    void* v = 0; int rc = AHardwareBuffer_lock(b, 3 /* CPU_READ_OFTEN */, -1, 0, &v); o[5] = rc;
    if (rc || !v) { seti(env, outArr, 0, 32, o); return -2; }
    const unsigned short* p = (const unsigned short*)v; int w = (int)d.w, h = (int)d.h, st = (int)d.stride;
    /* whole-frame statistics */
    int mn = 65535, mx = 0; long long sum = 0, n = 0, clip = 0, dark = 0;
    for (int y = 0; y < h; y += 4) for (int x = 0; x < w; x += 4) {
        int c = p[(long)y * st + x]; if (c < mn) mn = c; if (c > mx) mx = c; sum += c; ++n;
        if (c >= 1020) ++clip; if (c <= 70) ++dark;
    }
    o[18] = mn; o[19] = mx; o[20] = (int)(clip * 1000 / n); o[21] = (int)(dark * 1000 / n); o[22] = (int)(sum / n);
    /* preview: 8x8 means, at most 1024 wide */
    int pw = w / 8, ph = h / 8; if (pw > 1024) pw = 1024; if (ph > 768) ph = 768; o[23] = pw; o[24] = ph;
    for (int r = 0; r < ph; ++r) {
        for (int c = 0; c < pw; ++c) {
            int s = 0; const unsigned short* q = p + (long)(r * 8) * st + c * 8;
            for (int y = 0; y < 8; ++y) for (int x = 0; x < 8; ++x) s += q[(long)y * st + x];
            prow[c] = (unsigned short)(s >> 6);
        }
        setb(env, prevArr, r * pw * 2, pw * 2, (const signed char*)prow);
    }
    /* best tile: most samples between 80 and 1000 (every 8th pixel), ties -> nearer the centre */
    int bx = (w / 2 - 256) & ~7, by = (h / 2 - 256) & ~7, best = -1; long long bd = 0;
    for (int ty = 0; ty + 512 <= h; ty += 256) for (int tx = 0; tx + 512 <= w; tx += 256) {
        int good = 0;
        for (int y = ty; y < ty + 512; y += 8) for (int x = tx; x < tx + 512; x += 8) {
            int c = p[(long)y * st + x]; if (c >= 80 && c <= 1000) ++good;
        }
        long long dx = tx + 256 - w / 2, dy = ty + 256 - h / 2, dd = dx * dx + dy * dy;
        if (good > best || (good == best && dd < bd)) { best = good; bd = dd; bx = tx; by = ty; }
    }
    o[25] = best * 1000 / 4096;
    int x0 = bx + 128, y0 = by + 128;
    for (int y = y0; y < y0 + 256; ++y) for (int x = x0; x < x0 + 256; ++x) {
        int c = p[(long)y * st + x], r = p[(long)y * st + x + 1], dn = p[(long)(y + 1) * st + x];
        int dh = r - c; if (dh < 0) dh = -dh; int dv = dn - c; if (dv < 0) dv = -dv;
        if (x & 1) o[7] += dh; else o[6] += dh;
        if (y & 1) o[9] += dv; else o[8] += dv;
    }
    o[17] = (long long)o[7] * 10 > (long long)o[6] * 13 && (long long)o[9] * 10 > (long long)o[8] * 13;
    int w8 = w / 8, h8 = h / 8;
    o[10] = mean64(p, st, w8, h8); o[11] = mean64(p, st, w - w8 - 64, h8); o[12] = mean64(p, st, w8, h - h8 - 64);
    o[13] = mean64(p, st, w - w8 - 64, h - h8 - 64); o[14] = mean64(p, st, w / 2 - 32, h / 2 - 32);
    o[15] = bx; o[16] = by;
    for (int r = 0; r < 512; ++r) setb(env, cropArr, r * 1024, 1024, (const signed char*)(p + (long)(by + r) * st + bx));
    AHardwareBuffer_unlock(b, 0);
    seti(env, outArr, 0, 32, o);
    return 0;
}
