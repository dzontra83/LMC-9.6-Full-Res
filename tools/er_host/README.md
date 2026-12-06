# Host run of ER's CPU remosaic (baseline for a GPU version)

`host_er.c` (own driver) includes libtbin's `tbin.c` (with `quad.c`, the C port of RawR's CfaRemosaic Detail by Ed,
GPL-3.0, see `rebuild/X96_244/LICENSE-RAWR`). The sources were removed in the 93f7911 cleanup; fetch them first:

    for f in tbin.c quad.c merge.c natural.c defringe.h lin_kern.h pm_hl.h qsc_uw.h rgbfix.h; do
      git show 93f7911^:rebuild/X96_136/native/$f > $f; done
    cc -O2 -o host_er host_er.c -lm
    ./host_er X96RAW_..._8192x6144_rs16384_q1_m3.raw16 out_bayer.u16 [denoise bits]

Output: 8160 × 6128 RGGB uint16 (black 64). X96_136 is the last committed libtbin; the APK's (`e7bf3aa2…`) differs from it only inside `N.f` (finish step, 586 bytes);
the remosaic code is byte-identical (see ../er_gpu/README.md).
