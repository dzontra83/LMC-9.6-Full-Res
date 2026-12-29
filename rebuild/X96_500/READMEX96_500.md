# X96_500: after a tap the photo is not darker than the viewfinder

Parent: X96_499. Owner, 27 Dec, with a tester's two photos and log: "I have user report that tap to focus makes the photo too dark in this scene". Changed in the APK: classes5 only (`X96Tap500` new, `X96Dark483`, `acquire.apply`, start line).
Off: `x96_tap500_off.txt` in Download.

## Why it was dark
The tap was not the cause. GCam plans a photo for the faces it finds, and the film poster on the television had two. Same room, 35 mm, normal mode, light as time x gain in ms:

| Photo | viewfinder | GCam wants for the room |
|---|---|---|
| 20:04:37 tapped, 2 faces found | 532 | **160**: dark |
| 19:55:53 tapped, face found | 298 | **88**: dark |
| 20:03:29 tapped, no face found | 419 | 399 |
| 20:00:57 no tap, no face found | 317 | 624 |
| 20:06:47 no tap, no face found | 222 | 525 |

GCam gives the tapped place a weight too, but the faces outweigh it. The tap makes it obvious: the viewfinder gets brighter and the photo does not follow.
In all photos so far (GCam's reports, 203): 15 of 18 tapped ones wanted more than the viewfinder's light anyway; 30 with a face and no tap never less than 0.85 of it.

## What is new
The brightness GCam finds for the room on its reference frame ("ideal long TET") is not taken for less than
- the viewfinder's after a tap or a long press,
- 0.85 of the viewfinder's when there are faces in the picture and no tap,
- otherwise: as before, frame for frame.

It goes in through the native part of 484 / 485 (`X96Cfa187.d`, `native/ae485.c`, unchanged). The dark frames for lamps (483) are chosen for the raised room. EV offsets, slider and GCam's contrast limits come after it as before.
Only 50 MP, photo mode, viewfinder over 1.5 ms x ISO 1000 (no daylight), automatic exposure.

A tap is told by the weight of the metering area in the viewfinder's data: 122. Weight 1000 is our own area in the middle (X96_136, 14 and 200 mm in the dark). A locked exposure says nothing: GCam locks it before every HDR+ Enhanced photo.

## Expected
20:04:37 +1.74 EV (final long 130 > 432 in GCam's own code, the good photos have 427 and 507), 19:55:53 +1.75 EV. The same scene without a tap: +0.45 EV only, faces on a television stay faces for GCam; a tap on the table gives the full brightness.

## Build
```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build500.py XENIUS_X96_499_UNSIGNED.apk XENIUS_X96_500_UNSIGNED.apk apktool.jar
```

## Checks here
`verify500.py` (phone model of X9U_016, X300 Ultra side), code from the finished APK, all ok: the tester's photos, normal and HDR+ Enhanced; four lenses, evenings by chance with GCam's and our own exposure lock on and off, no tap, no faces: frame for frame as 499; off file, daylight, shutter by hand, portrait, unknown library: as 499; slider; long press; next photo without a tap; quick series; an older photo in other light still in work; a lost frame.
GCam's own exposure code in an emulator with the tester's numbers. Lamp photos of `../X96_496/verify496.py`, four lenses, 136 photos: as 499. Dex checks as 499 (`tools/dex/tyck.py` now follows Android in two points: two constants stay a constant, only instructions that can throw lead into a handler), built twice the same. How it looks can only be seen on the phone.

Log: `X96_500 tapped, 2 faces: the room not under 531.6 ms (viewfinder 531.6; ...)`, `X96_500 GCam wanted the room at 159.6, it got 531.6`.
