/* X96_445: + mode 4, ultra-wide lens correction of the final RGB (ldc445.h).
 * X96_382: highlight clip for 12 MP RAW (DCG and normal) + final-RGB pink-highlight check. Original code.
 *
 * Why: on the vivo X300 Ultra the green CFA channels clip first (RAW_LEVELS 2026-12-16: ~3,700 green samples at the
 * clip 8696 against 180 red / 290 blue). GCam is not told where green clips (Sabre green_clipping_point = inf), so a
 * clipped area keeps the white-balance ratio (R x2.2, B x1.6, G x1) and burnt-out sky / sun / lamps come out pink.
 *
 * Mode 1 (RAW, in place, RGGB, 16-bit little endian): find the clip level of the frame (highest sample, with at least
 * 8 samples at it in a 1/4 row sample, at least 6000 (14-bit) / 700 (10-bit) above black); every 2x2 cell with any sample at the clip becomes neutral
 * white after white balance: G = clip, R = black + (clip - black) / gR, B = black + (clip - black) / gB
 * (gR, gB = the camera's white-balance gains relative to green). This is the standard "clip highlights" method of RAW
 * converters. Cells below the clip are not touched.
 * Mode 2 (final RGB, 8-bit interleaved, address set by mode-less N.n(lo, hi)): automatic check. Count bright, nearly
 * neutral pixels where green is clearly below red or blue (pink / salmon highlight). Only when there are enough of
 * them, lift the lower channels of such pixels towards the highest one (blown highlight -> white), weighted by
 * brightness. Returns the number of pixels changed, or -(count found) when the check found too few to act.
 * Mode 3: returns the clip level of the last mode-1 frame (log).
 *
 * JNI: registered on TemporalBinning$N.c(Ljava/nio/ByteBuffer;III)I and TemporalBinning$N.n(II)V (both unused by the
 * app; libtbin exports them but registration wins). JNI_OnLoad returns JNI_ERR if registration fails, so
 * System.loadLibrary throws and the app never calls them.
 * Freestanding: no libc; /proc/self/maps is read with raw syscalls to make sure the RAW buffer is writable.
 */
typedef unsigned long u64;
typedef unsigned short u16;
typedef unsigned char u8;

static long sc6(long nr, long a0, long a1, long a2, long a3, long a4, long a5) {
    register long x8 __asm__("x8") = nr, x0 __asm__("x0") = a0, x1 __asm__("x1") = a1, x2 __asm__("x2") = a2,
        x3 __asm__("x3") = a3, x4 __asm__("x4") = a4, x5 __asm__("x5") = a5;
    __asm__ volatile("svc 0" : "+r"(x0) : "r"(x8), "r"(x1), "r"(x2), "r"(x3), "r"(x4), "r"(x5) : "memory", "cc");
    return x0;
}

/* ---- writable check: the mapping that holds [p, p + n) must be writable ---- */
static u64 wr_lo, wr_hi;            /* last range found writable */
static char mapbuf[65536];
static int hexv(char c) { return c >= '0' && c <= '9' ? c - '0' : c >= 'a' && c <= 'f' ? c - 'a' + 10 : -1; }
static int writable(u64 p, u64 n) {
    if (p >= wr_lo && p + n <= wr_hi) return 1;
    long fd = sc6(56, -100, (long)"/proc/self/maps", 0, 0, 0, 0);       /* openat(AT_FDCWD, ..., O_RDONLY) */
    if (fd < 0) return 0;
    int ok = 0; long carry = 0;
    for (;;) {
        long r = sc6(63, fd, (long)(mapbuf + carry), (long)(sizeof(mapbuf) - 1 - carry), 0, 0, 0);
        if (r <= 0) break;
        long len = carry + r, i = 0, ls = 0;
        for (; i < len; i++) {
            if (mapbuf[i] != '\n') continue;
            /* line mapbuf[ls .. i): "start-end perms ..." */
            u64 s = 0, e = 0; long k = ls; int v;
            while (k < i && (v = hexv(mapbuf[k])) >= 0) { s = s * 16 + (u64)v; k++; }
            if (k < i && mapbuf[k] == '-') k++;
            while (k < i && (v = hexv(mapbuf[k])) >= 0) { e = e * 16 + (u64)v; k++; }
            if (k + 2 < i && p >= s && p + n <= e) {
                ok = mapbuf[k + 1] == 'r' && mapbuf[k + 2] == 'w';
                if (ok) { wr_lo = s; wr_hi = e; }
                sc6(57, fd, 0, 0, 0, 0, 0); return ok;
            }
            ls = i + 1;
        }
        carry = len - ls;
        if (carry >= (long)sizeof(mapbuf) - 1) carry = 0;          /* absurd line; drop */
        for (long j = 0; j < carry; j++) mapbuf[j] = mapbuf[ls + j];
    }
    sc6(57, fd, 0, 0, 0, 0, 0);
    return ok;
}

static int last_clip;
static u64 rgb_addr;

/* mode 1: RAW highlight clip. Returns cells changed (0 = nothing clipped), negative = refused. */
int hl_raw(u8 *base, u64 cap, int w, int h, int stride, int gr256, int gb256) {
    if (!base || w < 16 || h < 16 || (w & 1) || (h & 1) || stride < 2 * w || (stride & 1)) return -2;
    if ((u64)stride * (u64)(h - 1) + 2u * (u64)w > cap) return -3;
    if (gr256 < 64 || gr256 > 4095 || gb256 < 64 || gb256 > 4095) return -4;
    /* pass 1: sample every 4th row pair for the clip level */
    int mx = 0, nmx = 0, mn = 65535;
    for (int y = 0; y < h; y += 8) {
        const u16 *r0 = (const u16 *)(base + (u64)y * stride);
        const u16 *r1 = (const u16 *)(base + (u64)(y + 1) * stride);
        for (int x = 0; x < w; x++) {
            int a = r0[x], b = r1[x];
            if (a < mn) mn = a; if (b < mn) mn = b;
            if (a > mx) { mx = a; nmx = 0; } if (a == mx) nmx++;
            if (b > mx) { mx = b; nmx = 0; } if (b == mx) nmx++;
        }
    }
    int bl = mn > 512 ? 1024 : 64;                                  /* 14-bit DCG black ~1024, 10-bit 64 */
    last_clip = mx;
    if (nmx < 8 || mx < bl + (bl == 1024 ? 6000 : 700)) return 0;   /* not clipped (main DCG clip 8696, tele 16382, 10-bit 1023) */
    if (!writable((u64)base, (u64)stride * (u64)(h - 1) + 2u * (u64)w)) return -5;
    int c = mx - 1;                                                  /* at or above -> clipped */
    int W = mx - bl;
    u16 R = (u16)(bl + (W * 256 + gr256 / 2) / gr256), B = (u16)(bl + (W * 256 + gb256 / 2) / gb256), G = (u16)mx;
    int n = 0;
    for (int y = 0; y < h; y += 2) {
        u16 *r0 = (u16 *)(base + (u64)y * stride);
        u16 *r1 = (u16 *)(base + (u64)(y + 1) * stride);
        for (int x = 0; x < w; x += 2) {
            if (r0[x] >= c || r0[x + 1] >= c || r1[x] >= c || r1[x + 1] >= c) {
                r0[x] = R; r0[x + 1] = G; r1[x] = G; r1[x + 1] = B; n++;
            }
        }
    }
    return n;
}

/* mode 2: final RGB check + fix. */
int hl_rgb(u8 *p, int w, int h, int xs, int ys, int cs) {
    if (!p || w < 16 || h < 16 || xs < 1 || cs < 1 || ys < w * xs) return -2;
    /* check: bright, nearly neutral, green clearly below red or blue */
    int found = 0;
    for (int y = 0; y < h; y += 2) {
        const u8 *row = p + (long)y * ys;
        for (int x = 0; x < w; x += 2) {
            const u8 *q = row + (long)x * xs;
            int r = q[0], g = q[cs], b = q[2 * cs];
            int mx = r > g ? (r > b ? r : b) : (g > b ? g : b), mn = r < g ? (r < b ? r : b) : (g < b ? g : b);
            if (mx >= 245 && mn >= 200 && mx - mn <= 40 && (r - g >= 8 || b - g >= 6)) found++;
        }
    }
    int need = (w / 2) * (h / 2) / 4000;                         /* 0.025 % of the frame */
    if (need < 200) need = 200;
    if (found < need) return -found;
    int n = 0;
    for (int y = 0; y < h; y++) {
        u8 *row = p + (long)y * ys;
        for (int x = 0; x < w; x++) {
            u8 *q = row + (long)x * xs;
            int r = q[0], g = q[cs], b = q[2 * cs];
            int mx = r > g ? (r > b ? r : b) : (g > b ? g : b), mn = r < g ? (r < b ? r : b) : (g < b ? g : b);
            if (mx < 230 || mn < 190 || mx - mn > 48) continue;
            if (!(r - g >= 4 || b - g >= 3)) continue;               /* only pink / salmon (green low) */
            int t1 = (mn - 190) * 256 / 40; if (t1 > 256) t1 = 256;
            int t2 = (mx - 230) * 256 / 20; if (t2 > 256) t2 = 256;
            int t3 = (48 - (mx - mn)) * 256 / 16; if (t3 > 256) t3 = 256;
            int t = t1 * t2 / 256 * t3 / 256;
            if (t <= 0) continue;
            q[0] = (u8)(r + ((mx - r) * t + 128) / 256);
            q[cs] = (u8)(g + ((mx - g) * t + 128) / 256);
            q[2 * cs] = (u8)(b + ((mx - b) * t + 128) / 256);
            n++;
        }
    }
    return n;
}

#include "ldc445.h"

/* ---- JNI ---- */
typedef void *JNIEnv_;   /* JNIEnv* = const struct JNINativeInterface ** */
typedef void **(*fn_t)(void);
#define JNI_FN(env, idx) ((*(void ***)(env))[idx])
typedef void *(*GetDirectBufferAddress_t)(void *, void *);
typedef long long (*GetDirectBufferCapacity_t)(void *, void *);

static int n_c(void *env, void *cls, void *buf, int a, int b, int c) {
    (void)cls;
    int mode = (c >> 24) & 0x7f;
    if (mode == 3) return last_clip;
    if (mode == 1) {
        if (!buf) return -1;
        u8 *base = (u8 *)((GetDirectBufferAddress_t)JNI_FN(env, 230))(env, buf);
        long long cap = ((GetDirectBufferCapacity_t)JNI_FN(env, 231))(env, buf);
        if (!base || cap <= 0) return -1;
        return hl_raw(base, (u64)cap, a & 0xffff, (int)((unsigned)a >> 16), b, c & 0xfff, (c >> 12) & 0xfff);
    }
    if (mode == 4) {                                   /* X96_445 UW lens correction, address from N.n */
        u8 *p = (u8 *)rgb_addr; rgb_addr = 0;
        int w = a & 0xffff, h = (int)((unsigned)a >> 16);
        if (!p) return -2;
        if (b <= 0 || h <= 0) return -5;           /* GCam's own write view (like mode 2): no maps check */
        return ldc_rgb(p, w, h, (c >> 8) & 0xff, b, c & 0xff);
    }
    if (mode == 2) {
        u8 *p = (u8 *)rgb_addr; rgb_addr = 0;
        return hl_rgb(p, a & 0xffff, (int)((unsigned)a >> 16), (c >> 8) & 0xff, b, c & 0xff);
    }
    return -9;
}
static void n_n(void *env, void *cls, int lo, int hi) {
    (void)env; (void)cls;
    rgb_addr = ((u64)(unsigned)hi << 32) | (u64)(unsigned)lo;
}

typedef struct { const char *name; const char *sig; void *fn; } JNINativeMethod_;
typedef int (*GetEnv_t)(void *, void **, int);
typedef void *(*FindClass_t)(void *, const char *);
typedef int (*RegisterNatives_t)(void *, void *, const JNINativeMethod_ *, int);
typedef void (*ExceptionClear_t)(void *);

__attribute__((visibility("default"))) int JNI_OnLoad(void *vm, void *reserved) {
    (void)reserved;
    void *env = 0;
    if (((GetEnv_t)((*(void ***)vm)[6]))(vm, &env, 0x00010006) != 0 || !env) return -1;
    void *cls = ((FindClass_t)JNI_FN(env, 6))(env, "TemporalBinning$N");
    if (!cls) { ((ExceptionClear_t)JNI_FN(env, 17))(env); return -1; }
    static const JNINativeMethod_ m[2] = {
        {"c", "(Ljava/nio/ByteBuffer;III)I", (void *)n_c},
        {"n", "(II)V", (void *)n_n},
    };
    if (((RegisterNatives_t)JNI_FN(env, 215))(env, cls, m, 2) != 0) { ((ExceptionClear_t)JNI_FN(env, 17))(env); return -1; }
    return 0x00010006;
}
