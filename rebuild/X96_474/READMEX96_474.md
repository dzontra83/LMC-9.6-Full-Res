# X96_474 — GR1: our merge shader does the same in 9 reads per pixel instead of 25

**REJECTED by the owner's test, 25 Dec 08:12 — do not use, do not build on its shader.** Four pairs of the same scenes, 473 against 474 (log fb4ace18):
- Saw tooth on horizontal edges (sensor columns) in all four pairs with 474; period-4 step 0.21 -> 0.26, 0.27 -> 0.35, 0.20 -> 0.24, 0.25 -> 0.34 px; fine noise in flat areas 10 to 14 % higher in the three pairs that match well. Mesa did
  not show it. Suspect, not proven: the phone's compiler reorders `a + (1e30 - m * 1e30)`, which makes smallest = largest = the middle texel.
- No gain: merge (last frame given to frames released) 5.04, 5.51, 4.72, 4.3 s with 473, 5.20, 4.87, 4.67, 4.49 s with 474. The merge kernel is not what GR1 waits for. GR1 needs 4.3 to 5.5 s at 22 to 31 C but 6.7 to 7.6 s at 33 to 36 C;
  GR3 3.8 to 4.6 s at 31 to 38 C. Measure on the phone before the next change.
- Worth keeping: the fixed log line of the lens clean-up and the Bento switch (java/, smali/).

Parent **X96_473**. Owner, 25 Dec 07:48: can GR1 be as fast as GR3, "in theory merge 1 is quicker than merge 3 in real GCam".

## Where the time goes (his logs, last frame to final RGB, 50 MP)
| | normal | normal with Bento frame | HDR+ Enhanced |
|---|---|---|---|
| GR1 (merge 1, Sabre) | 8.1 s (31 photos) | 6.7 s (37) | 9.5 s (12) |
| GR3 (merge 3, Spatial RGB) | 4.9 s (2) | 5.6 s (11) | 5.7 and 11.7 s (2) |

Different days, scenes and temperatures; on 25 Dec GR1 took 7.7 to 8.2 s and GR3 5.0 to 6.0 s. The strips (239) and the low GPU priority (235) cost nothing measurable (253). GCam's Sabre is made for 12 MP; here it draws
50 MP per frame, and for every pixel our quad kernel (219 / 236) read 25 photosites one by one, each with its own texture read, colour index and branch.

## Change
`glsl/merge474.glsl`: the same kernel on whole texels. GCam's extraction stores four photosites per texel and the 5x5 around a target always lies in 3x3 texels, so 9 reads (and one for the middle value) and four photosites at a
time, no branches. Values are taken relative to the middle texel, which rounds less on flat areas. Where GCam rejects a frame completely nothing is computed. Kernel, stretch along edges, colour fit and trust rule are those of 236.
Only the text of the shader changes in `libx96cfa187.so` (same length, same code around it), and the line of the spare switch 240 `x96_gr1r1240_on.txt`, which now turns on the old kernel.
Off: `x96_fastmerge474_off.txt` in Download, then restart the app (GCam compiles its shaders once). If the phone's compiler refused the text, the fallback of 217 puts GCam's own shader back (`compileFailedPutBack` in the
SABRE_QUAD line).

Also: the log line of 473 is right now. LMC's `readRegion` prints bytes below 16 with swapped digits, so 473 counted unchanged places as leftovers and wrote "NOT back to"; what it wrote into the library was right. The Bento-always-on
switch per lens, described in the notes of 473, was missing in that APK (built from an older smali); it is in now. His XML does not use it.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                           # only after a change in java/src: writes smali/
python3 build474.py XENIUS_X96_473_UNSIGNED.apk XENIUS_X96_474_UNSIGNED.apk apktool.jar       # needs ../X96_467, JDK, apktool 2.12.1
cc -O2 test/kernel474.c -lEGL -lGLESv2 -lm -o k && ./k native.glsl old.glsl new.glsl           # both kernels against double precision
python3 test/full474.py libgcastartup.so libold.so libnew.so                                  # GCam's whole merge program after the insertion code (x217gl.c of X96_281 built with -DX96_HOSTTEST and either text)
sh java/test/run.sh RamPatcher.java libgcastartup.so settings.xml 800
```
On Mesa's software GLES driver, 4 Bayer orders, 3 kinds of content, all options:
- weights equal within 6e-6; colour error against exact maths: as the old kernel in textured areas, about 8 to 20 times smaller on flat ones (rms 0.045 -> 0.006 of 1023).
- the whole merge program: colour differs by rms 0.003, at most 1.2 of 1023 levels; time per draw 60 -> 32 ms.
- with the off file: bit for bit the old result.
- lens clean-up: 14418 switches with the phone's print format, 0 wrong. Photo model: `values` ok. outsck / dexlayck / refck 0, tyck = the 3 old notes. Built twice, identical.

Not checked: the phone's GPU and its compiler, so the gain there is open. Compare "done toast" to `RGB_IN` / `final RGB`, and `mergeQuadFixed=1 ... compileFailedPutBack=0`.
