# X96_264 — spare frames released early; obsolete code and markers removed

Base: X96_263 (`../history/X96_263.md`). Owner 19:10: "do 1 and 3; I deleted all the txt from Download; clean up obsolete
things in the code". Log z33 (263): first shots right after a dirty install failed (2.8 GB free), then fine.

## 1. Spare frames (`spare264`)

- An HDR+e burst captures GCam's plan + 3 spares (157 TRIM) and paced replacements. Unused ones stayed in memory
  (96 MB each) until the next shot's reset.
- z33: GCam took exactly its plan in every HDR+e shot (20 / 20, 12 / 12, 8 / 8). ZSL plans say 2 but GCam takes 17
  (its ZSL buffer size), so ZSL is left alone.
- Now: after each frame GCam takes from the current burst, `spare264` counts; when it has all X96PSZ planned frames,
  the queued unused frames and the unmatched ones are closed and paced captures stop. Log `X96_264 SPARE ...`.
  Off: `x96_spare264_off.txt`.

## 2. Clean-up

- Removed methods: warm257 (257 warm-up), wait260, alive262 / hold262 / live262 / wait262, dump262 / prev262, the
  fiL262 wrapper (fi is the locked fire150 again). 229 -> 221 helper methods.
- Retired markers (all 'retire?' rows of MARKERS.md): the check is gone, the default path stays, and branches only those
  markers reached are deleted (16 / 12 legacy PACE bases, the 1.5x bracket ratio, the 0.85 ZSL ISO reduction, the
  legacy 0.40 / 0.25 ZSL noise table, the ER / SR x0.6 exposure, the clamp probe, ...). No retired marker name is left
  in the DEX (checked by test_264).
- MARKERS.md lists only markers that are still read.

## Tests

- `test_264.py` (15): spare264 (release at the plan count, once, not for ZSL / other generations / off marker / no
  plan), next150 / clear150 wiring, frame cut, removed methods gone, no retired marker string left.
- Retired-marker cases dropped from test_200 / test_201 / test_222 / test_pace199 / test_meter187 / test_261; test_257 /
  test_260 / test_262 / test_263 deleted. All other tests give the same result as on the 263 DEX.
- `tyck.py` / `refck.py`: 221 methods, 0 problems. Native libs unchanged.

## Build

```
python3 patch264.py helper_gen.py      # expects the X96_263 helper_gen.py (8b92aad71518) -> a0f6f53cfb79
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_264.dex    # 49b6f5fb1aa3
python3 sysz_run.py build_x96_264.py rebuilt_174.apk XENIUS_X96_264_UNSIGNED.apk
```
