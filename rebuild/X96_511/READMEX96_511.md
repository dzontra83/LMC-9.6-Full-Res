# X96_511 — 200 MP: more frames, longer shutter, more detail, and a look at the camera for the textures

Parent **X96_510**. Owner, 29 Dec: "Do we have room for 5f, or 6f maybe, new samples" (10:07), "I feel the textures are too smooth, especially on main" (10:16), "And fix the ER tile - rename to 200MP on next build" (10:23). 200 MP mode (slot ER, 35 and 85 mm) only; every other mode as in 507.

## What 510 did on his phone
Three photos, merge 3, HDR+ Enhanced. The coloured patches in dark places are gone, the light was brought back as planned, nothing went wrong.

| | 35 mm, a room | 85 mm, day | 35 mm, day |
|---|---|---|---|
| planned, taken | 12.65 ms ISO 238, as planned | 1.31 x the light | 0.30 ms, 2 x the light |
| frames | 2 (2.6 GB free) | 3 | 3 |
| ready after | 19.1 s | 14.8 s | 42.5 s, the app was left and vivo froze it for 17 s |
| memory free, at the press / lowest | 2.6 / 0.8 GB | 4.2 / 0.9 GB | 2.8 / 0.34 GB |

1. **Smooth textures.** Same bricks and sheet metal in a 200 MP and in a 50 MP photo (GR1) of the 35 mm: at 4 to 6 pixels a period the 200 MP photo has 0.43 of the contrast, at 6 to 8 pixels 0.63 to 0.75; strong edges are equal. The camera's own frame has no more either: vivo's camera
   puts the colours of the 4 x 4 cells in order itself and smooths while it does. Its frames of the 35 mm have 0.15 of the noise it announces (0.3 on the 85 mm), a quarter of the grain that light alone gives. GCam sees the frames after that.
2. The last 5 columns of the daylight photo were darker (down to half) without being black: not found.
3. Dim rooms: 2 frames of 12.6 ms at ISO 238, though nothing moved.

## What is new
- **Detail** (`X96Big511`, `native/big511.c`, `fine511.h`): one step on GCam's finished picture, like that of X96_507 for the 85 and 14 mm at 50 MP, with weights measured on his 200 MP photos (an edge takes 2.9 to 3.9 pixels on the 35 mm, 3.6 to 4.4 on the 85 mm). Bricks and sheet metal come to 0.67 at 4 to 6
  pixels and to 0.84 to 1.0 at 6 to 8. No halos, no saw tooth, colours stay; what is no more than the photo's own grain stays. In a photo with much grain weak textures are left alone, edges get steeper. About 1 s.
- **Frames**: in dim light (viewfinder over 1.5 ms·s ISO, as X96_490) up to 5 on the 35 mm and 6 on the 85 mm, as many as there is memory for; by day 3 as before, more would not be seen (`x96_200more_on.txt` takes them all the same). Free memory in MB for 2, 3, 4 ... frames: 35 mm 2200 2600 3400 4200, 85 mm
  2200 2600 3200 3650 4100. The camera needs 3.7 s for each further frame on the 35 mm and 2 s on the 85 mm. When GCam fails with more than 3, the next photo takes 3 again.
- **Shutter** (`calm`, `steady`): in dim light, when nothing has moved in the viewfinder for a second (X96_490 looks five times a second), up to 30 ms on the 35 mm and 20 ms on the 85 mm at a lower ISO, whole flickers of the lamps: 30 ms ISO 100 in place of 12.6 ms ISO 238 has 2.4 x the light and costs neither
  memory nor time.
- **More light**: up to 4 x (2 x in 510) while the shutter stays at 3 ms or shorter. The more light a frame has, the less the camera smooths away.
- **Right edge** (`rim`): columns that are only darker are found too, in 16 bands across the picture, so a tree at the edge does not count.
- **Left alone for a while**: the time the app stood frozen does not count for the waiting limits.
- The **tile** says 200MP (ER again when 200 MP is switched off or was given up), the list "200MP (35 and 85 mm), 50 MP on the others". File names: `_9.6-200MP-M3-5F`, merge and number of frames.
- **A look at the camera** (`X96Raw511`), only with `x96_200probe_on.txt`. What the camera wiped out completely no step brings back; for that the frames have to come as they leave the sensor. RawR's notes (Ed) say `vivo.control.forceSensorMode` 0 does that, and that six keys of the stock camera are not needed. The first
  press on the 35 mm and the first on the 85 mm after the app was opened take no photo but one frame each way (as now; without the six keys; each sensor mode of full size in the camera's own table, else mode 0), and pieces of them go into `Download/X96_200MP_probe_35mm_TIME.zip` (40 to 60 MB): the middle, corners,
  sides, the mean of each place of an 8 x 8 cell all over the picture, vivo's list of sensor modes if it can be read, and what the log says. The next press takes a photo again.

| File in Download | |
|---|---|
| `x96_200detail511_off.txt` | without the detail step |
| `x96_200frames511_off.txt` | 3 frames at most |
| `x96_200more_on.txt` | as many frames as fit by day too |
| `x96_200shutter511_off.txt` | shutter as GCam plans it |
| `x96_200probe_on.txt` | the look at the camera |
| `x96_200light510_off.txt`, `x96_200merge0_on.txt`, `x96_200mp508_off.txt` | as before |

Log: `X96_511 5 frame(s): 4300 MB free, dim light, as many as fit`, `X96_511 shutter: nothing moves, 30.0 ms ISO 100 in place of 12.6 ms ISO 238, 2.4 x the light`, `X96_511 detail: strength 100 %, edges 280, grain 36, 98 % of the picture, 900 ms`, `X96_511 test: 3_mode0: CELLS OF 4 x 4, as they come from the sensor; ...`.

```sh
sh java/build.sh d8.jar apktool.jar                                                       # java/src -> smali/
python3 build511.py XENIUS_X96_510_UNSIGNED.apk XENIUS_X96_511_UNSIGNED.apk apktool.jar   # patch511.py, native/build.sh
sh java/test/run511.sh PHOTO.jpg ...                                                      # what is done to the pixels of a frame, how many frames, how long; the look at the camera; the report out of real photos
python3 -B test/native511.py libx96big511.so                                              # the finished ARM code of the detail step
python3 verify511.py SMALI5_507 SMALI5_511 GCAM_SMALI...                                  # phone model (-q: without the comparison of all other modes)
```

## Checks
Not run on a phone yet. classes5.dex: X96Big508, X96Big511 and X96Raw511 (new), `run` (the start line) and `toString` (the tile) of acquire; libx96big511.so is new. Dex checks as the parent, built twice the same.
- `test/native511.py`: ARM code = plain C, also with rows of 16320 pixels; no seams between tiles; both halves at once, 30 times; calm walls and mere grain stay; soft edges 3.2 to 2.5 pixels without a halo; a weak texture x 1.3, not in a photo full of grain; a saw tooth does not grow; colours stay; nothing
  written outside; what is refused. On his three photos: no halos, no saw tooth, grain in calm places 0 to 8 % more.
- `java/test/run511.sh`: the 510 tests, 3.8 x the light; which merge and how many frames for 22 cases of memory, lens, light, what was given up; the shutter for 15; columns at the edge that are black, only darker, a tree, a shadow; the frozen app; the look at the camera on made up frames of 1 x 1 and 4 x 4 cells:
  told apart, what lies in the file is what was in the frame.
- `verify511.py`: the 510 suite, and: 5 and 6 frames as slowly as his phone hands them out, all together at the end, lost ones, GCam failing with them, the app killed with them; the shutter when nothing moves, something moves, nobody knows, by hand, by day, lamps of 60 Hz; an app that stands still for 17, 30 and 50 s;
  the tile in every mode; the look at the camera with and without a table of sensor modes, no answer, a camera error, another lens in between, only small pictures, and the photo after it. Every other mode on every lens call for call as in 507.
- `../X96_509/verify509save.py`, `../X96_507/shots507.py`: as for 509.

The idea of asking the camera for the unprocessed cells and the keys that are not needed: RawR (Ed), docs/vivo-fullres.md. No code of his is in here.
