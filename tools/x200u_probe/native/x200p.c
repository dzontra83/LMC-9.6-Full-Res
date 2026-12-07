/* X200 probe v3 native part: CPU look at a 50 MP RAW16 frame held in a GPU_DATA_BUFFER HardwareBuffer (the X200 Ultra
   refuses a CPU-readable 50 MP reader; locking the buffer for CPU afterwards is allowed - Ed's RawR copy path does the
   same). Freestanding: no libc, only libandroid / libnativewindow (AHardwareBuffer) and the JNI function table.
   int W.nat(HardwareBuffer hb, int[18] out, byte[524288] crop): 0 ok, -1 no AHardwareBuffer, -2 lock failed.
   out: 0 width, 1 height, 2 stride (px), 3 format, 4 usage (low 32), 5 lock rc,
        6..9 centre 256x256 sums of |neighbour difference|: H inside 2x2, H across, V inside, V across,
        10..14 64x64 means TL TR BL BR C, 15 crop x, 16 crop y, 17 verdict (1 = 2x2 quad pattern).
   crop: 512x512 RAW16 little-endian from the centre. */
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
__attribute__((visibility("default"))) int Java_x_W_nat(void** env, void* thiz, void* hb, void* outArr, void* cropArr) {
    (void)thiz; int o[18]; for (int i = 0; i < 18; ++i) o[i] = 0;
    SetI seti = (SetI)((void**)*env)[211]; SetB setb = (SetB)((void**)*env)[208];
    void* b = AHardwareBuffer_fromHardwareBuffer(env, hb);
    if (!b) { seti(env, outArr, 0, 18, o); return -1; }
    Desc d; AHardwareBuffer_describe(b, &d);
    o[0] = (int)d.w; o[1] = (int)d.h; o[2] = (int)d.stride; o[3] = (int)d.format; o[4] = (int)d.usage;
    void* v = 0; int rc = AHardwareBuffer_lock(b, 3 /* CPU_READ_OFTEN */, -1, 0, &v); o[5] = rc;
    if (rc || !v) { seti(env, outArr, 0, 18, o); return -2; }
    const unsigned short* p = (const unsigned short*)v; int w = (int)d.w, h = (int)d.h, st = (int)d.stride;
    int x0 = (w / 2 - 128) & ~7, y0 = (h / 2 - 128) & ~7;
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
    int cx = (w / 2 - 256) & ~7, cy = (h / 2 - 256) & ~7; o[15] = cx; o[16] = cy;
    for (int r = 0; r < 512; ++r) setb(env, cropArr, r * 1024, 1024, (const signed char*)(p + (long)(cy + r) * st + cx));
    AHardwareBuffer_unlock(b, 0);
    seti(env, outArr, 0, 18, o);
    return 0;
}
