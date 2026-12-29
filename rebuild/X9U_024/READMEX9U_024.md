# X9U_024 — X9U_023 + no 50 MP frame under ISO 100 (OPPO Find X9 Ultra)

**DB, 28 Dec, on 022:** "strange discolored patches on luts", 1x, "esp. with strong sources of light in the frame".

## Why
The gain of the OPPO's cameras begins at ISO 100. Asked for less, the camera takes ISO 100 and writes down what was asked for. Code from the vivo, which goes down to ISO 50, asks for less in two places:

1. **Dark frames for lamps (483 to 486), HDR+ Enhanced and normal.** Light of these frames against what the camera wrote down (our own look at them, lamps cut off, so the true error is larger):

| | ISO asked for | light / told |
|---|---|---|
| 1x, 28 Dec 15:59, 16:03, 16:09 | 53, 67, 54 | 1.26, 1.19, 1.36 |
| 10x, 28 Dec 01:00 | 50, 90 | 1.68, 1.09 |
| every other dark frame of the OPPO, ISO 100 up | | 0.96 to 1.04 |
| X300 Ultra, ISO 50 up | | 0.97 to 1.03 |

   GCam: `ERROR: Invalid condition: actual_analog_gain (0.500000) < 1.000000`. The darkest frame is the reference; with the wrong light the others do not fit it and GCam leaves them out in ragged patches round the lamp: more grain, other colour. DB's 10x photo of the lamp (28 Dec 01:00, no LUT) shows it, his three others of that night with ISO 100 up do not. 020's grid step tells the same on 1x: a grid left in 59, 6 and 79 % of these three photos, in the others 0 or 1 %. A LUT only makes it plain.
2. **Normal mode in good light (254: a longer shutter for less ISO).** ISO 100 became ISO 50 with twice the shutter on all four lenses: twice the light that was planned. Not seen by DB, his logs have only three normal photos, all at night.

## Now
- Dark frames: ISO 100 at least, the rest is done by the shutter, in whole flickers of the lamps (10 ms). 15:59: 10 ms ISO 161 in place of 30 ms ISO 53; 16:09: 10 ms ISO 107 in place of 20 ms ISO 54. Same light as planned, really there. Where the regular frames are 10 ms already, the darkest one is ISO 100 (10x lamp: 1/1.5).
- 486's higher noise value goes to the dark frames also when only their shutter is shorter (`X96Phone.darker`).
- Normal mode and the exposure of the viewfinder: ISO 100 is the end.
- Should a 50 MP frame come with less than ISO 100 all the same, GCam is told 100.

All off: `x9u_iso100_024_off.txt` in Download (restart the app). Settings file stays v3.

classes5 only: `X96Phone` (low, darker, root, note, real, least), one or two lines in `X96Dark483.fits`, `noise`, `acquire.balET254`, `balISO254`, `fire150`; start line.

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build024.py XENIUS_X9U_023_UNSIGNED.apk XENIUS_X9U_024_UNSIGNED.apk apktool.jar
```
Checks: `verify024.py` (DB's four photos replayed, lamps and good light by chance on every lens in both modes, off file = 023 frame for frame), `verify022.py` and `verify023.py` with this build, dex checks as 023, built twice the same. Not checked: a real phone.

## The black 3x viewfinder of 28 Dec, 11:14 (not changed here)
From 15:44:32 (India) on the 3x camera gave an error for every picture (`capture failed, reason 0`), in 12 and 50 MP, with 023 and with 022, after clearing the storage too; 1x, 14 mm and 10x worked. The phone was restarted at about 15:52, after that 3x worked at once. Last good picture 15:43:08. So the camera hung, not the drawing of the viewfinder. What made it hang the log does not show.
