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

## Step 2: bands + phone build (X96_251, 2026-12-06; default since X96_252 after the owner's device test)

- `../../rebuild/X96_274/native/x251_er.glsl`: the same four passes in row bands with halos (source / corrected rows
  ±16, green ±10, moment block rows ±4), output packed 8 pixels per rgba32ui texel and read back straight into the
  frame. `er_band.py` runs it with the phone driver's band plan, compiled as `#version 310 es` + OES_gpu_shader5 (the
  phone's context when 3.2 is not offered): bands of 512, 388 (odd) and 768 rows on three dumps, **0 pixels differ**.
- `../../rebuild/X96_274/native/x251er.inc` + `test_x251.py`: the native driver in libx96cfa187 (own EGL context), 9
  checks (bit-exact on two dumps, padding untouched, caller's context restored, bad geometry refused).
- `host_tbin_gpu.c`: the rebuilt libtbin (`../../rebuild/X96_274/tbin`, HOST_TEST) calling the driver, 4 worker threads:
  single-frame and pre-merge paths, denoise off / on, GPU off / on / check mode — **6/6 identical to the CPU** (X96_253
  rev 4: + warm-up and the pool give-back check).

      cc -O2 -I../../rebuild/X96_274/tbin -o /tmp/host_tbin_gpu host_tbin_gpu.c -ldl -lpthread -lm
      EGL_PLATFORM=surfaceless /tmp/host_tbin_gpu RAW16_a RAW16_b        # needs /tmp/libx251host.so (test_x251.py)

- The phone libtbin `e7bf3aa2…` = X96_136 `a19f977c…` + a hand NEON patch of `bl_fix` in `N.f` (per-row u32 tile sums,
  vectorised dither with 4-lane LCG jump constants) with identical output. X96_251 rebuilds libtbin from the X96_136
  sources with that speed-up written in C (dither checked identical to the scalar loop on 4 pedestal cases).

Still on the CPU: the auto-QSC statistics, light denoise (`q_dn1..4`), green equilibration (`q_geq`) and the merge.

## X96_253: per-shot passes on the worker threads

The owner's logs showed the GPU remosaic tie with the 8-thread CPU one (~175 ms a frame); a third to a half of each ER
frame was single-thread work around it (auto-QSC statistics, green equilibration, black-level fix). X96_253 spreads it
over the workers. `host_pfin.c` builds the X96_252 sources (single thread) and the X96_253 sources and compares final
frame + log text: 16 / 16 frames identical over threads 1 / 3 / 4 / 8, denoise off / on, GPU off / on.
