# X96_523: the tone curve reaches white without a jump, the sun with a small core and a soft warm glow

Parent **X96_522**. Owner, 30 Dec 15:00: "I really want to find root cause of those burnt sun and light sources, why are they appearing as they are. I need permanent fix [..], not patches for every scene"; 19:48: "Look at ray and RawR sun, excellent".
classes4: LMC's `RamPatcher.setToneCurve`, one call. classes5: `X96Top523` is new, `X96Light521` (tell, sun, data), `X96Fine507.go` (five lines around one call), the start line. `libx96light521.so` and `libx96fin507.so` exchanged, the names stay. GCam's file stays as it is.

| Part | Off (file in Download) |
|---|---|
| 1 The top of the tone curve: every lens, every mode | `x96_top523_off.txt`, then start the app again |
| 2 The sun, by day | with the light of 521: `x96_light521_off.txt` |

## The cause of the hard borders
**The tone curve in the settings has 17 points. LMC writes all of them into GCam's library, but only 16 arrive.** The last one, white, is a number in GCam's code (`0x5a9f790`: 1.0). The owner's curve ends with 0.825, 0.86 and **0.89**. GCam goes from 0.86 straight up to 1.

GCam draws with 1.25 x these points - 0.25 x a second curve (`0x1966f30`), and with a spline through them:

| Brightness of the tone mapped picture, 16ths | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|
| GCam's own curve, of 255 | 213 | 226 | 237 | 247 | 255 |
| **the settings, as GCam gets them** | 183 | 194 | 204 | 212 | **255** |
| 523 | 183 | 196 | 211 | 230 | 255 |

The last step is five times the one before. The spline makes a shelf in front of it: the slope of the finished table falls from 0.52 to 0.20 and then climbs to 3.7. So everything bright is pressed to one grey, 206 to 218 of 255, and what is the least bit brighter jumps to white: a hard, ragged border around the sun, lamps, clouds.

- In 14 of his daylight photos 5.0 % of the picture on average lies at 206 to 212 and 6.4 % at 212 to 218, but only 1.8 % at 224 to 230. RawR and Ray fall evenly there.
- **The desk gives his photo back.** RawR's photo of 14:24 (its picture is the light of the RAW with a plain sRGB curve) through GCam's own finish with the settings of his GR1 photo of 14:17:15; light, lens shading and the tint of the glow fitted:

| px from the sun's middle, of 8160 | his photo | desk with his curve | desk with GCam's own |
|---|---|---|---|
| 300 | 253 253 251 | 253 252 250 | 255 255 254 |
| 400 | 244 238 230 | 245 242 237 | 255 254 251 |
| 500 | 237 229 218 | 232 226 218 | 255 250 242 |
| 600 | 220 209 195 | 221 212 201 | 253 245 235 |
| 700 | 215 203 188 | 214 204 191 | 250 240 228 |
| 950 | 205 194 179 | 208 196 179 | 239 228 215 |
| average difference, 250 to 950 | | **2.3 levels** | 25.7 |

The desk of 521 and 522 had GCam's own curve, so the ragged border never came out there. The merge has no part in it.

## 1. The top of the curve (`X96Top523`)
The points go through `top()` before LMC writes them. What GCam draws with has to bend evenly: from the highest point on that allows it, steps that change with the square, the last one 0.3 to 2.2 times the last one that stays, white at 1. For his curve: 0.785 > 0.791, 0.825 > 0.848, 0.86 > 0.916, all others as set.
A curve whose last step is no more than 1.6 times the one before stays as it is, GCam's own for one. Whatever curve is set later goes through the same rule.

Four of his daylight photos as they would be (our lift of the highlights, 496, taken back, the new top, the lift again): brightness of the whole photo -3 to +1 levels. Clouds get their shape back; the very top is up to 10 levels brighter, light skies below it up to 8 darker.
Lamps in the evening: the middle of a warm lamp 247 / 241 / 224 instead of 233 / 227 / 212, no grey disc any more.

## 2. The sun (`native/light523.h`, SUN_..)
RawR and Ray took the same view with nearly the same exposure (1/15200 s ISO 53, 1/10000 s ISO 50, our GR1 1/13200 s ISO 52). Not the capture, the drawing makes the difference. By day, a light more than 1.3 times over white, fully from 2 times on:
1. Its peak reaches far into the sky (/ e at 0.35 of the width), so the glow falls evenly and has no ring.
2. Light counts up to 4 times white (2.5 for lamps): red and blue still go on where green is at the RAW's limit, so the white core gets small.
3. The shoulder starts at 0.6, three quarters of it with one factor for all three colours, to white only at the top: the glow keeps the colour of the light.
4. The sky beside the sun is up to 10 % calmer, / e at 0.16 of the width. Not with a white sky (a tenth to a third of the photo over white).
5. The cloud step (507) took 45 % of the warm colour out of everything bright, the glow too. Beside the sun now half of that, all of it from a third of the width on.

| On the light of 14:17:15 | white (250 and more) across | 400 px beside the middle |
|---|---|---|
| as it is now | 666 px | 245 242 237 |
| 523 | 462 px | 232 216 199 |
| RawR 14:24 | 440 px | 230 215 196 |
| Ray 14:42 / 14:43 | 360 / 124 px | 255 244 227 / 246 220 194 |

Without a sun or another strong light in the photo, and in the evening, the light step is that of 522, bit for bit. The ground stays as bright as GCam makes it.

## In the log
```
X96_523 tone curve of the settings: its last point never gets into GCam, white is always 1000. The points before it, now without a jump: 574 635 690 740 785>791 825>848 860>916 (off: ..)      at the start of the app and with every change of lens
X96_523 light, numbers: cut by .. values, .., sun 1000/1000, sky beside it x900/1000, small picture 2040 x 1532
X96_523 light, settings: 0:44800000 4:44800000 ..                 GCam's settings of the finish, 566 words, those that are not 0
X96_523 light, line 0 from 1626 389: 7fff7fff ..                  the light to the right (0), down, left, up (3) of the middle of the brightest light, 18 places each
```
The last two after every photo with a lamp or the sun in it, about 8 KB. `python3 test/lines523.py x96.txt` makes tables of them: with them the same finish can be run on a desk with the phone's own settings and RAW light.

## Build and checks
```sh
python3 build523.py XENIUS_X96_522_UNSIGNED.apk XENIUS_X96_523_UNSIGNED.apk             # clang and ld.lld (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                 # classes4 and classes5 of both APKs, then:
python3 verify523.py SMALI5_522 SMALI5_523 SMALI4_522 SMALI4_523 GCAM_SMALI...          # the phone model
python3 test/finish523.py XENIUS_X96_523_UNSIGNED.apk [IMG.jpg ..]                      # GCam's finish with ours in it; gcc, numpy, opencv
python3 test/top523.py [17 points]                                                      # a curve as GCam draws it, before and after
cc -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=all -o host523 test/host523.c -lm && ./host523
```
Built twice, the same file; four files changed (classes4, classes5, the two libraries). outsck / dexlayck / refck 0 for both class files, tyck = the 3 old notes in classes5, and in classes4 the 4 that LMC's own code always had.
- `verify523.py`: SR, GR1, GR3 frame for frame as in 522. LMC's writer of the curve run in the phone model: the 17 points go to the same places, the top without a jump; with the off file as set. 300 made-up curves the same as the rule in `test/top523.py`; a curve that needs nothing is handed back as it is.
- `finish523.py`: with the owner's curve, all right. White around a sun by day: 6016 places as it is, 7586 with the new top alone, 4102 with the sun step; the ground 94.0 -> 93.3. GR3's yellow ring 19623 -> 0 places, black screen with stains 25 -> 0 levels, as in 522. Three photos at once = each alone. Three photos of the owner turned back into light: the one without anything over white the same bit for bit.
- The sun of 14:17:15 once at the full 8160 x 6120 with the grain of a merged frame (7 minutes): white 454 px across, no ring, no step in the glow. The faint coloured spot left of it is a halo in the clouds, in RawR's photo too.
- `host523.c`: with the compiler's memory and arithmetic checks, 300 pictures, 0 wrong.
- Time (this computer): the light step 85 -> 175 ms with a sun in the photo, as before without one.

**Not known yet:** nothing of this has run on a phone. The light of the desk comes out of RawR's JPEG, which is cut at white, so how far the real sun goes over the RAW's limit is assumed; the new log lines will tell.
