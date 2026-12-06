# X96_248 — local white balance towards neutral (opt-in)

Base: X96_247 (`../history/X96_247.md`). Owner 20:07–20:12 ("neither is good"): with 247's global shift the lit marble
went neutral, but the near-black cabinet and ceiling and the dim left marble went blue-purple.

## Why 247 failed

- One gain for the whole photo. The near-black areas were already neutral (GCam's tone curve + 215's deep-shadow
  chroma NR), so the blue gain made them blue. The left marble is lit by a second, cooler light and is magenta there
  (R 16, G 12, B 14), not orange; the orange wall's gains pushed it purple.
- 247 measured (B−Y)/Y and (R−Y)/Y; a magenta cast (R and B both above G) hardly shows in those.

## What 248 does (`x248_grid` in `native/x242gpu.inc`, `wbg` / `wbc` in `native/x242_nr.glsl`)

- Measures the cast per tile (512 px, bigger if the frame needs more than 32 × 32 tiles): median ln(B/G) and ln(R/G)
  over every 4th pixel with luma 12–200 and |ln| < 0.9; a tile counts with ≥ 5 % of its samples. Grid smoothed with a
  normalised Gaussian (σ 1.5 tiles), empty tiles filled from their neighbours (else the weighted global mean). Off when
  under 5 % of the frame is measurable.
- Uploaded as an RG16F texture, read bilinearly per pixel (tile centres at (i + 0.5)·T), gains exp(−k·cast) on R and B,
  luma restored, gamut kept by desaturation. No shift below luma 6 (ramp to 14) or in highlights (fade 200 → 250).
- Offline on 20:07:53 (247 shot without marker), dark-area R−G / B−G:

| area | off | on (0.7) | strong (1.0) |
|---|---|---|---|
| lit marble wall | +6.6 / −10.2 | +2.1 / −4.9 | +0.5 / −1.7 |
| left marble (second light) | +4.2 / +1.7 | +1.8 / +1.7 | +1.0 / +1.8 |
| ceiling | +0.9 / −1.1 | +0.5 / −0.3 | +0.3 / +0.2 |
| near-black (luma < 8) | +0.16 / +0.24 | same | +0.18 / +0.41 |

| marker (names kept from 247) | shift k |
|---|---|
| `x96_wb247_on.txt` | 0.7 |
| `x96_wb247_strong.txt` | 1.0 |

Log: `X96_242 GPU_NR … | X96_248 local WB shift x100, global cast ln(B/G) ln(R/G) x1000, share x1000, tiles: … 100 -431 214 451 126`.

## Build / tests

- `python3 patch248.py` on the 247 helper (333f1db6…) → e1e95b1f1867…; tyck / refck 209, 0 problems; `test_248` 29,
  `test_237` 56, `test_241` 15, `test_243` 8, `test_245` 5 (`test_242` / `test_244` expect the older log length).
- Native: `test_x242gl.py` 17 (adds: warm half and magenta half each to grey, near-black untouched, luma kept; an
  all-dark frame left alone), `test_c245` passes. Lib `7018ac8d…`, 0 imports.
- `python3 sysz_run.py build_x96_248.py rebuilt_174.apk XENIUS_X96_248_UNSIGNED.apk`
  → SHA-256 887f11ebef777221fcf98f104f09f90da20a7f0ed13df96651781f290b5781da (unsigned).
