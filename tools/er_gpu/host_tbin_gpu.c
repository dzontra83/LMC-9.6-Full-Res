/* X96_251 host test of the libtbin hook (rebuild/X96_271/tbin, HOST_TEST) with the native GPU driver
   (/tmp/libx251host.so, Mesa): single-frame and pre-merge paths, GPU off (x96_ergpu252_off.txt) / on (default) / check,
   outputs compared.
   GPL-3.0 (libtbin sources: Ed / RawR, LICENSE-RAWR).
   cc -O2 -I../../rebuild/X96_271/tbin -o /tmp/host_tbin_gpu host_tbin_gpu.c -ldl -lpthread
   EGL_PLATFORM=surfaceless /tmp/host_tbin_gpu RAW16_a RAW16_b */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <dlfcn.h>
#include <pthread.h>
#define HOST_TEST 1
typedef void* jobject; typedef const void* const* JNIEnv;
#include "tbin.c"
static void* lgl, *legl; static void* (*gpa)(const char*);
static void* res(const char* n) { void* p = dlsym(legl, n); if (!p) p = dlsym(lgl, n); if (!p && gpa) p = gpa(n); return p; }
static void* worker(void* a) { (void)a; tbin_work(); return 0; }
static void work4(void) { pthread_t t[3]; for (int i = 0; i < 3; ++i) pthread_create(&t[i], 0, worker, 0); tbin_work(); for (int i = 0; i < 3; ++i) pthread_join(t[i], 0); }
static u16* rd(const char* p) { FILE* f = fopen(p, "rb"); u16* b = malloc((size_t)8192 * 6144 * 2); if (!f || fread(b, 2, (size_t)8192 * 6144, f) != (size_t)8192 * 6144) exit(1); fclose(f); return b; }
static int fails;
static void cmp(const char* what, const u16* a, const u16* b) {
    size_t n = 0; int mx = 0; for (size_t i = 0; i < (size_t)OW * OH; ++i) { int d = abs((int)a[i] - (int)b[i]); if (d) { ++n; if (d > mx) mx = d; } }
    printf("%s %s: %zu pixels differ, max %d\n", n ? "FAIL" : "PASS", what, n, mx); fails += n != 0;
}
static int single(const u16* src, u16* dst, int dn) {
    memset(dst, 0, (size_t)OW * OH * 2);
    pm_free(); pm.armed = 0; pm.job = 0; mg_begin(0, 25);     /* as N.n before a single-frame shot */
    int rc = quad_start(src, 8192 * 2, 8160 | dn, 6128, dst); if (rc) return rc;
    work4(); return tbin_finish();
}
static int premerge(u16* f0, u16* f1, u16* dst, int dn) {
    memset(dst, 0, (size_t)OW * OH * 2);
    pm_begin(2, 25); pm_register(f0, 8192 * 2); pm_register(f1, 8192 * 2);
    int rc = quad_start(f0, 8192 * 2, 8160 | dn, 6128, dst); if (rc) return rc;
    if (!pm.job) return 99;
    work4(); rc = tbin_finish();
    memcpy(dst, pm.keep, (size_t)OW * OH * 2);   /* merged result */
    return rc;
}
int main(int argc, char** argv) {
    legl = dlopen("libEGL.so.1", RTLD_NOW | RTLD_GLOBAL); lgl = dlopen("libGLESv2.so.2", RTLD_NOW | RTLD_GLOBAL);
    gpa = (void* (*)(const char*))dlsym(legl, "eglGetProcAddress");
    void* lx = dlopen("/tmp/libx251host.so", RTLD_NOW); if (!lx) { printf("%s\n", dlerror()); return 1; }
    ((void (*)(void* (*)(const char*)))dlsym(lx, "x242_test_set"))(res);
    q_gtest_fn = dlsym(lx, "x251_er_gpu");
    u16* a = rd(argv[1]); u16* b = rd(argv[2]); u16* f1 = malloc((size_t)8192 * 6144 * 2);
    memcpy(f1, b, (size_t)8192 * 6144 * 2);
    u16* cpu = malloc((size_t)OW * OH * 2); u16* gpu = malloc((size_t)OW * OH * 2);
    /* X96_253: N.w with no job = GPU warm-up (once); a second call does nothing */
    q_gtest_on = 1; tbin_work(); int w1 = q_gwrc, ms1 = q_gwms; tbin_work();
    printf("%s warm-up: rc %d, %d ms; second call: rc %d (no repeat)\n", w1 == 0 && q_gwrc == 0 ? "PASS" : "FAIL", w1, ms1, q_gwrc); fails += w1 != 0;
    int dns[2] = {0, (3 << 23) | (2 << 26)};
    for (int k = 0; k < 2; ++k) {
        int dn = dns[k]; char t[160];
        q_gtest_on = 0; int r1 = single(a, cpu, dn);
        if (q_gfr) { printf("FAIL GPU ran with the off marker\n"); ++fails; } else printf("PASS off marker: no GPU call\n");
        q_gtest_on = 1; int r2 = single(a, gpu, dn);
        { int ran = q_gok == 1 || strstr(nz_txt, " ergpu=0,") != 0;   /* X96_253: the log step (in the workers now) resets the counters */
          snprintf(t, sizeof t, "single dn=%d: rc %d/%d gpu ran %d", k, r1, r2, ran); cmp(t, cpu, gpu); if (!ran) { printf("FAIL GPU did not run\n"); ++fails; } q_gok = q_gfr = 0; }
        q_gtest_on = 0; r1 = premerge(a, f1, cpu, dn);
        if (q_gfr) { printf("FAIL GPU ran with the off marker (premerge)\n"); ++fails; }
        q_gtest_on = 1; r2 = premerge(a, f1, gpu, dn);
        snprintf(t, sizeof t, "premerge dn=%d: rc %d/%d gpu rc %d ok %d/%d (%s)", k, r1, r2, q_grc, q_gok, q_gfr, mg_txt); cmp(t, cpu, gpu); q_gok = q_gfr = 0;
        q_gtest_chk = 1; r2 = premerge(a, f1, gpu, dn); q_gtest_chk = 0;
        snprintf(t, sizeof t, "premerge check dn=%d: rc %d, ok %d/%d, chk %lld differ / max %d", k, r2, q_gok, q_gfr, q_gndiff, q_gmaxd);
        cmp(t, cpu, gpu); if (q_gndiff != 0 || q_gok != 2) { printf("FAIL check stats\n"); ++fails; } q_gok = q_gfr = 0; q_gndiff = -1;
    }
    /* X96_253 rev 4: a buffer GCam gives back (N.r) is marked MADV_FREE while still ours; libtbin's own releases are not */
    { int u0 = q_inuse(), c0 = q_lazy_calls; void* p1 = q_acquire(); q_release(p1); int c1 = q_lazy_calls; void* p2 = q_acquire();
      int r = q_release_lazy(p2), c2 = q_lazy_calls, again = q_release_lazy(p2), c3 = q_lazy_calls, bogus = q_release_lazy(f1);
      int good = p1 && p2 == p1 && c1 == c0 && r == 1 && c2 == c0 + 1 && again == 1 && c3 == c2 && !bogus && q_inuse() == u0;
      printf("%s pool give-back: lazy free on N.r only (%d), not twice, other buffers ignored; busy %d, made %d\n", good ? "PASS" : "FAIL", c2 - c0, q_inuse(), q_mapped());
      fails += !good; }
    printf("%d failed\n", fails); return fails != 0;
}
