# X96_247 — white balance towards neutral (opt-in)

Base: X96_246 (`../history/X96_246.md`). Owner 19:47 / 19:52: with 246's dark-only pull the lit marble still looks
orange and the backsplash pink ("still same"); chose option 1, a white-balance shift for the whole photo.

## What it does (GPU compose pass, `native/x242_nr.glsl` `wbc`; measurement `x247_cast` in `x242gpu.inc`)

- Measures the scene's cast on the CPU: median (B−Y)/Y and (R−Y)/Y of every 4th pixel with luma 15–120 and
  |(B−Y)/Y|, |(R−Y)/Y| < 0.7 (the large near-neutral surfaces; strongly coloured objects left out; skipped below
  5 % of the samples). 19:44:03: −0.432 / +0.221. (213's bright white point, −0.187 / +0.118, under-corrects the
  dark walls: GCam's tone curve already whitens highlights.)
- Per-channel gains (1 / (1 + cast))^k on R and B, luma restored, gamut kept by desaturating instead of clipping;
  highlights keep GCam's balance (shift fades from luma 200 to 250). Applies to the whole image like a WB setting, so
  coloured objects shift too (by the same small amount).
- Offline on 19:44:03 (no pull): dark-area R−G / B−G +7.7 / −12.3 → +4.3 / −6.8 (k 0.5), +2.3 / −2.5 (k 0.8);
  marble reads white at 0.5, neutral-cool at 0.8.

| marker | shift k |
|---|---|
| `x96_wb247_on.txt` | 0.5 |
| `x96_wb247_strong.txt` | 0.8 |

Runs in the GPU night-denoise pass; with a marker that pass also runs at low ISO (luma / chroma NR stay off there),
about 1 s per shot. `x96_gpunr242_off.txt` disables it. 244's dark-only pull markers still work and combine.
Log: `X96_242 GPU_NR … | X96_247 WB shift x100, cast (B-Y)/Y (R-Y)/Y x1000, share x1000: … 50 -432 221 460`.

## Build / tests

- `python3 patch247.py` on the 245/246 helper (57d43cde…) → 333f1db6fac9…; tyck / refck 209, 0 problems;
  `test_247` 29 (flags per marker, ISO 210 runs the GPU for WB alone), `test_237` 56, `test_241` 15, `test_243` 8,
  `test_245` 5.
- Native: `test_x242gl.py` 15 (warm wall → neutral half way, green object stays green, luma kept, highlights kept),
  `test_c212/213/215/245` pass. Lib `5378776c…`, 0 imports.
- `python3 sysz_run.py build_x96_247.py rebuilt_174.apk XENIUS_X96_247_UNSIGNED.apk`
  → SHA-256 ba894ad3c2916f2c583a234d412603f42c780cb48201cfcf40d72996f64b8304 (unsigned).
