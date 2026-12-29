# X96_507 (vivo X300 Ultra): more real detail, natural clouds, UHDR glow in its place

Parent: X96_506. The owner, 28 Dec: "I would just like to have extraordinary details with this gcam with great highlights handling"; after a search of papers, articles and other camera apps and measurements on his photos, three steps were worth building ("Yes, build").
All three work on GCam's finished picture, after everything else, in the background; how photos are taken is frame for frame as in 506.
Changed in the APK: classes5 (`X96Fine507`, `X96Map507` new, one method more in `X96Sky505`; `acquire`: one line at the press, three in `rg`, start line), classes (`inl.<init>`, `iix.f`: two calls each), `libx96fin507.so` (new, own code, no imports).

| Step | When | Off (file in Download, then start the app again) |
|---|---|---|
| Detail | 50 MP, 85 and 14 mm, not in SR | `x96_detail507_off.txt` |
| Clouds | outdoors by day, all lenses, 50 and 12 MP | `x96_cloud507_off.txt` |
| UHDR glow | 14 mm with UHDR on | `x96_uhdr507_off.txt` |

## 1. Detail
Measured on his daylight photos (single straight edges, the sharpest fifth): the 35 mm draws an edge over 1.5 to 2 pixels, the 14 mm over 2.8 to 4, the 85 mm over 2.6 to 5. The detail is there, far above the grain, the lens only washes its contrast out. How much of it is left at which
fineness was measured for each lens and distance from the centre; the inverse is put back (`native/fine507.h`).

- Which lens it was, the size of the picture says: 8192 x 6144 the 14 mm, 8160 x 6144 the 85 mm, 8160 x 6128 the 35 mm. So it is right also when the lens has been changed since the press. The 200 mm has the size of the 85 mm and is left out by its number.
- Every photo is looked at first: places with no more than its own grain stay as they are; a photo that is sharp already gets less or nothing.
- A pattern that changes from one row or column to the next stays exactly as strong as it was: no saw tooth can grow, the finest grain does not either. The first version did not have this and made a faint saw tooth in a tester's 14 mm photo 1.2 to 1.7 times stronger.
- Only brightness, all three colours by the same factor. No halos: a pixel hardly goes past its neighbours.

| Photo | edge | contrast of fine detail (0.2 cycles per pixel) |
|---|---|---|
| 25 Dec 09:23, 85 mm | 3.3 -> 1.6 px | 0.42 -> 0.85 |
| 24 Dec 14:56, 85 mm | 4.8 -> 3.7 | 0.40 -> 0.59 |
| 24 Dec 14:56, 14 mm | 2.9 -> 1.9 | 0.53 -> 0.71 |
| 27 Dec 10:03, 14 mm | 3.0 -> 2.4 | 0.48 -> 0.60 |

83 photos of the two lenses: grain in calm places x1.003 (median), at most x1.04. Files get 2 to 5 % larger.

## 2. Clouds
Between warm white and the blue of the sky lies a straight line, green = 0.52 red + 0.48 blue. Up to half brightness clouds and sky lie on it; the brighter they are, the more green they have on top: 4 to 8 levels at 175, 8 to 10 at 204, 13 at 224, 21 near white. So bright
clouds turned lemon yellow and their edges greenish. Now 90 % of that green goes (from 150 of 255 on, all of it from 215) and 45 % of the warm colour (from 165 on, all of it from 235); brightness stays to half a level (`native/cloud507.h`).

- Outdoors by day is told as in 505, at the press. The colour of the light says how much: all of it in daylight (red / blue of the viewfinder 1.15 or more), half at 1.05, nothing at 0.95: a golden evening stays golden.
- Left alone: skin, the blue of the sky, strong colours, everything darker, and what is green or yellow by itself (leaves, a copper roof, paint): it has more than twice the green that clouds of this brightness have.
- Earlier versions, thrown away: by hue (left pink next to greenish patches where a cloud goes over into blue), without a limit (took the green out of a copper roof in the sun), from 165 on only (left the shaded side of clouds olive next to
  natural bright ones). The test now goes over all 16.7 million colours: neighbours stay within 4 levels.

His 41 daylight photos: at most 2.9 % of the pixels change by more than 3 levels, in half of the photos none; the tester's eight cloud photos 5 to 10 %, clouds and their edges.

## 3. UHDR glow on the 14 mm
A UHDR photo holds a second small picture that says how many times brighter each place may shine. GCam makes it as the camera sees the scene; our lens correction (445, 497) comes later and only moved the photo. So on the 14 mm lamps at the sides had their glow 150 pixels beside them, 400 in the corners (50 MP).
Now the map takes the same way (`native/map507.h`, the calibration of 497). It is part of GCam's `ShotMetadata` and is read with GCam's own getters. Lamps on a made-up picture, corrected by the ARM code of 497, lie on their glow to 0.07 pixels.

## Checks here (it has not run on a phone yet)
- `test/native507.py`: the finished ARM code in unicorn = plain C; other sizes of the tiles and both halves at once give the same picture; saw tooth x1.00, edges x1.25 to 1.38; grain, calm walls, halos, colours; all 16.7 million colours for the clouds; nothing written outside; what is refused.
- `test/glow507.py`: the glow against the correction of 497. `test/san507.c`: 30 pictures and 24 maps under gcc's address, undefined and thread checks.
- `java/test/run507.sh`: the real classes and the C code through the real JNI: lenses, SR, 200 mm, off files, light, an old press, stop signal, no memory, no library, another thread, a failing getter.
- `verify507.py`: both APKs entry by entry, all code letter by letter; `acquire.rg` from the finished APK, four lenses, 12 and 50 MP: order, numbers, picture; indoors, off file, library missing: picture, calls and log of 506; `inl` and `iix`.
- `shots507.py`: whole photos on the phone model, frame for frame as 506. Dex checks as the parent, built twice the same.
- About 0.2 s here for a 50 MP photo (two threads), 8 MB of memory for that time.

Log: `X96_507 85 mm detail: strength 100 %, edges 325, grain 29, 31 % of the picture; clouds: 5194940 pixels (100 %); 210 ms`, `X96_507 14 mm: the glow map (UHDR) follows the lens correction, 2048x1536, 96 % moved, 50 ms`.

## Build
```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build507.py XENIUS_X96_506_UNSIGNED.apk XENIUS_X96_507_UNSIGNED.apk apktool.jar
```
