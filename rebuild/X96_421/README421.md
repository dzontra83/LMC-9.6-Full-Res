# X96_421 — ZSL follows the viewfinder in the dark (main, tele, 200 mm)

Parent: X96_420 unsigned APK `6b3f3bf3…` (classes5 `f0d90342…`). Output: APK `160d9691…`, classes5 `8960ce26…`
(full hashes in `SHA256SUMS.txt`). Only `classes5.dex` changes: two methods, `balET254` and `balISO254`.

```sh
python3 build421.py XENIUS_X96_420_UNSIGNED.apk XENIUS_X96_421_UNSIGNED.apk
unzip -p XENIUS_X96_421_UNSIGNED.apk classes5.dex > c5.dex && python3 verify421.py c5.dex
```

## Why

420 ZSL (fire150 1396–1456) caps the viewfinder exposure at ISO 3200 and 50 ms, then 209/254 move ISO into a longer
shutter. Above viewfinder ISO 3200 the shot ends up darker than the viewfinder and GCam pushes it digitally.
2026-12-18 21:14, tele: viewfinder 1/15 s ISO 12800 → shot 1/15 s ISO 2398 (2.4 EV under), GCam digital ×3.0, red cast.
Main in the same light: viewfinder ISO 4551 → 1/10 s ISO 1600 (0.9 EV under, no push). The 209 ceilings
(tele 800 / main 1600) assumed an analog limit that the gain probe disproved (main ~91×, tele ≥128×, 256× seen).

## What

Prefix in `balET254` / `balISO254` (they produce the ZSL ET / ISO for fire150 and zsl186). Active only when **all** hold:
ZSL (not HDR+e), camera main (3) / tele (5) / 200 mm (9), no manual shutter, no 378 motion profile (LMC ZSL frames 1–5),
viewfinder ISO > 3200, and the off file is absent.

- shutter cap: main 100 ms, tele and 200 mm 66.7 ms (200 mm follows tele)
- target = min(viewfinder ET, cap) × viewfinder ISO — never brighter than the viewfinder
- only if the target is brighter than what 420 would send: ET' = max(420 ET, min(viewfinder ET, cap)),
  ISO' = target / ET' (never above the viewfinder ISO)
- log: `X96_421 ZSL follows viewfinder: ET=… ISO=… -> ET=… ISO=…`

Everything else (HDR+e, UW, manual, motion profile, viewfinder ISO ≤ 3200) runs the 420 code unchanged. The method's
existing try/catch covers the new code (any exception → old 212 fallback).

| Case (from the logs) | 420 | 421 |
|---|---|---|
| Tele, VF 1/15 s ISO 12800 | 1/15 s ISO 2398 | 1/15 s ISO 12800 |
| 200 mm, VF 1/15 s ISO 12800 | (main rules) | 1/15 s ISO 12800 |
| Main, VF 1/15 s ISO 4551 | 1/10 s ISO 1600 | 1/15 s ISO 4551 |
| Tele, VF 1/12.5 s ISO 12800 | 1/15 s ISO 2398 | 1/15 s ISO 12800 (−0.26 EV vs VF, shutter cap) |

Off switches (empty file in `Download/`, then force-stop): `x96_zslvf421_main_off.txt`, `x96_zslvf421_tele_off.txt`
(tele and 200 mm).

## Host checks (2026-12-18)

Reproducible (two runs, identical APK). Every unchanged method identical to 420 (only the version string differs).
tyck / outsck / dexlayck / refck: 0 problems (249 methods). `verify421.py` interprets the new prefix for the cases
above plus UW, off marker, manual, motion profile and HDR+e (all fall through to 420).

## Test on the phone

Same dark scene, tele ZSL then main ZSL, with and without the off files. Check the `X96_421` line, `SENSOR_RESULT
deliveredISO` (the HAL must really deliver it) and `X96_157 computedGains` (digital should be ~1.0). Colour and noise
at 100 % against the 420 shots.
