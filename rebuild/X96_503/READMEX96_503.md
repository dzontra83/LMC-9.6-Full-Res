# X96_503 — X96_502 with the brighter shadows in daylight on by default

Asked for by the owner on 28 Dec. 502 had them behind the file `x96_shade502_on.txt`; now they are on, and `x96_shade503_off.txt` in Download brings the look of 502 without its file back (restart the app after adding or removing it). The old on file has no meaning any more and can stay or go.

What it does, unchanged from 502: GCam plans its long exposure 20 of 255 brighter (130 -> 150) by its own `long_ae_brightness_bias`; the highlights keep their plan. Full in daylight, nothing from about 500 to 800 lux down (by lens); all four rear lenses; 50 MP only; not with a shutter set by hand. GCam's own vignette stays off as in 502 (`x96_corner502_off.txt`).

classes5 only: `X96Corner502.plan` and the start line.

```sh
sh java/build.sh d8.jar apktool.jar
python3 build503.py XENIUS_X96_502_UNSIGNED.apk XENIUS_X96_503_UNSIGNED.apk apktool.jar
```
Checks: `verify503.py` (all lenses, both modes: photos frame for frame as 502; shadows by light exactly as 502 planned them with its file; off file; old on file), `../X96_502/test/gcam502.py` (GCam's own library), dex checks as 502, built twice the same.
