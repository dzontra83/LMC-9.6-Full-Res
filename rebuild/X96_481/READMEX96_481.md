# X96_481 — black and white patches on bright areas (rare): fixed

Parent **X96_480**. Owner, 25 Dec 15:04: towels photo with black and white patches (14:46:49, 85 mm, GR1); 15:37: "max effort to check photo and x96 again".

**Cause: our own highlight stretch** (X96_119 / 122, 1 Dec; YUV copy with shoulder X96_245). It lifts bright areas of the finished picture when the brightest 0.1 % (p) lies between 150 and 239 of 255, with the strength `(245 - p) / (p - 152)`, limited to 0.35 at the top only.
For p = 150 the strength is -47.5, for 151 it is -94: above 128 the curve goes down to black, then the negative gain wraps round to white. 152 (infinity) and everything above end at the limit and are fine.

Proof:
- Log line of the photo: `p99.9*1000+new=149912`. 150 x 1000 - 88 is what the formula gives for p = 150, to the last digit. All other logged values fit the good half of the same formula.
- The photo has no pixel between 150 and 249. 86 % of the direct neighbours of white are almost black. Grain in the dark patches is over 9, in equally dark areas beside them 1.2 to 3: a steep, falling curve.
- The curve run backwards gives the cloth back. The old library, run on that picture, makes the white patches again in 100 % of the places and returns 149912; the new one leaves it alone and returns 150000.

Not the cause: movement, GCam's tone mapping, the 85 mm rule of 477 (suspected in 480), the fast merge of 478 / 479, LUT, noise reduction. The rule of 477 can only have made p = 150 a little more likely.
How often: 1 of 217 photos in the logs here. Any lens, any mode, all builds since X96_122. The X9U line has the same library (it starts from X96_356; libtbin 133ede3d since 353), X200U_V2_1 has the same stretch (library not looked at): neither is fixed yet.

**Change:** the stretch starts at 152 instead of 150. 150 and 151 stay as they come, like 149. One immediate value in each of the three copies (`cmn w, #91` to `#89`): `libtbin.so` 0x28194 (final RGB, every photo) and 0x1d4f0 (YUV), `libx96cfa187.so` 0x11508 (YUV with shoulder). classes5: only the start line in the log.
The 85 mm rule of 477 is still out here (480); it is back in X96_482. No off switch (nothing else changes). Building the libraries from source again: `archive/rebuild/X96_281/tbin/rgbfix.h`, `tbin/tbin.c`, `native/cfa187.c` still have the 150; put 152 there.

```sh
python3 build481.py XENIUS_X96_480_UNSIGNED.apk XENIUS_X96_481_UNSIGNED.apk apktool.jar
python3 -B test/lib481.py OLD_LIBS NEW_LIBS      # the libraries' own ARM code for p = 0 to 255: old wrong for 150 and 151 only, new never; every other p byte for byte the same
```
Reproducible (built twice); only classes5 and the two libraries differ, 3 bytes in the libraries. outsck / dexlayck / refck 0, tyck = the 3 old notes. Other divisions in the finishing steps (tint, cast, noise reduction, clipped lights) read again: all guarded. Not checked: a real phone.
