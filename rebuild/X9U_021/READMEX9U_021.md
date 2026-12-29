# X9U_021 — X9U_020 + right colours and darker blacks on the 10x (OPPO Find X9 Ultra)

DB on 020 (28 Dec, 13:28, same scene with ARK, the phone's camera and MSL): 10x "hugely improved"; colours should match ARK.

What 020 did on the phone: merge factor of the 10x 0.992 (019: 0.55), no grid left, detail above ARK's, 0.7 to 0.9 of MSL's.

| What | Found | Now | Off file (Download) |
|---|---|---|---|
| Colour | white balance as ARK, the matrix not. In the session of kind 32777 (016, 019, 020) the camera hands out a flatter colour matrix than in a normal one: 10x 0.72 of the strength by day, 0.85 at night; 14 mm 0.86 / 0.77, 1x 0.88 / 0.86, 3x 0.90 / 0.94. 018 (normal session) had ARK's matrix to the last digit | the camera's matrix times a fixed correction per lens, day to night by the light (`X96Phone.colour`, called in `tbt.k`, classes2). Only the 10x; all lenses with `x9u_color021_all.txt` | `x9u_color021_off.txt` |
| Blacks | darkest places 47 of 255, ARK 39, phone 36, MSL 35, the middle alike | points 1 to 6 of the tone curve times 0.74 to 0.98 (`X96Phone.curve`, called in `RamPatcher.setToneCurve`, classes4) | `x9u_tone021_off.txt` |

On DB's photo, computed here: colour distance to ARK 2.7 -> 1.5 (Lab), strength of the colours 0.71 -> 0.97, darkest places as ARK. Settings file stays v3.

Not in the settings file, because LMC can't: points 2 to 5 of a lens' own tone curve are never read, their names (`pref_tonecurve_point_2` ...) end like those of a lens, so every lens gets the main lens' points there.

Not proven here: lamps at night on the 10x (no pair of photos with both sessions).

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build021.py XENIUS_X9U_020_UNSIGNED.apk XENIUS_X9U_021_UNSIGNED.apk apktool.jar
```
Checks: `verify021.py` (photos frame for frame as 020, matrices of DB's photos by day and at night, LMC's own step on its smali gives the matrix in 020's report to the last digit, tone curve, every off file), dex checks as 020, built twice the same.
