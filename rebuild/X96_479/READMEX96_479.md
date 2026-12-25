# X96_479 — GR1: the six ways the phone refused in 478, written so that its compiler takes them

Parent **X96_478**. Its test ran on the phone (25 Dec 11:19, Adreno 840, V@0842.44.1): the fault of 474 / 477 was seen, W4 is right and used (77 ms for 50 MP; W0 134, 477 43 but wrong). W1 to W3 and W5 to W7 were refused
with a syntax error: 478 handed the name of a macro to another macro (`X96L(X96T)`), and the phone's preprocessor puts nothing in its place (all six messages fit that).

**Change:** `glsl/merge479.glsl` writes these calls out; no macro gets another one's name any more, and the colour index of a photosite is a `const int`. Same sums. W0 and W4 as in 478. The new text makes the phone test once more.
Class names, log lines (`X96_478 merge test`) and files are those of 478.

```sh
python3 -B java/gen.py; sh java/build.sh r8.jar apktool.jar
python3 build479.py XENIUS_X96_478_UNSIGNED.apk XENIUS_X96_479_UNSIGNED.apk apktool.jar   # needs ../X96_467, 474, 477, 478
python3 -B test/lib479.py libx96cfa187.so libgcastartup.so; sh java/test/run478.sh libgcastartup.so
```
Reproducible (built twice). Only classes5 (X96Text478, its copy in X96Merge478, the line of 305) and the shader text in libx96cfa187.so differ. outsck / dexlayck / refck 0, tyck = the 3 old notes. Library in the emulator: all eight
programs character by character those of the test. Mesa: all eight right, with the suspected fault played 474 and 477 found and the fastest right one used; 21 states, 0 wrong.

**Phone (log and photos of 25 Dec 11:33 to 11:34, all saved, no crash):**
- All eight ways accepted. Right: W0, W1, W3, W4, W5, W6, W7 (weights 0.1 %). W2 wrong, exactly as 474 and 477: a loop over texels with whole number positions is what the driver gets wrong; written out (W1, W3) or with floats (W6) it is right.
- Times, measured while a photo was in work (all slower than in 478): W0 195, W1 63, W3 62, W4 99, W5 70, W6 57, W7 70 ms. W6 stored, used from the next app start on.
- The first GR1 photo came 3 s after the switch to GR1, before the test was done, so the 3 GR1 photos were merged with W0: merge 5.0 to 5.5 s, 8.3 to 9.7 s in all, no saw tooth. GR3 at the same time: 4.1 to 4.3 s, 7.3 to 8.0 s.
- **With W6 (log and 3 GR1 photos of 25 Dec 11:38, 35 mm, daylight and indoors, 34 C, all saved):** merge 3.2, 2.8 and 2.6 s, in all 7.1, 5.6 and 6.7 s (the last with 1.5 s of our noise reduction). No saw tooth: flat areas 1.00 to 1.25 along
  the height against 1.03 to 1.42 along the width, even and odd rows alike; the garden photo measures 0.96 +-0.15 on edges (few usable ones), its worst edges are smooth at 8x.
