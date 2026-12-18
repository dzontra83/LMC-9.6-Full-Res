# X96_266 — stock noise profile in the log

Base: X96_265 (`../history/X96_265.md`). This build is for the owner's noise series (2026-12-07). The noise hook
scales the camera's own noise profile (ZSL S×0.38 / O×0.22, HDR+e ×0.5 / ×0.5, stock in dark ZSL), but the original
values were never logged, so the measured noise couldn't be compared with what GCam is told.

## Change (`patch266.py`)

Once per shot, where the noise model is applied, the log gets:

    X96_266 stock noise profile requestedISO=<ISO> (S, O per CFA channel, normalized to white - black): [Pair{S O}, …]

This covers every ZSL / HDR+e branch and the X96_211 dark-ZSL stock branch. Nothing else changes.

## First measurement (owner's series 2026-12-07 21:40, main, quad RAW16, `tools/analysis/noise/iso_series_fit.py`)

The fit is variance (10-bit DN²) = S × (signal − 64) + O. It uses the same-colour, same-position second difference,
with a robust (MAD) estimate per brightness bin; the signal reached about 200 DN.

| ISO | 50 | 100 | 200 | 400 | 800 | 1600 |
|---|---|---|---|---|---|---|
| S | 0.12 | 0.12 | 0.23 | 0.44 | 0.93 | 1.84 |
| O | 0.5 | 0.6 | 2.1 | 2.7 | 4.2 | 13.3 |

- S ≈ 1.15·10⁻³ × ISO, and O ≈ 4.6·10⁻⁶ × ISO² + 1.4.
- ISO 50 has the same noise as ISO 100: the sensor's lowest real gain is ISO 100.
- 3200 was cut to 1600 by the main ISO ceiling (209).

## For the next series

Put both markers in Download, then force stop:
- `x96_zslslow254_off.txt` stops the ISO-for-shutter swap (it set ISO 50).
- `x96_iso_cap209_off.txt` stops the 1600 ceiling.

Then shoot ISO 100–3200 (GCam's manual maximum), with `x96_rawdump214_on.txt`. Include a brighter patch in the
scene. Remove the two markers afterwards.

## Build

```
python3 patch266.py helper_gen.py      # expects the X96_265 helper_gen.py (fb34c86009f3) -> 992e7793a201
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_266.dex    # 477e2842ddd4
python3 sysz_run.py build_x96_266.py rebuilt_174.apk XENIUS_X96_266_UNSIGNED.apk   # e8302ccede0f…
```
