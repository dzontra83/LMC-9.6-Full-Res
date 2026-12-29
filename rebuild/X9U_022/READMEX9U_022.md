# X9U_022 — X9U_021 + 12 MP photos are no longer white (OPPO Find X9 Ultra)

DB on 020 (28 Dec, 13:29 to 13:31): with the resolution on 12.5 MP every GR1 photo is white, on all lenses.

**Cause.** LMC's "Sabre MTK fix" (`lib_merge3_sabre_fix_key`, on for all lenses) makes GCam's merge take every frame for one of 16 bits: two instructions, 0x34974dc and 0x3497c10. Our 50 MP frames have 16 bits and need it. In 12 MP this phone sends packed frames of 10 bits (RAW on Auto). DB's log shows both together: 16-bit step (`def=0x132`), 10-bit picture (GL_R8, 5120 x 3072). The X300 Ultra sends 16 bits in 12 MP too, so it never showed there. Black level, white level and exposure of these photos were right.

**Now.** In 12 MP, with RAW on Auto or RAW10, GCam keeps its own two instructions (`X96Phone.deep`, called in `RamPatcher.NoiseModelLock`, classes4). 50 MP, RAW16 chosen by hand and the front camera stay as they were. The app starts again when the resolution is changed, so the merge is always made after this.
Off: `x9u_12mp022_off.txt` in Download, then start the app again. Log: `X9U_022 12 MP: frames of 10 bits, ...`

Settings file stays v3. Not proven here: how a 12 MP photo looks on the phone.

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build022.py XENIUS_X9U_021_UNSIGNED.apk XENIUS_X9U_022_UNSIGNED.apk apktool.jar
```
Checks: `test/depth022.py` (GCam's own unpacking step, run with Mesa on 10-bit frames: as 16 bits all photosites wrong and 99.5 to 99.9 % at or over white, as 10 bits every one right, rows of 5100 and 5120 bytes), `verify022.py` (50 MP photos as in 021, LMC's own patch step in all modes, lenses, RAW settings), dex checks as 021, built twice the same.
