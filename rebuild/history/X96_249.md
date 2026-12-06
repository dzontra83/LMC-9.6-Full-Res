# X96_249 — local white balance: dim areas measured too (opt-in)

**Device-confirmed 20:51–20:52:** owner prefers `x96_wb247_strong.txt`, `_on` also fine. Strong: lit wall 0.0 / −0.6,
left marble +0.1 / +1.8 (R−G / B−G; was +6.1 / −9.9 and +3.1 / +2.2 without a marker).

Base: X96_248 (`../history/X96_248.md`, all of its description still applies). Owner 20:40–20:42 on 248: strong is best;
a little pink remains on the dim left marble only.

## Why

The left marble sits at luma ~10 (R 16, G 12, B 14 before the shift). 248 measured only pixels with luma ≥ 12, so those
tiles had no own measurement and took the warm wall's correction through the smoothing; the shift was also at half
strength there (ramp 6 → 14). On the phone (20:42:15, strong): wall +0.5 / −1.8 (neutral), left marble +1.4 / +2.5.

## Changes (native only; DEX logic, markers and log line as in 248)

- Measurement floor luma 12 → 6 (`x248_grid`, `native/x242gpu.inc`).
- Grid smoothing σ 1.5 → 1 tile, so the dim area keeps its own correction next to the lit wall.
- Shift ramp in deep shadows 6 → 14 changed to 4 → 10 (`native/x242_nr.glsl`); below luma 4 untouched.
- Offline, native GPU path on 20:40:07 (no marker) at strong (1.0), R−G / B−G: lit wall +7.2 / −9.7 → +0.1 / +0.2,
  left marble +4.7 / +2.2 → +0.6 / +0.1, left edge +3.6 / +3.0 → +0.8 / +0.9; all 192 tiles measured (248: 118).

## Build / tests

- Helper unchanged from 248 (e1e95b1f…, `patch248.py`); `classes5_249.dex` regenerated; tyck / refck 209, 0 problems;
  `test_248` 29, `test_237` 56, `test_241` 15, `test_243` 8, `test_245` 5.
- Native: `test_x242gl.py` 17 pass. Lib `7c7e62c3…`, 0 imports.
- `python3 sysz_run.py build_x96_249.py rebuilt_174.apk XENIUS_X96_249_UNSIGNED.apk`
  → SHA-256 451fc7a9dbd1bd80b33def01745ce8fec3d069bda37059c3a3520b9a937e4105 (unsigned).
