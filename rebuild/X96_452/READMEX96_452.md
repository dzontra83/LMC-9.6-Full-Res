# X96_452 — X300 Ultra: tele night shutter up to 1/8 s

Parent **X96_451**. One change, in the X96_421b tele / 200 mm ZSL code (`balET254` / `balISO254`):

| | 451 | 452 |
|---|---|---|
| 50 MP tele ZSL above viewfinder ISO 3200 | ISO 3200 (HAL ceiling), shutter up to **1/15 s** | ISO 3200, shutter up to **1/8 s** |

Why: 2026-12-22 22:44 lamp scene vs Ray on the same 85 mm f/2.67 lens. GCam asked 1/15 s ISO 5100, the 50 MP stream
stops at ISO 3200, so 451 shot 1/15 s ISO 3200; Ray shot 1/15 s ISO 6400 → Ray about 1 EV brighter (the "mood").
The DNG showed black levels are correct; the warm shadows are the scene's light, not a cast.

Unchanged rules: never brighter than the viewfinder exposure (`min(VET, cap) × VISO`), never darker than 420, ISO never
above 3200, manual shutter and the 378 motion profile skip it. Log line stays `X96_421b … -> ET=… ISO=3200`.

Off (back to 1/15 s): `x96_tele452_off.txt`. Possible cost: hand-shake blur at 1/8 s on 85 mm (OIS on).

```sh
python3 build452.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X96_452_UNSIGNED.apk
```
classes5 `133ab5d2…0ed0`, APK **`9975e4ef…8e06`**. Checkers: no new problems vs 451 (tyck's 3 crg212 notes are 451's).
