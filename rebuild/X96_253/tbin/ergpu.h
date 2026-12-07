/* X96_251: ER remosaic on the GPU - libtbin side (included in quad.c before quad_prepare). GPL-3.0 (LICENSE-RAWR).
   X96_252: on by default (251: opt-in with Download/x96_ergpu251_on.txt); Download/x96_ergpu252_off.txt -> CPU. Mode 0 frames with the QSC stage (main / tele 50 MP) send QSC + passes A, M, C
   to x251_er_gpu in libx96cfa187.so (same process; found through /proc/self/maps and its ELF dynamic symbols, since
   this lib is freestanding and has no dlsym). Bit-exact with the CPU passes on Mesa; on the phone the GPU's float
   division / exp may round differently, so Download/x96_ergpu251_check.txt (pre-merge path) runs the GPU into a scratch
   buffer, keeps the CPU result, and logs how many pixels differ. Any GPU failure -> the CPU passes, as before.
   Single-frame path: the first worker in q_rem claims the GPU, the others yield until it is done.
   Pre-merge: P_SETUP runs the GPU; P_QSC / P_A / P_M / P_C items then do nothing. */
typedef unsigned long long q_u64;
typedef int (*q_gfn_t)(const u16*, int, int, int, int, const float*, const int*, u16*, int);
typedef int (*q_gstat_t)(int);
static q_gfn_t q_gfn; static q_gstat_t q_gstf; static int q_gtried;
static volatile int q_gst;                                 /* per frame: 0 free, 1 running, 2 done, 3 failed / check */
static int q_greq, q_gchk, q_gdone; static volatile int q_gchkp;
static int q_grc = 1, q_gms, q_gfr, q_gok, q_gmaxd = -1, q_gerr; static i64 q_gndiff = -1;
static int q_gblack; static u16* q_gscr; static i64 q_gscr_cap;
static int q_gtb[16 + 1024 * 4]; static int q_gtbok;

static long q_svc(long n, long a, long b, long c, long d) {
#ifdef HOST_TEST
#ifdef HOST_SYSCALL                                       /* host test of the lookup: aarch64 numbers -> x86-64 */
    extern long syscall(long, ...); long m = n == 56 ? 257 : n == 63 ? 0 : n == 57 ? 3 : n == 48 ? 269 : n == 113 ? 228 : -1;
    return m < 0 ? -1 : syscall(m, a, b, c, d);
#else
    (void)n; (void)a; (void)b; (void)c; (void)d; return -1;
#endif
#else
    register long x0 __asm__("x0") = a; register long x1 __asm__("x1") = b; register long x2 __asm__("x2") = c;
    register long x3 __asm__("x3") = d; register long x8 __asm__("x8") = n;
    __asm__ volatile("svc 0" : "+r"(x0) : "r"(x1), "r"(x2), "r"(x3), "r"(x8) : "memory");
    return x0;
#endif
}
static i64 q_gnow(void) { long ts[2] = {0, 0}; q_svc(113, 1, (long)ts, 0, 0); return (i64)ts[0] * 1000 + ts[1] / 1000000; }
#ifdef HOST_TEST
int q_gtest_on, q_gtest_chk; void* q_gtest_fn;          /* host test: markers and the driver come from the test */
static int q_gfind(const char* s, i64 n, const char* w);
static int q_gmarker(const char* p) { int n = 0; while (p[n]) ++n; return q_gfind(p, n, "check") >= 0 ? q_gtest_chk : q_gfind(p, n, "_off") >= 0 ? !q_gtest_on : q_gtest_on; }
#else
static int q_gmarker(const char* p) { return q_svc(48, -100, (long)p, 0, 0) == 0; }      /* faccessat F_OK */
#endif
static int q_gfind(const char* s, i64 n, const char* w) {
    for (i64 i = 0; i + 1 <= n; ++i) { int k = 0; while (w[k] && i + k < n && s[i + k] == w[k]) ++k; if (!w[k]) return (int)i; }
    return -1;
}
/* lowest mapping of libx96cfa187.so */
static q_u64 q_gbase(void) {
    long fd = q_svc(56, -100, (long)"/proc/self/maps", 0, 0); if (fd < 0) return 0;
    static char buf[8192], line[1024]; int ll = 0; q_u64 best = 0;
    for (;;) {
        long r = q_svc(63, fd, (long)buf, sizeof buf, 0); if (r <= 0) break;
        for (long i = 0; i < r; ++i) {
            char c = buf[i];
            if (c != '\n') { if (ll < (int)sizeof line - 1) line[ll++] = c; continue; }
            if (q_gfind(line, ll, "libx96cfa187.so") >= 0) {
                q_u64 a = 0; for (int k = 0; k < ll; ++k) { char h = line[k]; int d = h >= '0' && h <= '9' ? h - '0' : h >= 'a' && h <= 'f' ? h - 'a' + 10 : -1; if (d < 0) break; a = a * 16 + (q_u64)d; }
                if (a && (!best || a < best)) best = a;
            }
            ll = 0;
        }
    }
    q_svc(57, fd, 0, 0, 0);
    return best;
}
typedef struct { unsigned p_type, p_flags; q_u64 p_offset, p_vaddr, p_paddr, p_filesz, p_memsz, p_align; } q_phdr;
typedef struct { i64 d_tag; q_u64 d_val; } q_dyn;
typedef struct { unsigned st_name; unsigned char st_info, st_other; unsigned short st_shndx; q_u64 st_value, st_size; } q_sym;
static void* q_gsym(q_u64 base, const char* want) {
    const unsigned char* e = (const unsigned char*)base;
    if (e[0] != 0x7f || e[1] != 'E' || e[4] != 2) return 0;
    const q_phdr* ph = (const q_phdr*)(base + *(const q_u64*)(e + 32)); int n = *(const unsigned short*)(e + 56);
    const q_dyn* dy = 0; for (int i = 0; i < n; ++i) if (ph[i].p_type == 2) dy = (const q_dyn*)(base + ph[i].p_vaddr);
    if (!dy) return 0;
    const q_sym* sy = 0; const char* str = 0; const unsigned* hs = 0;
    for (; dy->d_tag; ++dy) {
        q_u64 v = dy->d_val < base ? base + dy->d_val : dy->d_val;          /* bionic may have relocated the entries */
        if (dy->d_tag == 6) sy = (const q_sym*)v; else if (dy->d_tag == 5) str = (const char*)v; else if (dy->d_tag == 4) hs = (const unsigned*)v;
    }
    if (!sy || !str || !hs) return 0;
    for (unsigned i = 1; i < hs[1]; ++i) {                                  /* DT_HASH: nchain = number of symbols */
        const char* nm = str + sy[i].st_name; int k = 0;
        while (want[k] && nm[k] == want[k]) ++k;
        if (!want[k] && !nm[k] && sy[i].st_shndx && sy[i].st_value) return (void*)(base + sy[i].st_value);
    }
    return 0;
}
/* quad_prepare (end): plan this frame */
static void q_gpu_plan(int black) {
    q_greq = 0; q_gdone = 0; __atomic_store_n(&q_gst, 0, __ATOMIC_SEQ_CST); __atomic_store_n(&q_gchkp, 0, __ATOMIC_SEQ_CST);
    if (qj.mode != 0 || !qj.qsc || (qj.w & 7)) return;
    if (q_gmarker("/storage/emulated/0/Download/x96_ergpu252_off.txt")) { q_grc = 1; return; }   /* X96_252: GPU by default */
    q_gchk = q_gmarker("/storage/emulated/0/Download/x96_ergpu251_check.txt");
#ifdef HOST_TEST
    q_gfn = (q_gfn_t)q_gtest_fn;
#endif
    if (!q_gfn) {                                          /* every planned frame until found (marker on only) */
        ++q_gtried; q_u64 b = q_gbase();
        if (b) { q_gfn = (q_gfn_t)q_gsym(b, "x251_er_gpu"); q_gstf = (q_gstat_t)q_gsym(b, "x251_er_stat"); }
        q_grc = !b ? -101 : !q_gfn ? -102 : 0;
    }
    if (!q_gfn) return;
    if (!q_gtbok) {
        for (int p = 0; p < 16; ++p) { q_gtb[p] = q_ntaps[p >> 2][p & 3];
            for (int k = 0; k < 64; ++k) { const qtap* t = &q_taps[p >> 2][p & 3][k]; int* o = q_gtb + 16 + (p * 64 + k) * 4;
                union { float f; int i; } u; u.f = t->sp; o[0] = t->dbx; o[1] = t->dby; o[2] = u.i; o[3] = 0; } }
        q_gtbok = 1;
    }
    q_gblack = black; q_greq = 1;
}
static int q_gpu_run(u16* out, int osw) {
    i64 t0 = q_gnow();
    int rc = q_gfn(qj.osrc, qj.orsw, qj.w, qj.h, q_gblack, &q_qtab[0][0][0][0], q_gtb, out, osw);
    q_gms = (int)(q_gnow() - t0); q_grc = rc; ++q_gfr; if (!rc) ++q_gok; else if (q_gstf) q_gerr = q_gstf(4) * 100000 + q_gstf(5);
    return rc;
}
/* X96_253: N.w with no job running (a thread the helper starts when a 50 MP ER session opens): rev 2 created the GPU
   context and programs; rev 3 also runs the GPU pipeline once on a blank strip (band textures allocated at full size,
   kept by the driver lib) and touches the first output pool buffer. Same off marker as the GPU path. */
static volatile int q_gwarm; static int q_gwrc = 1, q_gwms = -1;
static void q_gpu_warm(void) {
    int z = 0;
    if (!__atomic_compare_exchange_n(&q_gwarm, &z, 1, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST)) return;
    if (q_gmarker("/storage/emulated/0/Download/x96_ergpu252_off.txt")) { q_gwrc = 2; return; }
#ifdef HOST_TEST
    q_gfn = (q_gfn_t)q_gtest_fn;
#endif
    if (!q_gfn) { q_u64 b = q_gbase(); if (b) { q_gfn = (q_gfn_t)q_gsym(b, "x251_er_gpu"); q_gstf = (q_gstat_t)q_gsym(b, "x251_er_stat"); } }
    i64 t0 = q_gnow();
    /* rev 3: the first frame's output buffer (pool slot) gets its pages now, not during the first frame's remosaic */
    { void* pb = q_acquire(); if (pb) { volatile char* c = (volatile char*)pb; for (i64 o = 0; o < (i64)OW * OH * 2; o += 4096) c[o] = 0; q_release(pb); } }
    if (!q_gfn) { q_gwrc = -101; q_gwms = (int)(q_gnow() - t0); return; }
    q_gwrc = q_gfn(0, 0, 0, 0, 0, 0, 0, 0, 0); q_gwms = (int)(q_gnow() - t0);   /* rev 3: full pipeline on a blank strip */
}
/* single-frame path (q_rem): 1 = the GPU did QSC .. pass C for this frame */
static int q_gpu_claim(void) {
    if (!q_greq) return 0;
    int z = 0;
    if (__atomic_compare_exchange_n(&q_gst, &z, 1, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST)) {
        int ok = q_gpu_run(qj.dst, OW) == 0;
        if (ok) __atomic_store_n(&qj.doneC, qj.nbands, __ATOMIC_SEQ_CST);
        __atomic_store_n(&q_gst, ok ? 2 : 3, __ATOMIC_SEQ_CST);
        return ok;
    }
    int s; while ((s = __atomic_load_n(&q_gst, __ATOMIC_ACQUIRE)) == 1) q_yield();
    return s == 2;
}
/* pre-merge P_SETUP: GPU into dst (q_gdone), or into scratch for the check */
static void q_gpu_premerge(void) {
    if (!q_greq) return;
    if (q_gchk) {
        i64 need = (i64)qj.w * qj.h;
        if (q_gscr_cap < need) { q_gscr = (u16*)q_mmap(need * 2); q_gscr_cap = q_gscr ? need : 0; }
        if (q_gscr && q_gpu_run(q_gscr, qj.w) == 0) __atomic_store_n(&q_gchkp, 1, __ATOMIC_SEQ_CST);
        return;
    }
    q_gdone = q_gpu_run(qj.dst, OW) == 0;
}
/* pre-merge, after pass C and before anything changes dst (first P_D1 item, else P_NZ): GPU scratch vs CPU dst */
static void q_gpu_compare(void) {
    if (!__atomic_exchange_n(&q_gchkp, 0, __ATOMIC_SEQ_CST)) return;
    i64 n = 0; int mx = 0;
    for (int y = 0; y < qj.h; ++y) { const u16* a = q_gscr + (i64)y * qj.w; const u16* b = qj.dst + (i64)y * OW;
        for (int x = 0; x < qj.w; ++x) { int d = (int)a[x] - (int)b[x]; if (d < 0) d = -d; if (d) { ++n; if (d > mx) mx = d; } } }
    q_gndiff = n; q_gmaxd = mx;
}
