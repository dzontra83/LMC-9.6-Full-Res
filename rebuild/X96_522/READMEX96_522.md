# X96_522: lamps in GR3 too, one even colour across a lamp, no colour stains on a black screen

Parent **X96_521**. Owner, 30 Dec: 521's photos of 17:03 to 17:53 (16, GR1 and GR3), and at 18:22 "And fix the color blotches on tv under the lamps on both GR3 and Gr1".
classes5: `X96Light521` (press, tell), the start line. `libx96light521.so` exchanged, the name stays. GCam's file stays as it is.

## What 521 did on the phone
All 16 photos went through it, 14 to 63 ms each, no crash. GR1: the lamps' light on the wall is soft, the plaster is back. Left over:

| seen | why |
|---|---|
| GR3, 17:52:42: the spot under the lamp still a flat white patch, 230 / 227 / 219 | GR3 lays the photo on a bright frame and takes the light over that frame's white from a dark one (Bento, 1.7 to 2.4 times as far). GCam's small picture has no room for that: **all light over 0.9 of the bright frame's white is pressed together 8 times**. Nothing is burnt and nothing goes over white, so 521 saw nothing to do. It also did not know GR3's scale, so it left the RAW colours out (`RAW colours 0`) |
| shop lamp, 17:13:14: greenish at its rim, pinkish in the middle, and a bit dull | green is at the limit of the RAW in the middle and was carried on with the colour of the other lights nearby, not its own. And the local peak went by single places, so a thin bright line at the rim made the whole lamp darker |
| the black TV: green, red and brown stains, GR1 and GR3 | its light in the RAW is no more than the **read noise** (0.9 to 1.35 times; walls 4 to 9 times). There the sensor can't tell colours: what is left is noise and the error of the black level, 0.2 of a step. The tone mapping lifts it 5 to 15 times |

## What is new (`native/light522.h`)
1. **GR3:** its scale is read from GCam's colour step (`s0`), the pressed light is spread again to what the RAW says. In the evening it gets a quarter more room under white: a wall lit by a lamp is not white.
2. **A colour at its limit** (red and blue now too) is carried on with the colour of the light itself, brought in from its own rim.
3. **The local peak** is one that an area reaches, not a single line.
4. **Dark places**, only in the evening and indoors (over 8.0e8 ns x ISO, the limit of 497 and 501): where the RAW's light is no more than its noise, the colour is taken from all the dark places around, as far as these have any. What is nearly black in the finished photo too fades to grey. The brightness stays. The noise comes from GCam's own noise model of the photo.

- A brown cupboard, a tree at night, the wall beside the lamp have more light in the RAW or in the photo. They keep their colour.
- **By day** nothing changes in GR1 and SR where nothing goes over white, bit for bit. In GR3 only light over the bright frame's white changes: the sun, clouds beside it.
- **Night skies** become neutral black too where they were teal or violet from noise.

## Log
```
X96_522 light: GCam's finish goes through us now: 1                                            once, at the first press
X96_522 light: nothing goes over white; dark places without colour noise: 23.6 % of the photo; 41 ms (off: ..)
X96_522 light: 0.99 % of the photo was over white, up to 1.98 times, brought back without a cut; 17090 places at the limit of the RAW carried on; dark places without colour noise: 23.6 % of the photo; 98 ms (off: ..)
X96_522 light, numbers: cut by the highlight scale 2864 values, shadow step x1177/1000, RAW used up to 1708/1000, pressed light of GR3 spread in 0.19 % of the photo, small picture 2040 x 1536
```
RAW used up to: 1000 in GR1 and SR, more in GR3, 0 = the RAW colours were left out.
Off, in Download, then close the app: `x96_light521_off.txt` all of it, `x96_dark522_off.txt` only the dark places.

## Build and checks
```sh
python3 build522.py XENIUS_X96_521_UNSIGNED.apk XENIUS_X96_522_UNSIGNED.apk             # clang and ld.lld (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                 # for both APKs, then:
python3 verify522.py SMALI5_521 SMALI5_522 GCAM_SMALI...                                # the phone model
python3 test/finish522.py XENIUS_X96_522_UNSIGNED.apk [IMG.jpg ..]                      # GCam's finish with ours in it; gcc, numpy
cc -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -o host522 test/host522.c -lm && ./host522
```
Built twice, the same file; two files changed. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `verify522.py`: SR, GR1, GR3 frame for frame as in 521; by day only the light is switched on, in the evening the dark places too, each with its off file.
- `finish522.py`: a changed word or refused memory: no, and nothing changed (54 cases). A GR3 lamp of 1.58 times the main frame: yellow ring of 19600 places gone. A black screen with stains of 30 levels: 0, the brown cupboard beside it the same. Three photos at once = each alone. Memory given back.
- Photos of the owner, turned back into linear light: seven of 30 Dec by day the same bit for bit. GR3 17:52:42: the patch 239 / 237 / 232 of one level is now a hill, 214 to 240 / 233 / 222. The TV in all four photos red = green = blue.
- `host522.c`: with the compiler's memory and arithmetic checks, 0 wrong.
- Time: the light as in 521, the dark places about as much again.

**New in the desk tool:** the haze step measures now as on the phone (a zero in its settings meant a fixed 0.78 before), or takes the numbers of a photo's own report (`SCALES`). The GR3 photo comes out within 5 to 9 levels of the real one.
**Not reproduced here:** the pinkish middle of the shop lamp itself. The rule is right for it, the phone has to show it.
