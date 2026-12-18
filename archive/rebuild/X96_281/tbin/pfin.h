/* X96_253: the per-shot single-thread work of the single-frame ER path, spread over the N.w worker threads.
   GPL-3.0 (libtbin by Ed / RawR, LICENSE-RAWR). Output identical to the single-thread code (host test:
   tools/er_gpu/host_pfin.c).
   - phase S (q_rem, before QSC): the auto-QSC statistics (q_aq_rows per region row, 24 items; q_aq_final once).
     Was ~100-150 ms in N.q on one thread.
   - after the remosaic (+ light denoise), in quad_work: green equilibration (q_geq_rows per region row, final once,
     q_geq_apply per 32 cell rows), then once: the burst noise statistics (nz_measure, 3 ms) and the log text; the
     black-level fix: tile sums per tile row, decide once, step counts per 64 rows, start states once, dither per 64
     rows. Was ~80-150 ms in N.f / tbin_finish on one thread.
   Only for the single-frame path of mode 0 (per-frame ER, GCam merges) without the P246 last-frame merge running and
   with WB_R / WB_B = 1 (N.f's warm bias would otherwise sit between geq and the noise statistics). Off with
   Download/x96_pfin253_off.txt (native faccessat in quad_start). */
#ifndef WB_R
#define WB_R 1.f
#endif
#ifndef WB_B
#define WB_B 1.f
#endif
static struct {
    volatile int on, did;                                  /* on: this frame; did: N.f / tbin_finish skip their part */
    volatile int g1n, g1d, gf, gap, g2n, g2d, b1n, b1d, bf, bok, b2n, b2d, b2f, b3n;
    int ng2, nb2;
    int cnt[OH]; unsigned st[OH];
} pf;
#ifdef HOST_TEST
int pf_test_off;                                           /* host tests: the off marker */
#endif
static int pf_marker_off(void) {
#ifdef HOST_TEST
    return pf_test_off;
#else
    return q_svc(48, -100, (long)"/storage/emulated/0/Download/x96_pfin253_off.txt", 0, 0) == 0;
#endif
}
/* quad_start, after quad_prepare / pm_start / mg_frame */
static void pf_plan(void) {
    pf.did = 0;
    pf.g1n = pf.g1d = pf.gf = pf.gap = pf.g2n = pf.g2d = pf.b1n = pf.b1d = pf.bf = pf.bok = pf.b2n = pf.b2d = pf.b2f = pf.b3n = 0;
    pf.on = qj.mode == 0 && !pm.job && !mg.active && Q_GEQ && BLFIX && WB_R == 1.f && WB_B == 1.f && !pf_marker_off();
    pf.ng2 = ((qj.h >> 1) + 31) / 32; pf.nb2 = (OH + 63) / 64; bl_setup();
    if (pf.on) q_geq_clear();                          /* the region sums start from zero every frame */
}
static void pf_once(volatile int* f, void (*fn)(void)) {
    int z = 0;
    if (__atomic_compare_exchange_n(f, &z, 1, 0, __ATOMIC_SEQ_CST, __ATOMIC_SEQ_CST)) { fn(); __atomic_store_n(f, 2, __ATOMIC_SEQ_CST); }
    q_wait(f, 2);
}
static void pf_geq_fin(void) { pf.gap = q_geq_final(); }
static void pf_bl_fin(void) {
    u16* d = qj.dst;
    nz_measure(d, qj.w, qj.h);
    if (mg_txt[0]) { char* o = nz_txt; while (*o) ++o; nz_puts(&o, " | "); for (const char* m = mg_txt; *m && o < nz_txt + sizeof(nz_txt) - 1; ) *o++ = *m++; *o = 0; mg_txt[0] = 0; }
    pf.bok = bl_decide();
}
static void pf_bl_starts(void) {
    unsigned s = 0x9e3779b9u;
    for (int y = 0; y < OH; ++y) { pf.st[y] = s; s = q_lcg_jump(s, pf.cnt[y]); }
}
static void pf_work(void) {
    int nb = qj.nbands, b; u16* d = qj.dst;
    if (qj.dnc > 0 || qj.dnl > 0) q_wait(&q_doneD4, nb); else q_wait(&qj.doneC, nb);
    /* green equilibration */
    while ((b = __atomic_fetch_add(&pf.g1n, 1, __ATOMIC_SEQ_CST)) < QG_GY) { q_geq_rows(b); __atomic_fetch_add(&pf.g1d, 1, __ATOMIC_SEQ_CST); }
    q_wait(&pf.g1d, QG_GY);
    pf_once(&pf.gf, pf_geq_fin);
    if (pf.gap) {
        while ((b = __atomic_fetch_add(&pf.g2n, 1, __ATOMIC_SEQ_CST)) < pf.ng2) { q_geq_apply(b * 32, b * 32 + 32); __atomic_fetch_add(&pf.g2d, 1, __ATOMIC_SEQ_CST); }
        q_wait(&pf.g2d, pf.ng2);
    }
    /* noise statistics + black-level fix */
    while ((b = __atomic_fetch_add(&pf.b1n, 1, __ATOMIC_SEQ_CST)) < bl_gy) { bl_sums(d, b); __atomic_fetch_add(&pf.b1d, 1, __ATOMIC_SEQ_CST); }
    q_wait(&pf.b1d, bl_gy);
    pf_once(&pf.bf, pf_bl_fin);
    if (pf.bok) {
        while ((b = __atomic_fetch_add(&pf.b2n, 1, __ATOMIC_SEQ_CST)) < pf.nb2) {
            for (int y = b * 64; y < b * 64 + 64 && y < OH; ++y) pf.cnt[y] = bl_count_row(d, y);
            __atomic_fetch_add(&pf.b2d, 1, __ATOMIC_SEQ_CST);
        }
        q_wait(&pf.b2d, pf.nb2);
        pf_once(&pf.b2f, pf_bl_starts);
        while ((b = __atomic_fetch_add(&pf.b3n, 1, __ATOMIC_SEQ_CST)) < pf.nb2)
            for (int y = b * 64; y < b * 64 + 64 && y < OH; ++y) { unsigned r = pf.st[y]; bl_dither_row(d, y, &r); }
    }
    pf.did = 1;
}
static void pf_maybe(void) { if (pf.on) pf_work(); }
