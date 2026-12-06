# ER remosaic on the GPU — step 1 (offline, bit-exact)

`er_gpu.glsl` is a GLES 3.2 compute port of libtbin's `quad.c` mode 0 (main camera 50 MP quad CFA → Bayer RGGB):

| pass | what | CPU source |
|---|---|---|
| 1 QSC | (v − black) × per-shot inverse gain, 16.16 fixed point, bilinear over 32 × 24 regions per colour / sub-pixel | `q_qscrow` |
| 2 A | green at R/B quad blocks: directional cubic (Hermite) per axis, blended by inverse gradient; border groups via `green_at` | `q_a_group`, `q_green_at` |
| 3 M | per R/B block: mean green, mean sample, green variance, green/sample covariance | `q_passM` |
| 4 C | R/B at foreign sites from a colour line fitted to the wanted colour's blocks within 7 px (Gaussian distance, quartic green similarity, slope regularised to 1) | `q_passC`, `q_c_px` |

`quad.c` is the C port of RawR's CfaRemosaic Detail by Ed (GPL-3.0, `LICENSE-RAWR`); this GLSL is a port of that port,
GPL-3.0 too. The per-shot auto-QSC table (statistics) stays on the CPU and is uploaded (3 × 4 × 24 × 32 floats).
`precise` (GLES 3.2) keeps the arithmetic in the C order, so results are compared exactly.

## Check (2026-12-06)

    cc -O2 -shared -fPIC -I<X96_136 native sources> -o /tmp/er_ref.so er_ref.c -lm    # sources: see ../er_host/README.md
    python3 er_gpu.py X96RAW_*.raw16

`er_ref.c` runs the CPU code (QSC + A + M + C, single thread) and returns each stage. On Mesa llvmpipe, six owner RAW
dumps (the four RAW-tuning scenes + two from z3): **QSC, green plane and Bayer output identical to the CPU on every
pixel** (max difference 0, borders included). llvmpipe timings mean nothing (CPU emulation); the CPU reference takes
2.8–3.8 s single-thread on the host.

## Not done yet (next steps)

- Light denoise (`q_dn1..4`, only with the denoise bits), green equilibration (`q_geq`, CPU 30 ms) and the merge stay
  on the CPU.
- Phone memory: planes are full-frame r32ui (200 MB each) + moments rgba32f (100 MB) here. On the phone: bands with
  halos (A needs ±5 rows of the corrected source, C ±9 rows of moments / green), or packed planes.
- Integration: the phone runs libtbin `e7bf3aa2…`, newer than any committed source (X96_136). The GPU path has to sit
  in front of that library's later steps without replacing it (or its newer source has to be recovered first).
