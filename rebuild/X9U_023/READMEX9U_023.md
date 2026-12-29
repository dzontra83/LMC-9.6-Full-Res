# X9U_023 — X9U_022 + the viewfinder of 3x and 10x without the grey veil (OPPO Find X9 Ultra)

The owner on 022 (28 Dec, 10:15): everything fine, colours nice, 12 MP works; only the viewfinder of 3x and 10x is still washed out. Can it be graded without giving up the steady picture?

**Found.** The kind of session that keeps these two steady (32777, back since 019) hands out viewfinder pictures with a grey veil and flat colours. DB's recording of 27 Dec (3x, ISO 12750) against his photo of the same wardrobe: darkest places 0.03 in linear light instead of 0.003, colours at 0.4 of their strength.

**Now.** `X96Lut492`, our live step that puts a LUT into the viewfinder, already swaps each picture for a copy on the way to the display. On 3x and 10x the copy is made without the veil (`live/src/X96View023.java`):
- how thick the veil is comes from the picture itself, about five times a second: the darkest 1 % of 48 x 36 places, weakest colour. At most 0.04 at ISO 12750 and 0.012 in daylight, so that a grey wall or mist stays what it is;
- it is taken off in linear light, the same for red, green and blue; middle brightness kept, white stays white;
- then the colour matrix of a normal session, as in the photos since 021. A LUT (FILTERS) comes after it.

Camera, session, steadiness, focus, exposure and photos are not touched. 1x and ultrawide, video and the normal session (`x9u_ses019_off.txt`) keep the camera's own picture. Any GPU trouble: the camera's own picture until the app starts again.
Off: `x9u_view023_off.txt` in Download, then start the app again. Log: `X9U_023 viewfinder of camera 4, ISO ...: darkest places ..., veil of ... taken off`, and at the end `X96_492 viewfinder, own pictures: n pictures, .. ms each`.

On the recording, computed here: distance to the photo 14.0 -> 6.9 (Lab), strength of the colours 8 -> 20 (photo 21); the wood is still more yellow than in the photo. Settings file stays v3.

Not proven here: daylight and 10x (no recording of either), how much time a picture takes on this phone, and grain, which gets stronger with the contrast.

```sh
sh java/build.sh d8.jar apktool.jar          # java/src and live/src -> smali
python3 build023.py XENIUS_X9U_022_UNSIGNED.apk XENIUS_X9U_023_UNSIGNED.apk apktool.jar
```
Checks: `live/test/run023.sh` (all tests of 492 with the new class; 3x / 10x from the first picture, other scenes, grey wall, covered lens, lens change, video, GPU error, nothing left behind), `live/test/shader023.py` (both shaders on Mesa against numpy; without veil and LUT the same picture to the last digit), `verify023.py`, `verify022.py` and `verify021.py` with the new classes5 (photos frame for frame as before), dex checks as 022, built twice the same.
