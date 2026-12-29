# X96_502 — X96_501 without GCam's own vignette; brighter shadows in daylight as a choice

**Vignette (on by default now, off file `x96_corner502_off.txt`: as before).** GCam darkens the corners itself in little light, to hide their noise: brightness x 1 - (1 - s) r^2.9 (r = 1 in the corner), s = 1 from log scene brightness 0 (about 170 lux) up, 0.83 at -2, 0.67 at -4, 0.4 to 0.7 at -7. Read from and run in its own code (0x33ebc2c, 0x54b483c, 0x5e4bf4c). The owner's 35 mm photo of 24 Dec, 19:50 (-3.9), against RawR's of the same minute, our tone curve taken out:

| r | .55 | .65 | .75 | .85 | .95 |
|---|---|---|---|---|---|
| darker than RawR (stops) | 0.10 | 0.17 | 0.28 | 0.36 | 0.65 |
| GCam's formula | 0.09 | 0.14 | 0.23 | 0.33 | 0.49 |

Now `ShotParams.extra_finish_vignetting_enabled` = false for every photo of a rear lens, 50 MP and DCG. 166 of 203 of his sample photos were dark enough for it. Daylight: nothing changes, s = 1 there.

**Shadows and middle tones (only with the file `x96_shade502_on.txt` in Download).** As in X9U_019: GCam plans its long exposure 20 of 255 brighter (130 -> 150) by its own `long_ae_brightness_bias`. In 11 of his 19 daylight photos the plans for highlights and shadows were the same (HDR ratio 1.0), and under 1.2 GCam leaves its local tone mapping out. Full in daylight, nothing from about 500 to 800 lux down; 50 MP only; not with a shutter set by hand. Off by default: his daylight look is approved.

classes5 only (X96Corner502, new; two calls in acquire.apply; start line).

```sh
sh java/build.sh d8.jar apktool.jar
python3 build502.py XENIUS_X96_501_UNSIGNED.apk XENIUS_X96_502_UNSIGNED.apk apktool.jar
```
Checks: `verify502.py` (all lenses, both modes: photos frame for frame as 501; the switch every time, front camera left alone; shadows only with the file, by light; off file), `test/gcam502.py` (GCam's own library: where the two values land, strength and shape of the vignette, the brightness target), dex checks as 501, built twice the same.
