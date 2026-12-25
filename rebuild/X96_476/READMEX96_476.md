# X96_476 — GR1: 16-bit frames go to the graphics chip without GCam's copy pixel by pixel

Parent **X96_475**. Owner, 25 Dec 07:48: can GR1 be as fast as GR3. His log of 475 (25 Dec 09:06 to 09:08, 10 photos, all saved) with the timer:

| | merge (last frame given to frames released) | during the merge |
|---|---|---|
| GR1, 8 photos | 5.0 to 5.8 s cool, 5.7 s at 32 C, 6.6 s at 34 / 35 C | 70 draws (4 a frame), about 0.3 s a frame; GCam's thread "sabre" uses 0.95 to 1.05 cores all the time, nobody else works |
| GR3, 2 photos | 3.4 and 3.6 s at 34 C | 51 draws in 0.7 s, then 5 to 6 cores |

Merge time x clock of the big core is nearly the same for the eight GR1 photos (3.8 GHz: 4.5 to 5.0 s, 2.6 GHz: 6.2 s). So GR1 waits for one core, not for the graphics chip; that is why the shader of 474 gained nothing.

## What that core does
`CreateBayerInput` (sabre_input.cc, `0x34a78bc`), once per frame. 10-bit raw is uploaded straight from the frame. 16-bit raw (ours in GR1) goes through a loop at `0x34a7ae8` that calls `width()` and `GetPixel(x, y)` for
every pixel: 49.3 instructions a pixel (counted in the emulator), 2.5e9 for 8192 x 6144, 4.2e10 for 17 frames, into a new cleared buffer of 100 MB.

## Change
`test/input476.S`, 54 instructions in the place of the loop (`0x34a7a88` to `0x34a7b60`): no gaps between the rows -> GCam's own upload gets the frame itself; gaps -> fast copy. `glFinish` before frames 0, 4, 8, 12, 16, so that
no more than 4 textures of 100 MB wait for the graphics chip (the slow loop had limited that until now; the frame number is still in x27 of the caller).
`X96Fast476.go()` in `sq217` (session start, first GR1 photo): written into the loaded library once, before its first merge, with LMC's own writer (as 469). He uses the library J0qZ96x, which is not here: the function, its caller,
the raw view, the upload and glFinish are compared by SHA-256 in the loaded file first; anything different -> nothing is written, the log says what.
Log: `X96_476 GR1 input: straight from the frame, ...` or `left as it is, ...`. Off: `x96_fastinput476_off.txt`, then close and open the app.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                       # only after a change in java/src: writes smali/
python3 build476.py XENIUS_X96_475_UNSIGNED.apk XENIUS_X96_476_UNSIGNED.apk apktool.jar   # needs ../X96_467, JDK, apktool 2.12.1
python3 test/host476.py libgcastartup.so 300                                              # unicorn, clang
```
Reproducible (built twice). Only classes5 differs. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `host476.py`: GCam's own function in an emulator, as it is and changed, 300 views (gaps, no gaps, steps, upside down, sizes from 1 pixel): the same bytes to `glTexImage2D`, registers, stack and memory in order.
- `java/test/Run476.java`: writer on the mapped library: right place only, once, off file, a changed byte in any place it relies on, library not loaded yet. ALL OK.
- Whole photos on the model of 472 (values, net, kept, plain): ALL OK. Lens switches: 2718, 0 wrong.

Not known: how long the graphics chip needs for a GR1 frame when the core no longer holds it up. Not checked: a real phone, and whether J0qZ96x has the same bytes there.

**Phone (log and photos of 25 Dec 09:22 to 09:24, 4 GR1 with 475, 4 GR1 and 2 GR3 with 476, all saved, no crash):** the code was written into his library ("straight from the frame", 0 to 1 ms), so J0qZ96x has the same bytes there.
- Merge: 475 5.4 to 6.5 s (up to 33 C), 476 5.3 to 5.4 s at 36 C, GR3 4.3 to 4.4 s at 36 C. Shutter to saved: 9.1 to 9.3 s, now 8.2 to 9.1 s, GR3 7.2 to 7.5 s.
- The core is now free 60 % of the time: it prepares 4 frames in about 0.4 s and waits 0.6 s for the graphics chip (glFinish). A frame takes the chip about 0.25 s, about 0.2 s of it the 50 MP draw of our merge shader. That is the next limit.
- Four pairs of the same places: detail and noise the same within the framing differences, period-4 step 0.13 to 0.18 px in both, no saw tooth.

**Two tests without a new build (log and photos of 25 Dec 09:49 to 09:52, indoors, 34 to 36 C), merge time:** normal 4.5 s (one GR1 photo), GR3 3.9 s. `x96_gpusplit239_off` + `x96_gpulow235_off`: 3.6 to 4.1 s, but the viewfinder
gets choppy while a photo is processed (owner, 09:59), so 235 / 239 stay. `x96_gr1r1240_on` (3x3 instead of 5x5 photosites): 2.8 to 3.7 s. So the merge shader is the biggest part of what is left.
