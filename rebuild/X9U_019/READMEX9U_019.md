# X9U_019 — X9U_018 + session of 016, brighter shadows in daylight, still lens on 3x / 10x, no fine lines (OPPO Find X9 Ultra)

DB on 018 (28 Dec, daylight, four pairs with MSL): too dark, trees black. The owner: MSL clearer on 3x and 10x, a pattern in our ultrawide; 3x / 10x stood steadier in 016, "just revert the VF to 016".

| What | Found | Now | Off file (Download) |
|---|---|---|---|
| Session | 016 ran OPPO's kind 32777, 017 / 018 GCam's 0 | 32777 again. The viewfinder of 3x / 10x is grey in the dark with it (DB, 27 Dec) | `x9u_ses019_off.txt` |
| Shadows | GCam's reports: predicted brightness 115 to 132, MSL 147 to 153; long / short 0.85 to 1.15, MSL 1.26 to 1.69. Under 1.2 GCam drops its local tone mapping, from 1.5 it is there in full | in daylight GCam's own `long_ae_brightness_bias` = 20 of 255 (0x5c of AeShotParams); fades out from about 2000 to 1000 lux | `x9u_shade019_off.txt` |
| 3x / 10x focus | our tele rule (160) sent the burst with another kind of continuous focus (4 to 3): the lens started to search again in 5 of 6 bursts of DB's log, once 0.004 to 0.066 dioptres | AUTO without a trigger: the lens stays where the viewfinder left it | `x9u_focus019_off.txt` |
| Fine lines | every second row / column up to 1.5 % brighter towards the edges (four pixels under one micro lens), 14 mm most, 230 mm columns | measured in every 50 MP picture and taken out, last step (`native/lines019.c`, two threads) | `x9u_lines019_off.txt` |

Settings file v3 (not in the repo): since 016 the OPPO ran the X300 Ultra's tone curve (0.125 -> 0.047, 1 -> 0.89), DB's own before that is 0.085 and 1.0. In DB's four photos his curve is worth 0.35 to 0.4 EV in the middle. v3 = v2 with DB's curve.

Not proven: that the soft 10x photo of 28 Dec (11 m focus distance, MSL 14.8 m on the same house) comes from the lens; that day has no log. GCam's extra vignette does not act in daylight (log scene brightness over 0), left alone.

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build019.py XENIUS_X9U_018_UNSIGNED.apk XENIUS_X9U_019_UNSIGNED.apk apktool.jar
```
Checks: `verify019.py` (all lenses, both modes, frame for frame as 018 but for the focus; brightness rule; session; every off file), `test/native019.py` (ARM code = plain C, known lines go, a real fence stays), `test/san019.c` clean, DB's 12 photos, dex checks as 018, built twice the same.
