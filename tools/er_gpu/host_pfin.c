/* X96_253 host test: the single-frame ER path with the per-shot passes on the worker threads (rebuild/X96_279/tbin,
   NEWVER) against the X96_252 sources (single-thread q_autoqsc / q_geq / nz_measure / bl_fix). Each build writes the
   final frame (after N.f's steps) and the log text of every frame; the shell compares them (cmp).
   GPL-3.0 (libtbin sources: Ed / RawR, LICENSE-RAWR).
   new: cc -O2 -DNEWVER -I<X96_253 tbin> host_pfin.c -o /tmp/pfin_new -ldl -lpthread -lm
   old: cc -O2 -I<X96_252 tbin> -I<dir with jni_part.c = X96_252 tbin.c lines from '#define NB_GX' to bl_fix's end,
        nz_measure / nz_reset renamed nzm2 / nzr2> host_pfin.c -o /tmp/pfin_old -ldl -lpthread -lm
   run: EGL_PLATFORM=surfaceless /tmp/pfin_xxx OUTDIR THREADS DN GPU RAW16 [RAW16 ...] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#include <pthread.h>
#include <time.h>
#define HOST_TEST 1
typedef void* jobject; typedef const void* const* JNIEnv;
#include "tbin.c"
#ifndef NEWVER
#include "jni_part.c"
#define nz_measure_real nzm2
#else
#define nz_measure_real nz_measure
#endif
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e3 + t.tv_nsec / 1e6; }
static void* lgl, *legl; static void* (*gpa)(const char*);
static void* res(const char* n) { void* p = dlsym(legl, n); if (!p) p = dlsym(lgl, n); if (!p && gpa) p = gpa(n); return p; }
static void* worker(void* a) { (void)a; tbin_work(); return 0; }
int main(int argc, char** argv) {
    const char* od = argv[1]; int NT = atoi(argv[2]), dn = atoi(argv[3]) ? (3 << 23) | (2 << 26) : 0, gpu = atoi(argv[4]);
    if (gpu) {
        legl = dlopen("libEGL.so.1", RTLD_NOW | RTLD_GLOBAL); lgl = dlopen("libGLESv2.so.2", RTLD_NOW | RTLD_GLOBAL);
        gpa = (void* (*)(const char*))dlsym(legl, "eglGetProcAddress");
        void* lx = dlopen("/tmp/libx251host.so", RTLD_NOW); ((void (*)(void* (*)(const char*)))dlsym(lx, "x242_test_set"))(res);
        q_gtest_fn = dlsym(lx, "x251_er_gpu");
    }
    q_gtest_on = gpu;
#ifdef NEWVER
    if (getenv("PFOFF")) pf_test_off = 1;
#endif
    u16* raw = malloc((size_t)8192 * 6144 * 2); u16* dst = q_acquire();
    for (int i = 5; i < argc; ++i) {
        FILE* f = fopen(argv[i], "rb"); if (!f || fread(raw, 2, (size_t)8192 * 6144, f) < (size_t)8192 * 6128) return 1; fclose(f);
        memset(dst, 0, (size_t)OW * OH * 2);
        double t0 = now();
        int rc = quad_start(raw, 8192 * 2, 8160 | dn, 6128, dst); double t1 = now();
        pthread_t th[16]; for (int k = 0; k < NT - 1; ++k) pthread_create(&th[k], 0, worker, 0); tbin_work(); for (int k = 0; k < NT - 1; ++k) pthread_join(th[k], 0);
        double t2 = now(); int was = tj.quad; int rc2 = tbin_finish();
        /* N.f's steps (WB_R / WB_B = 1) */
#ifdef NEWVER
        int pfd = pf.did; pf.did = 0;
#else
        int pfd = 0;
#endif
        if (was && !pm_lastjob && !pfd) nz_measure_real(dst, 8160, 6128);
        if (mg_txt[0]) { char* o = nz_txt; while (*o) ++o; nz_puts(&o, " | "); for (const char* m = mg_txt; *m && o < nz_txt + sizeof(nz_txt) - 1; ) *o++ = *m++; *o = 0; mg_txt[0] = 0; }
        if (BLFIX && was && !pm_lastjob && !pfd) bl_fix(dst);
        double t3 = now();
        char fn[512]; snprintf(fn, sizeof fn, "%s/f%d.bin", od, i - 5); f = fopen(fn, "wb"); fwrite(dst, 2, (size_t)OW * OH, f); fclose(f);
        snprintf(fn, sizeof fn, "%s/f%d.txt", od, i - 5); f = fopen(fn, "w"); fprintf(f, "%s\n", nz_txt); fclose(f);
        printf("frame %d rc %d/%d: N.q %.0f | workers %.0f | finish %.0f | total %.0f ms | %s\n", i - 5, rc, rc2, t1 - t0, t2 - t1, t3 - t2, t3 - t0, nz_txt);
    }
    return 0;
}
