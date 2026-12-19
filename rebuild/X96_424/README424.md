# X96_424 — main 50 MP at dusk: longer shutter instead of high ISO (default on)

Parent: X96_423 unsigned APK `bc08044d…` (classes5 `8886f36f…`). Output: APK `8d7bf6bd…`, classes5 `aeeb7cd8…`
(full hashes in `SHA256SUMS.txt`). Only `classes5.dex` changes, four methods: `balET254`, `balISO254` and the two
Experimental menu handlers `LX96E;->onClick`.

```sh
python3 build424.py XENIUS_X96_423_UNSIGNED.apk XENIUS_X96_424_UNSIGNED.apk
unzip -p XENIUS_X96_424_UNSIGNED.apk classes5.dex > c5.dex && python3 verify424.py c5.dex 423_classes5.dex
```

## Why

2026-12-19 08:27, dawn, main GR1: GCam planned 26.6 ms ISO 738 per frame; 283 made it 33.3 ms ISO 589 (283's
shutter cap is the 30 fps frame time). At ISO ~600 the 50 MP quad frames smeared fine texture (wet-roof reflection,
fence grain). RawR in the same minute: 1/19 s ISO 198. The same shot in daylight (09:01, ISO 50) is clean, and 393
takes the same ISO decisions, so this is a low-light limit of the 30 fps cap, not a regression. The main has OIS.

## What

In the 283 block (balET254 @408, balISO254 @323), just before the shutter cap is applied, for the **main (X96ID 3)
only**, ZSL, no manual shutter (283's own gates) and `x96_main424_off.txt` absent:

- if TET / 33.3 ms > ISO 400 (TET = ET × ISO from 212 / 209): cap = min(TET / 400, 66.7 ms)
- 283 then works as before: ET' = min(TET / 50, cap), ISO' = TET / ET'

Same ET × ISO, so the same brightness. ISO lands at 400 until the shutter reaches 1/15 s, then rises. Nothing changes
below ISO 400 at 1/30 s, nor for UW, tele, 200 mm, HDR+e, manual, or when 209 already gave a longer shutter.
Log (balET254 only): `X96_424 main 50 MP ZSL above ISO 400 at 1/30 s: shutter up to 1/15 s, ISO down to 400 …`,
followed by the usual `X96_283 … -> ET=… ISO=…`.

| Case (ZSL ET / ISO from GCam) | 423 | 424 |
|---|---|---|
| 08:27 dawn: 26.6 ms ISO 738 | 1/30 s ISO 589 | 1/20 s ISO 400 |
| 30 ms ISO 1500 | 1/30 s ISO 1350 | 1/15 s ISO 674 |
| 30 ms ISO 472 (viewfinder policy) | 1/30 s ISO 424 | 1/28 s ISO 400 |
| 20 ms ISO 633 (→ ISO 379 at 1/30 s) | 1/30 s ISO 379 | same |
| daylight, 100 ms already from 209, UW, tele, HDR+e, manual, off switch | — | same as 423 |

## Off switch

Experimental menu, new 5th checkbox **"Main 50 MP dusk: no long shutter (424 off)"**: checked = off (marker
`x96_main424_off.txt`; an empty Download file of that name also works). Done restarts the camera, as for the others.

## Host checks (2026-12-19)

Reproducible (two runs, identical APK). Every other method identical to 423. tyck / outsck / dexlayck / refck:
0 problems (249 methods). `verify424.py` interprets both methods for 12 cases (and runs the 423 dex side by side: every
case without the 424 log gives exactly the 423 result) and checks the 5-item Experimental menu.

## Test on the phone

Dusk / dawn main GR1 next to RawR: look for `X96_424` and `X96_283 … -> ET=4…/6…`, `SENSOR_RESULT delivered` equal to
requested, and compare the 100 % crops. Watch for motion blur in handheld shots at 1/15 s and the burst time (17 frames
at 1/15 s ≈ 1.1 s of capture).
