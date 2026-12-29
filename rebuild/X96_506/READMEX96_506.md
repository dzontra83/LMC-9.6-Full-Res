# X96_506 (X300 Ultra) and X9U_028 (Find X9 Ultra): photos with a LUT stay UHDR

Parents: X96_505 and X9U_027. A tester, 28 Dec: "UHDR does not seem to work with LUTs"; the owner tried it on the X300 Ultra (85 mm, 50 MP): with a LUT no UHDR, without one it works.
Changed in the APK: classes4 (`LutHelper.applyLutToFile`, one line of LMC's LUT step) and classes5 (`X96Uhdr506` new, start line).
Off: file `x96_lutuhdr506_off.txt` in Download, then start the app again.

## Why
GCam's UHDR photo is a JPEG with a second small JPEG behind it, the gain map (2048 x 1536, one channel: how many times brighter each place may shine), and two notes in front that say where it is (XMP "Container", MPF).
LMC's LUT step reads the picture, puts the LUT on it and writes a new JPEG. Map and notes were gone.

## What is new
Before the new file takes the place of the photo, map and notes are put into it: the map byte for byte, the XMP as it is (GCam's report in it stays in LUT photos now, too), the MPF with the new places. The map says "times", so it fits the LUT picture as well.
The file is changed in place; the photo is still there under its own name until LMC renames the new one. No map in the photo: nothing is done. Other picture size (a frame of the watermark), a file that is not built as expected, no room on the disk: LUT photo as before, without UHDR, and a line in the log.

## Checks here
- `java/test/run506.sh` with four UHDR photos of the Find X9 Ultra (50 MP, 28 Dec): LUT version made as LMC does it, then the class. Google's libultrahdr (the reader Android uses) says yes / no / yes with the same numbers for photo / LUT step alone / now;
  map byte for byte; every pixel of the LUT picture, EXIF; 400 files with wrong bytes or cut short: no crash, the picture never damaged; disk full; done twice; off file. Takes 10 to 40 ms here.
- Dex checks as the parents, each built twice the same. On the phone it has not run yet.

Log: `X96_506 IMG_....jpg: LUT photo keeps its UHDR, gain map 542 kB, 35 ms`.

## Build
```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build506.py XENIUS_X96_505_UNSIGNED.apk XENIUS_X96_506_UNSIGNED.apk apktool.jar
python3 ../X9U_028/build028.py XENIUS_X9U_027_UNSIGNED.apk XENIUS_X9U_028_UNSIGNED.apk apktool.jar
```
