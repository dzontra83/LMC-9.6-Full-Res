# X96_226 — 225 + faster tele (85 mm) AF in the dark

Owner: "Can we maybe make Tele 85mm lens faster AF in the dark?" → after log 2ff223ea, "Ok do it".
Base is X96_225 (see `../history/X96_225.md`: log level button Light / Full / Off). Native lib identical to 219.

## What the log showed (tele, dark, Full log 2ff223ea)

- ISO 12800, 60–80 ms exposure; viewfinder frames every 120–160 ms (about 7 fps).
- Tap AF 1.15–1.45 s (about 0.45 s before the lens starts to scan).
- Dark mode (X96_136, continuous-video AF on a centre region) refocused in 0.8–1.6 s.

## Changes (vf_gen.py, class X96V — tele only, dark mode only)

Applies only when the physical camera is the tele (`X96CAM` = 5) and the dark viewfinder mode is active (m 1 dark,
m 2 hold). Main, UW and bright scenes are unchanged.

1. **Continuous-picture AF** (mode 4) instead of continuous-video (3) in dark mode. Picture AF scans faster;
   video AF moves slowly on purpose. Hold (m 2) stays AF AUTO; the self-heal check expects the same mode.
   Off: `x96_tele_darkpic226_off.txt`.
2. **12 fps viewfinder floor**: the lower bound of `CONTROL_AE_TARGET_FPS_RANGE` goes to 12 (upper bound stays
   GCam's) — only if GCam's range is [<12, ≥12]. The AE then caps the preview exposure near 83 ms and makes up with
   gain, so AF gets about 12 contrast samples per second instead of 7. GCam's range is saved with the other
   originals (5th slot of `pv`) and `rs` puts it back when dark mode ends. Viewfinder only: still captures use their
   own requests. Off: `x96_tele_darkfps226_off.txt`.

Tap AF itself is GCam's (it releases dark mode, X96_136); it gains from the higher frame rate only.

## Tests

- `tyck.py` / `refck.py classes5_226.dex`: 207 methods, 0 problems (the build script runs both).
- `test_226.py`: 20 checks — tele226 / afx226 with and without the marker; `ov` on tele dark (AF 4, FPS [5,30] →
  [12,30], centre regions), tele hold (AF 1, floor kept), main dark (AF 3, FPS untouched), each off marker, ranges
  already ≥ 12 or with upper < 12 untouched, no range in the request, GCam AF AUTO not overridden; `rs` restores
  AF and FPS and accepts a 4-entry originals array.
- test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200, test_201, test_bento191,
  test_pace199, test_zsl186 pass.

## Build

```
python3 patch226.py vf_gen.py          # from the 225 vf_gen.py (1fa88d9c…) -> 708cda8e…; helper_gen.py unchanged (b713f579…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_226.dex
python3 sysz_run.py build_x96_226.py rebuilt_174.apk XENIUS_X96_226_UNSIGNED.apk
```

classes5_226.dex c4c547ba…, APK 52d2bfdc482b056e06774c3a7159f7d29656b17df67e744c5e1e779c27d5f02b (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
