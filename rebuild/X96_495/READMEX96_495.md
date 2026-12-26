# X96_495: the LUT gets into every saved photo

Parent: X96_494. Changed in the APK: classes4 (one class, `MyLutProcessor`, LMC's LUT step for saved photos) and classes5 (`X96Saved495` is new, start line).

## The fault
One HDR+E photo of two came without LUT (DCG, 85 mm). In the log the LUT step for it starts as it should ("lut=true"), 17 ms before the camera screen is closed: the gallery was opened while the photo was still being made (HDR+E needs about 6 s).
LMC starts the LUT step just before GCam gives the file its final name (`ptb`: `processLut` first, `applyBatch` after). It then waits 6 x 50 ms for that name. After 0.3 s it gives up, without a second try, and the photo stays without LUT. In 129 of 130 photos in the logs the file was there after 0.05 s or at once; for this one the log ends 0.1 s after the start, so the last step is not on record.
Second possibility: the gallery loaded the photo before the LUT was in and kept that picture. Galleries keep pictures by id and "changed" second, and both versions fell in the same second.

## The fix (`X96Saved495`)
- Wait for the file as long as it takes, 20 s at most, looked at every 25 ms (so a normal photo gets its LUT a little sooner too).
- If the step itself fails (also when memory runs out), try again after 1 s, 3 times at most. The photo stays as it is when nothing works.
- If photo and LUT version fall in the same second, the "changed" time moves on by 1 s, so the gallery loads the picture again. The time the photo was taken is not touched.
- One log line for each photo.

Off: file `x96_lutsave495_off.txt` in Download, then start the app again.

Log: `X96_495 LUT is in IMG_....jpg: file there after 52 ms, LUT took 370 ms`, or `X96_495 LUT is NOT in IMG_....jpg, try 1: reason`.

## Checks here
- `java/test/run495.sh`: real files that get their name after 0 to 3000 ms, failures, memory error, missing LUT file, cancelled photo, 8 photos at once, off file.
- `verify495.py`: package, all other classes letter by letter those of 494; LMC's own LUT step from both APKs in the simulator: with the file after 350 ms 494 leaves the photo without LUT, 495 puts it in. Bytecode checks: 0 new notes. Built twice, identical.

## Build
`sh java/build.sh d8.jar apktool.jar`, then `python3 build495.py XENIUS_X96_494_UNSIGNED.apk XENIUS_X96_495_UNSIGNED.apk apktool.jar`
