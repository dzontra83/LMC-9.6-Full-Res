# X96_492: the LUT live in the viewfinder

Parent: X96_491. Changed in the APK: classes2 (one class, `nrj`) and classes5 (`X96Lut492` is new, start line). Photos, camera session, lens switch and exposure: untouched.

## What it does
- **FILTERS on** (quick panel): the LUT chosen in the menu is shown live, with the strength from the menu. The saved photo gets the same LUT, as before.
- **FILTERS off**: neither. GCam's own picture is shown, as in 491.
- It follows the setting of each lens and profile. Video shows no LUT, because a video is not saved with one.
- Off: file `x96_lutview492_off.txt` in Download (viewfinder only; the photo keeps following FILTERS).

## How
On this phone the camera does not draw into the viewfinder itself: GCam takes every picture (1440 x 1080) and hands it to the display (`nrj`, "VFEPipeline"). `nrj.u` is the one place all of them pass. There `X96Lut492.look` swaps the picture for a copy with the LUT:
one draw on an own GPU thread (own context, high priority), 4 to 8 pictures that go round, each free again when GCam closes the original.
The table is the 64 x 64 x 64 one that LMC makes from the `.cube` file for the photo (`r2.a`), mixed in the same way. `nrj.e` (the small still during a lens or mode change) gets the same colours.
Anything wrong (GPU error, no context, stuck three times for 600 ms): that same picture is shown plain, and the viewfinder stays plain until the app starts again. Nothing shown for 3 s: all GPU memory is given back.

Ways not taken: Android 16's own table per layer (`DisplayLuts`): in the Android 16 source the 3D lookup always lands at the start of the table, so it needs display hardware that does it. A surface between camera and viewfinder: gets no pictures on this phone (see above).

## Log
`X96_492 FILTERS on (key): 'name' 90 % in the viewfinder`, `live LUT: pictures 1440x1080 ..., table read in .. ms, first one took .. ms`, and when the viewfinder has closed: `viewfinder with LUT: n pictures, .. ms each, longest .. ms, n over 40 ms`.

## Checks here
- `java/test/colour492.py`: viewfinder shader against LMC's photo shader on Mesa, six tables (17 to 65 nodes): largest difference 1 of 255; picture not turned or mirrored.
- `java/test/run492.sh`: the pipeline with its display queue on a simulated phone: FILTERS off / on / changed while running, lens switch, video, 4:3 to 16:9, two viewfinders at once, slow and stuck GPU, GPU errors, broken or missing LUT, app in the background. Never drawn into a picture that is on the screen, nothing left behind.
- `verify492.py`: package, code against 491 (40 of our classes and `acquire` letter by letter, except the start line), the three calls in `nrj`, everything that is called exists. Bytecode checks: 0 new notes.
- Built twice, identical.
- Only the phone can show: colours of the camera's own picture format, and how smooth it stays while a photo is processed.

## Found on the way, not changed
LMC reads a `.cube` file one node too low at the top (`r2.a.g`: value x (size - 2) instead of size - 1). Bright parts get the LUT's colour for slightly darker ones: with a LUT that changes nothing, white is saved as 247 instead of 255 (33 nodes) or 251 (65 nodes). The viewfinder shows exactly that, because it uses the same table.

## Build
`sh java/build.sh d8.jar apktool.jar`, then `python3 build492.py XENIUS_X96_491_UNSIGNED.apk XENIUS_X96_492_UNSIGNED.apk apktool.jar`
