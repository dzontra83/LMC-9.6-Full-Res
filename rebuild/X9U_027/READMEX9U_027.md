# X9U_027: no blue night sky on the ultrawide (OPPO Find X9 Ultra)

Parent: X9U_026. Changed: classes5 only.

**What was wrong.** The camera measures the white balance for every lens by itself. By day the ultrawide gets the same values as 1x, at night 7 to 10 % less red (four photos of three nights). On the same patch of sky the ultrawide had 10 to 17 % too little red, blue was right: dark blue instead of the violet grey of 1x.

**What it does.** In the dark a photo of the ultrawide gets the white balance 1x measured last: red and blue of 1x times 1.03 (measured on places that are in both photos).

- 1x is noted while its viewfinder runs, and counts for 3 minutes.
- Only without daylight, and only if the camera's own values are within 18 % of it. Otherwise it is other light and the camera's own values stay.
- 1x not seen before: at night outside red x 1.12 (the middle of what the four photos needed), anywhere else nothing.
- The colour matrix and JWB stay. The viewfinder keeps the camera's colours, only the photo changes.
- Off: an empty file `x9u_uwsky027_off.txt` in Download.

**Left over.** The outer corners of the night sky stay slightly greenish (5 to 10 % less red and blue than the middle, not the same in every photo, not by day). Cause not known yet.

**Checks.** `java/test/run027.sh`: DB's four night pairs come out within 3 % of the measured values, day pairs unchanged, 200000 random rounds never further than 18 %; the whole test of 488 with this X96Wb487. verify025.py with this build: ALL OK. Built twice, same file.

Build: `sh java/build.sh d8.jar apktool.jar`, then `python3 build027.py XENIUS_X9U_026_UNSIGNED.apk XENIUS_X9U_027_UNSIGNED.apk apktool.jar`.
