# X96_496: highlights with a soft end, no needless darkening

Parent: X96_495. Owner, 27 Dec: "see what improvements could we add, in picture quality, processing, maybe better highlights" -> a list of five -> "Ok, make 1 and 2".
Changed in the APK: classes5 (`acquire.rg`, `acquire.hl469`, start line; `X96Dark483` new version; `X96Soft496` is new), `libtbin.so` (8 instructions), `libx96soft496.so` is new.

| Part | Where | Off (file in Download) |
|---|---|---|
| 1 Highlights with a soft end | every photo, 50 MP and DCG | `x96_soft496_off.txt` |
| 2 Regular frames keep their light when hardly anything is blown | GR1, photo mode, dim light, GCam plans a dark frame | `x96_few496_off.txt` |

## 1. Soft end (`native/soft496.c`, `X96Soft496`)
Our own step on GCam's finished picture (X96_122, `rgb_run` in libtbin) lifts bright areas when the brightest 0.1 % (p) lies at 152 to 239 of 255. The curve went on above p with the same slope: every grey from about 228 became 255, a warm lamp's red from 238, while its green went on rising (yellow, then white).
It ran in 157 of 208 photos with 50 MP and 55 of 79 with 12 MP in the logs; the places it burnt are at most 0.1 % of a photo (lamps, light on a wall, glints).

- Up to p: the same curve, byte for byte.
- Above p: one smooth piece, starts with the curve's slope, slope 0.3 at the end, meets 255 only at 255. p = 205: 228 > 245, 240 > 250, 246 > 252, 252 > 254 (before: all 255).
- One factor per pixel, the smaller of "curve for its brightness" and "curve for its strongest colour": no colour runs over the top, so its tone stays. Lamp 240 187 108 > 250 195 113 (before 255 201 116).
- libtbin still does defringe (DCG), tint and the statistics; bit 9 of the strength tells it to leave its stretch out (`patch_tbin`). If our library can't be loaded, or does not know the picture's layout: as in 495.
- 6.5 instructions per pixel instead of 33.

On 38 of his photos (input rebuilt from the finished photo, error 1 level): outside the burnt places at most 0.19 % of the pixels change by more than 3 levels.
Log: `X96_496 highlights with a soft end above 205 of 255, 60 ms`; the old line (`highlight stretch p99.9*1000+new=205224`) stays.

## 2. No needless darkening (`X96Dark483.few`, asked in `hl469`)
Under 500 of a million blown places in the viewfinder there are no dark frames of ours (483). But where GCam plans a dark frame itself, 470's rule then still made all regular frames as dark as that one. Since 485 in 3 of 23 photos: 5, 272 and 169 of a million, 2.6, 5 and 5 times less light.
Same room, 5 s apart (26 Dec, 16:39:59 and 16:40:04): with a fifth of the light 1.25 to 1.3 times the grain, dark detail 12 to 14 % weaker.

Now the regular frames keep the light of the plan. "Keep highlights" (the byte of 469) stays on: the photo shows all that its frames hold. 470's rule is as before when 500 or more are blown and no dark frame of ours fits, when the viewfinder was not looked at, and when the frames get more than 1.5 times the viewfinder's light.
Price: the spot itself (under 0.05 % of the photo) can be white.
Log: `X96_496 only 272 of a million places blown in the viewfinder: the regular frames keep their light, 77673920 ns ISO 1564`.

## Build
```sh
sh java/build.sh d8.jar apktool.jar                                                       # java/src -> smali/
python3 build496.py XENIUS_X96_495_UNSIGNED.apk XENIUS_X96_496_UNSIGNED.apk apktool.jar   # patch496.py, native/build.sh
```

## Checks
Reproducible (built twice). outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `test/native496.py`, the finished ARM code in an emulator, every p from 152 to 239: without the new bit libtbin gives the picture of 495, with it only the stretch is missing; up to p byte for byte the old picture; above it brighter never comes out darker, colours keep their proportions (0.6 % at most, rounding), only 254 and 255 become 255; odd sizes, gaps, planes, RGBA; refusals.
- `verify496.py`: the package; all other code letter by letter that of 495; `rg` from the APK with the real libraries, 50 MP and DCG, off file, library missing, unknown layout; whole photos on the phone model, 495 against 496, four lenses, normal and HDR+ Enhanced: with 0 to 499 blown the frames keep their light, eleven other cases are the same frame for frame.
- `java/test/run496.sh`: the new `X96Dark483` in the tests of 486, with real threads.

Known: the pink check of X96_382 (DCG, only after a 14 mm photo with 50 MP in the same run of the app) may find more places than before, since near-white is no longer cut to white; what it does there is the look of 495.
Not checked: a real phone.
