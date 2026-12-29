# X9U_018 — 14 mm and 230 mm: photos as bright as 1x and 3x (OPPO Find X9 Ultra)

**DB on X9U_016 (27 Dec, night):** "10x is extremely dark though, might need some gain", "also on UWA, a slight increase", 1x and 3x have the right exposure. With four photos of one street.

## Why they were dark
In the 50 MP sensor modes of the 14 mm (5) and the 230 mm (25) the gain of the sensor ends at 16 = ISO 1600. Asked for more, the camera brightens only its own pictures by the rest. The result data still show the ISO that was
asked for (`SENSOR_SENSITIVITY`); the rest stands in `CONTROL_POST_RAW_SENSITIVITY_BOOST`. From GCam's reports in the photos:

| Lens | ISO shown | brightening beside the RAW |
|---|---|---|
| 230 mm | 938 / 1876 / 3753 / 7131 | 1.00 / 1.17 / 2.34 / 4.45 |
| 14 mm | 5669 | 3.57 |
| 23 mm / 70 mm | 2559 / 1206 | 1.00 / 1.00 |

Our own look at the frames (483) says the same: dark frames of the 10x photo had 4.1, 3.5 and 1.9 times the light their data promised, against the regular ones.
GCam takes the ISO shown, so it thought the frames were 3.6 and 4.5 times brighter than they are, and it brightens a photo at most to gain 102. Light of the finished photos (final long TET x sensitivity / brightening):
1x 141 000, 3x 150 000, 14 mm 109 000 (-0.4 EV), 10x 37 000 (-2 EV). X9U_002 / 009 had raised the ISO limit to 12800 on all lenses; on these two it was never real.

## What is new (all of it off: `x9u_realiso018_off.txt` in Download)
| Part | Where |
|---|---|
| GCam is told the gain that is in the RAW, and so is its noise value | `X96Phone.gain`, last step of `acquire.apply(data, gains)`: burst frames of every lens, viewfinder frames only of 14 / 230 mm (there at least 2.0 x at ISO 6400 / 1.8 x at ISO 16000, measured, should the phone keep quiet) |
| These two lenses are never asked for more than ISO 1600: same light with a longer shutter, as on the X300 Ultra's 35 mm. HDR+ Enhanced up to 200 ms, normal 100 ms (14 mm), 1/15 s (230 mm); GCam's own longer plans stay | `X96Phone.fit` in every path that sets a burst: `bracket149`, `zsl186` (GCam's plan, its own dark frame), `cap158`, `fire150` (viewfinder's exposure) |
| Where 470 takes light away again (lamps), the shutter goes back towards the planned one | `X96Phone.back` |
| Shutter that follows movement (490): no ISO over 1600 on them | `X96Move490.work` |
| GCam's plan is compared to the true light of the viewfinder | `X96Phone.look`, `vf` |
| Dark frames for lamps (483): white and room for frames that cannot have the planned light | `X96Phone.white`, `room` in `X96Dark483.fits` |
| EV offset 14 mm: at night on from -0.5 to -0.9 (else it would now be 0.4 EV too bright) | `X96Phone.uw` |
| EV offset 230 mm: 477's -0.7 is off, -0.3 in lamp light and 0 in the dark stay | `X96Phone.tele` |

1x and 3x: nothing changes, frame for frame. Photos up to ISO 1600 on 14 / 230 mm: nothing changes. 12 MP: nothing changes.

Expected in the same street: 14 mm 142 000 (+0.4 EV), 10x 150 000 (+2.0 EV). HDR+ Enhanced on 14 mm at night takes up to 0.8 s longer (20 x 200 ms). The 10x in normal mode stays about 1.4 EV under HDR+ Enhanced in the
darkest places: 1/15 s x gain 102 is all GCam gives.

## Build
```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build018.py XENIUS_X9U_017_UNSIGNED.apk XENIUS_X9U_018_UNSIGNED.apk apktool.jar
```
Only classes5.dex differs from X9U_017 (session kind and settings file as there).

## Checks here (`verify018.py`, on the phone model of X9U_016 with the camera's real gain)
DB's four photos (frames, what GCam is told, brightness; also through GCam's own exposure code), every lens in the afternoon against 017, 136 evenings by chance, EV offsets, viewfinder frames, lamp scenes, off file = 017 frame for frame: all ok.
`../X9U_016/verify016.py` all ok but its one line for the 230 mm at ISO 6400, which now is 200 ms ISO 1600 on purpose. Dex checks as X9U_017, built twice the same. How it looks can only be seen on the phone.

Log: `X9U_018 the frames of camera 5 end at ISO 1600: ...`, `X9U_018 viewfinder of camera 5: ISO 16000 shown, ... in its RAW (...)`.
