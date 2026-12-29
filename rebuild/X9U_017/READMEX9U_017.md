# X9U_017 — X9U_016 with GCam's normal session in the viewfinder (OPPO Find X9 Ultra)

**DB on X9U_016 (27 Dec, evening):** 50 MP photos from all lenses, fast, toast right after the ring. One fault: the viewfinder is grey and flat on 3x and 10x, the photos are fine.
Measured in his screen recording (3x, brown wardrobe): viewfinder = 0.3 x photo + 0.04 in linear light, darkest places 33 of 255 (photo 1), saturation 0.24 (photo 0.60).
The log: same viewfinder settings on all four lenses; 3x ran at ISO 12750, 10x at ISO 16000 (1x 2300). Not our LUT or viewfinder size step.

Two things in the viewfinder were not as DB had them before (his X9U_014 / own settings file):

| What | X9U_016 | now |
|---|---|---|
| Session kind | 32777, OPPO's "Professional" (new in X9U_015, meant for a steadier 10x) | GCam's normal one (0), as up to X9U_014. 32777 again: `x9u_ses32777_on.txt` in Download |
| Noise reduction / edges of the viewfinder (settings file) | 0 / 0 = off, from the X300 Ultra's file | 3 / 1, DB's own values (`tools/xml_port.py`) |

It was the session kind: DB with X9U_016, `x9u_ses32777_015_off.txt` and the old settings file (27 Dec, 18:45): "VF colors are back to normal", steadiness "might have slightly reduced". Neither touches the 50 MP photos (they come from RAW).
The session kind in DB's own file (`opmode_photo_key`, 32943) never did anything: GCam opens its session through `pmz.d` here, LMC's setting is only read in `pmz.g`.

Changed code: classes5 `X96Phone.type` (java/src) and the start line in `acquire.run`. OPPO's two session keys, everything else: as X9U_016.

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build017.py XENIUS_X9U_016_UNSIGNED.apk XENIUS_X9U_017_UNSIGNED.apk apktool.jar
```
Checks here: the whole photo simulation of X9U_016 (`verify016.py`) on the new classes5 all ok, dex checks as X9U_016, built twice the same. The viewfinder's look can only be seen on the phone.

Log: `X9U_016 session of camera 4, kind 0: ...`.
