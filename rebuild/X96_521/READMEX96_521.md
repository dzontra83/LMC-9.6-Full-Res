# X96_521: lamps, the sun and bright windows without burnt patches

Parent **X96_520**. Owner, 30 Dec 15:00: "I really want to find root cause of those burnt sun and light sources, why are they appearing as they are. I need permanent fix in merge, not patches for every scene."
classes5: `X96Light521` is new; one line in `acquire.apply`, the start line, two lines in `X96Soft496.y`. New library `libx96light521.so`. GCam's file stays as it is.

## What was found
GCam's own finish was run on this computer (`test/finish`). It gives the owner's lamp photo of 29 Dec 19:55:06 again, flat patches included. The way of the light:

| step of GCam | lamp on the wall, GR1 | sun, 14:17:15 GR1 / 14:18:27 GR3 |
|---|---|---|
| RAW of the frame the photo is laid on | green reaches its limit first; red could go on 1.58 times, blue 2.56 | the same, red 2.25, blue 1.71 times; the disc: all three |
| merge | a darker frame is compared with that burnt value, differs, is thrown out | same |
| colour step | takes the place for white, pulls its colour to grey | same |
| local tone mapping | up to 1.45 times white, nothing cut yet | same |
| haze step, `highlight_scale` | wants 0.70 to 0.72, so that the brightest colour fits. **Its floor is 0.78: red, green and blue are cut at white one by one** | wants 0.69, gets 0.78 |
| shadow levels | cut again | 1.27 times / 1.5 x 1.14 times more, **cut again** |

- **That cut is the patch.** Red ends first, then green: orange light turns yellow, then white, at a sharp line. It needs no burnt RAW: a made-up lamp of 0.15 of the RAW's limit is cut too. So underexposing doesn't help.
- **Why GR3 looked better with lamps:** there the haze step wanted 0.89 to 1.05, over the floor.
- Lowering the floor would not do: it goes by percentiles of the whole photo, a small lamp isn't in them.

## What is new
One rule, inside GCam's finish, right behind these two cuts, on its small picture (a quarter wide, linear light). SR, GR1, GR3, HDR+ Enhanced, every lens. `native/light521.h`:

1. Where green is at the limit of the RAW it is carried on from red and blue, with the colour of the light around the place.
2. Both steps are followed without their cuts. Where the brightest colour goes over white, the light is bent over a soft shoulder: half with one factor for all three colours (keeps the colour), half colour by colour (goes to white, as on film).
3. How far it is bent goes by a smooth map of the brightest place nearby. **Nothing over white nearby: not touched, bit for bit.**

- Sparkles (under 2 % of the window around them) stay white and leave their surroundings alone.
- The lift of the highlights of 496 is left out when more than 0.1 % of the photo was over white. It would push the light back to the top.
- The full size picture, the sharpness and the HDR gain map are GCam's as before.

`native/light521.c` leads six calls inside GCam's library through itself, in memory, at the first press of the shutter. 45 words of the library are compared before; one other word, and nothing is changed.

**Limit:** where all three colours are burnt (the disc of the sun, the bulb itself) nothing can be brought back. It stays white, with a soft edge. Filling it from the darker frames would be a change of the merge itself.

## Log
```
X96_521 light: GCam's finish goes through us now: 1                                            once, at the first press
X96_521 light: nothing goes over white, the photo is as in 520; 41 ms
X96_521 light: 0.99 % of the photo was over white, up to 1.98 times, brought back without a cut; green carried on in 17090 places at the limit of the RAW; 98 ms (off: x96_light521_off.txt)
X96_521 light, numbers: cut by the highlight scale 2864 values, shadow step x1177/1000, RAW colours 1, small picture 2040 x 1536
X96_521 light: this photo did not come through here, it is as in 520 (calls 0, left out at 0)
```
Calls: a bit for each of the six (21 = finish with integers, 42 = half floats). Left out at: the list in `light521.c`.
Off: `x96_light521_off.txt` in Download, then close the app.

## Build and checks
```sh
python3 build521.py XENIUS_X96_520_UNSIGNED.apk XENIUS_X96_521_UNSIGNED.apk             # clang and ld.lld (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                 # for both APKs, then:
python3 verify521.py SMALI5_520 SMALI5_521 GCAM_SMALI...                                # the phone model
python3 test/finish521.py XENIUS_X96_521_UNSIGNED.apk [IMG.jpg ..]                      # GCam's finish with ours in it; gcc, numpy
cc -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -o host521 test/host521.c -lm && ./host521
```
Built twice, the same file; one file changed, one new. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `finish521.py`: a changed word or refused memory: no, and nothing changed (52 cases). Switched off = GCam alone. Lamps from 0.15 to 4 times the RAW's limit: yellow patches of up to 19000 places gone. Three photos at once = each alone. Memory given back.
- Photos of the owner, turned back into linear light, GCam now against new: seven of 30 Dec without the sun the same bit for bit. Lamps of 29 Dec soft, the wall's texture back; the white core of the sun about half as wide.
  A JPEG has no light any more where it was cut, so in the lamps and the sun it was made up (a smooth hill). How bright they really are over white, the log of the first photos will say.
- A whole photo of 50 MP: 2.7 % more work than GCam's finish alone, about 0.1 s.
- `verify521.py`: photos frame for frame as in 520; loading, switching, log, 496.
- Not tested on the phone when this was written.
