# X96_477 — GR1: the merge shader reads every texel once; 85 mm: darker in very little light

Parent **X96_476**. Owner, 25 Dec 09:53: tests of 476, "I think 85mm is still a little too bright"; 09:59: test 1 "noticeably faster, but ... the viewfinder becomes choppy while processing".

## 1. Merge shader (`glsl/merge477.glsl`)
The formulas and the order of steps for a photosite are those of 219 / 236, as in 473 and 476. Only the reading changes: GCam's extraction stores four photosites per texel and the 5x5 always lies in 3x3 texels, so 9 reads instead
of 25, and the colour of a photosite is known when the shader is compiled (before: both ways computed). Where GCam rejects a frame completely nothing is computed.
**Not the shader of 474**: that one had other arithmetic (values relative to the middle texel, `a + (1e30 - m * 1e30)` to leave photosites out) and gave a saw tooth on the phone. Its cause is still not proven: a simulation of
"smallest = largest = middle photosite" gives 3 times the noise, the phone showed 10 to 14 %.
Off: `x96_fastmerge477_off.txt`, then close and open the app (photosite by photosite as before, bit for bit the old result). It takes the place of the spare switch `x96_gr1r1240_on.txt`, which does nothing any more.

## 2. The wait for the graphics chip (`test/input477.S`)
476 waited (glFinish) before the upload of every 4th frame, so the chip had nothing to do during that upload. Now it waits after it. At most 5 textures of 100 MB. Off file as in 476: `x96_fastinput476_off.txt`.

## 3. 85 mm in very little light (`X96Tele477`)
The fix of 475 worked: all four hole punch photos got the light of GCam's plan. But compared with the 35 mm photo of the same table the same things are 0.38, 0.40 (GR1 with dark frame), 0.59 and 0.64 EV brighter. Reason: the
frame is full of dark things, GCam reads 9 lux (35 mm: 54 lux) and lifts it. The stapler photo (viewfinder 4.1e10) is 0.3 EV darker than on 35 mm, the lamp photos of 24 Dec 0 to 1 EV darker.
So: EV offset as before up to a viewfinder light of 1e11 ns x ISO (-0.3), down to -0.7 at 2e11, flat after that (before: back to 0 from 2.5e11 on). Normal and HDR+ Enhanced, 50 MP, also 200 mm. The hole punch photos had 2.0e11 to
2.3e11. No daylight photo and none of the other lenses is touched. Off: `x96_teledark477_off.txt`.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                       # only after a change in java/src: writes smali/
python3 build477.py XENIUS_X96_476_UNSIGNED.apk XENIUS_X96_477_UNSIGNED.apk apktool.jar   # needs ../X96_467, JDK, apktool 2.12.1
python3 test/host477.py libgcastartup.so 300                                              # unicorn, clang
python3 verify477.py smali_477 smali_476 smali_468 smali_467
```
Reproducible (built twice). Only classes5 and libx96cfa187.so (two texts) differ. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- Shader on Mesa: GCam's whole merge program with `../X96_474/test/full474.py`, 4 Bayer orders, 3 options: colour rms 0.003 of 1023 against the old text, weights 4e-7, off file bit for bit the old one. Kernel alone with
  `../X96_474/test/kernel474.c`: error against exact maths the same as the old one (it prints WRONG where it asks for a smaller one). Time on Mesa x0.75; says little about the phone.
- `host477.py`: 300 views, the same bytes to `glTexImage2D`, the wait after the upload. Writer (`java/test/Run476.java`): ALL OK.
- `verify477.py`: EV offset of the bytecode, 1040 cases over lenses, modes, light and slider: ALL OK. Whole photos on the model of 472: ALL OK. Lens switches: 1818, 0 wrong.

**Phone (log and photos of 25 Dec 10:13 to 10:15, 8 GR1 photos, all saved, no crash): fast, but the saw tooth is back. Not for other testers.**
- Merge 2.3 to 3.5 s, shutter to saved 5.1 to 7.6 s, up to 35 C (476: 4.5 to 5.4 s and 8.2 to 9.1 s; GR3: 3.9 to 4.4 s and 7.2 to 8.6 s).
- Edges: step from row to row along the sensor's height 0.80 to 1.25 (about 50 photos with the old text: 0.50 to 0.79), along its width 0.71 to 0.75 as always. Flat areas: 2 pixel pattern along the height 1.4 to 2.0 times the one
  along the width (476, 473, GR3: 0.9 to 1.0), the same everywhere on the sensor. 474 looks the same. So the phone does not get along the rows what the text says, for 474 and 477.
- What it is: with the phone's exact program (put together again, length and FNV as in its log) and its constants, Mesa gives the old picture. On the phone the noise of even and odd rows differs (`../X96_478/test/parity.py`),
  which fits a last row of texels that is lost or in the wrong place (`../X96_478/test/rows478.py`), and nothing that treats rows alike. The phone has a Snapdragon (Adreno), our own guide shader of 217 to 240 had the same fault in
  December: right on Mesa, no height on the phone (`archive/docs/X96_239_RAW_ANALYSIS.md`, where Mali was suspected). Next: 478.
- The new 85 mm rule was not used by any of these photos (viewfinder light below 1e11).
