# X96_478 — GR1: the phone tests eight ways of writing our merge kernel and uses the fastest one it gets right

Parent **X96_477**. Owner, 25 Dec 10:16: "looks fast"; 08:12 about 474: "Sabre tooth on 474, so no good". 477 is fast (merge 2.3 to 3.5 s) and has the saw tooth again (see its notes).

## Why not just another text
474 and 477 are right on every driver at hand and wrong on the phone, along the sensor's rows only: the last of the three texel rows seems lost or misplaced. The text of 476 (and of all builds since 219) is right on the phone, but
slow. Which construct the phone's shader compiler gets wrong cannot be found out here, and guessing would cost one build a guess. So the phone finds out itself, once.

## What it does
- `glsl/merge478.glsl`: one text, eight ways, chosen by three `#define` lines. W0 is the text of 476, token by token. W1 to W7 are the same sums in the same formulas: with or without loops (A), one or four photosites at a time (B),
  `texelFetch` and whole numbers or `texture` and floats (C); W4 is the old way without indices that are only known while drawing. All eight give the same on Mesa (W4 bit for bit, the others 3e-7).
- `libx96cfa187.so`: the text, and the three lines the switches 64, 128 and 512 put in front of it (four texts, no code).
- `X96Merge478`: `sq217` passes its switches through `mode()`, which puts in the chosen way. No result yet for this phone software -> W0, and a thread starts (only when GR1 is selected): 2.5 s later, while no photo is in work, in an
  own graphics context with low priority, it draws GCam's merge program (read from the loaded library, accepted only with the right FNV) with each text on ten made-up frames: full width and full height of a 50 MP photo as narrow cuts,
  different shifts and kernels, frames where neighbouring pixels have different shifts and trust, single bright photosites, four frames added in strips. Every pixel of a part is compared with the same sums in double precision
  (weights within 2 %, colours within 2 of 1023 rms). Then the time of each text, all in turn. The fastest right one is used, if it is at least 8 % faster than W0.
- **It has to see the fault:** the texts of 474 and 477 are tested too. If both look right, the test proves nothing about photos and W0 stays.
- The result is kept in the app's folder (`x96_merge478.txt`) for this phone software and this text; new software -> new test. Three tries if the app ends in the middle, then W0 for good.
- GCam compiles its merge program at the first GR1 photo after an app start. So the result counts at once when no GR1 photo was taken before the test was done, else from the next app start on.
- For a wrong text the log says which share of its weight each photosite gets, by distance and by place in the 4 x 4 pattern, for rows and columns: that names the fault.
- `X96Timer475` counts photos in work also with the log off (`busy`). The old marker files `x96_gr1stretch240_off.txt`, `x96_gr1fit240_off.txt` (240) and the switch of 477 for the old way of reading leave `sq217`.

Log: `X96_478 GR1 merge: text W5, found by the test`, `X96_478 merge test: ...` (one line a text, one with the times).
Files: `x96_fastmerge477_off.txt` always W0; `x96_merge478_1.txt` to `x96_merge478_7.txt` always that one, without a test (close and open the app); `x96_mergetest478_on.txt` test at every start.
From 477 as they were: the wait for the graphics chip after the upload, the 85 mm rule.

## Build and checks
```sh
python3 -B java/gen.py                                                                    # X96Text478.java from the shader texts of 474, 477, 478
sh java/build.sh r8.jar apktool.jar                                                       # writes smali/
python3 build478.py XENIUS_X96_477_UNSIGNED.apk XENIUS_X96_478_UNSIGNED.apk apktool.jar   # needs ../X96_467, ../X96_474, ../X96_477, JDK, apktool 2.12.1
python3 -B test/lib478.py libx96cfa187.so libgcastartup.so                                # unicorn
sh java/test/run478.sh libgcastartup.so                                                   # JDK, gcc, Mesa; then Run478 as it says
```
Reproducible (built twice). Only classes5 and libx96cfa187.so differ. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `lib478.py`: the library's own ARM code in an emulator, all eight switch settings: the program that comes out is the one the test draws, character by character. The library made from 477 and from 476 is the same.
- `Run478` (the class as it is, on Mesa): all ten texts right, error 0.1 to 0.3 % and 0.12 of 1023; 474 and 477 right too -> W0 stays, as meant. With the suspected fault played (last texel row lost in the loops of 474 and 477):
  both found wrong, the lost rows named, the fastest right one stored and used. With a driver that breaks two ways and refuses four: the one that is left (W4). `States478`: 21 states of files and results, 0 wrong.
- Whole photos on the model of 472 (values, net, kept, plain): ALL OK. Lens switches: 1818, 0 wrong.

**Phone (log and 4 GR1 photos of 25 Dec 11:19 to 11:20, indoors, 33 to 34 C, all saved, no crash): works.**
- The test took 0.9 s. W0 and W4 right (weights 0.1 %, colours 0.14 of 1023), 474 and 477 wrong (weights up to 96 %): several rows of photosites get weight 0 or the weight of another place. So the fault is the driver's. W1 to W3 and
  W5 to W7 refused, see 479. Times: W0 134 ms, W4 77, 474 50, 477 43. W4 used.
- Merge 3.0 to 3.5 s (476: 4.5 to 5.4, 477: 2.3 to 3.5), shutter to saved 6.2 to 8.1 s, of it up to 1.6 s our noise reduction.
- No saw tooth: edges 0.62 to 0.86 along the height, flat areas 0.91 to 1.21 along the height against 0.95 to 1.20 along the width, even and odd rows alike.
- 85 mm against 35 mm, same scene (lit wall, TV): 0.02 EV.
