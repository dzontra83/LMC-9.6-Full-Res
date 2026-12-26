# X96_493: LUT files read correctly up to white

Parent: X96_492 (live LUT in the viewfinder). Changed in the APK: classes4 (one class, LMC's LUT reader `r2.a`) and classes5 (`X96Cube493` is new, start line). Everything else is 492.

## The fault
LMC turns the `.cube` file into a 64 x 64 x 64 table. For the place in the file it takes value x (size - 2) instead of value x (size - 1). White gets the colour of the node before white, and everything below it is shifted a little too, down to nothing at black.
With a LUT that changes nothing, LMC's own code gives:

| size of the LUT | white before | white now |
|---|---|---|
| 17 | 239 | 255 |
| 32 or 33 | 247 | 255 |
| 64 or 65 | 251 | 255 |

Also: a colour above 1 in the file ran over into the next channel, one below 0 lost its sign. Now they stay 255 and 0.

## The fix
`r2.a.c` asks `X96Cube493.c` first. It reads the file itself (same rules for which lines count) and returns the table. A file it cannot read goes to LMC's reader as before.
`r2.a.c` is used in two places, the saved photo and the live viewfinder, so both get it and still match. LUT photos come out slightly brighter in the bright parts; photos without a LUT are not touched.

Off: file `x96_lutwhite493_off.txt` in Download, then start the app again.

Log: `X96_493 LUT 'name', size 33, read in .. ms, white 255 253 250 (LMC's reader: 247 244 240)`.

## Checks here
- `java/test/run493.sh`: sizes 2 to 65; a LUT that changes nothing comes out exact; a film look is within rounding of the exact value; colours outside 0 to 1, tabs, Windows line ends, broken files, off file.
- `java/test/colour493.py`: LMC's real code run beside it (247 and 251 confirmed), then the photo shader and the viewfinder shader with the new table: they differ by 1 of 255 at most.
- `verify493.py`: package, all other classes letter by letter those of 492, who asks for the table. Bytecode checks: 0 new notes. Built twice, identical.

## Build
`sh java/build.sh d8.jar apktool.jar`, then `python3 build493.py XENIUS_X96_492_UNSIGNED.apk XENIUS_X96_493_UNSIGNED.apk apktool.jar`
