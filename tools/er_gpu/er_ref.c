/* CPU reference for the GPU ER remosaic: runs libtbin's quad.c (X96_136 sources, GPL-3.0, C port of RawR's
 * CfaRemosaic Detail by Ed) up to pass C, single thread, and hands back each stage for comparison:
 * the QSC-corrected source, the green plane, the Bayer output before denoise / green equilibration / merge, and the
 * per-shot inverse gain table. Build: cc -O2 -shared -fPIC -I<dir with tbin.c> -o er_ref.so er_ref.c -lm */
#define HOST_TEST 1
typedef void* jobject; typedef const void* const* JNIEnv;
#include "tbin.c"
int er_ref(const u16* src, int w, int h, u16* corr, u16* green, u16* out, float* qtab, int stages) {
    static u16* dst; if (!dst) dst = (u16*)malloc((i64)OW * OH * 2);
    if (!q_take()) return 22;
    int rc = quad_prepare(src, 8192 * 2, w, h, dst, 64); if (rc) { q_drop(); return rc; }
    q_rem();                                              /* QSC, pass A, M, C (mode 0), single thread */
    for (int y = 0; y < h; ++y) {
        if (corr) for (int x = 0; x < w; ++x) corr[(i64)y * w + x] = qj.qsc ? q_corr[(i64)y * w + x] : src[(i64)y * 8192 + x];
        if (green) for (int x = 0; x < w; ++x) green[(i64)y * w + x] = q_green[(i64)y * w + x];
        if (out) for (int x = 0; x < w; ++x) out[(i64)y * w + x] = dst[(i64)y * OW + x];
    }
    if (qtab) for (int i = 0; i < 3 * 4 * QSC_GY * QSC_GX; ++i) qtab[i] = (&q_qtab[0][0][0][0])[i];
    q_drop(); return qj.qsc ? 1 : 0;
}
int er_taps(int* ntaps, int* tap) {                      /* [4][4] counts; [4][4][64] (dbx, dby, sp as float bits) */
    q_build_taps();
    for (int p = 0; p < 16; ++p) { ntaps[p] = q_ntaps[p >> 2][p & 3];
        for (int k = 0; k < 64; ++k) { qtap t = q_taps[p >> 2][p & 3][k]; tap[(p * 64 + k) * 3] = t.dbx; tap[(p * 64 + k) * 3 + 1] = t.dby;
            union { float f; int i; } u; u.f = t.sp; tap[(p * 64 + k) * 3 + 2] = u.i; } }
    return 0;
}
