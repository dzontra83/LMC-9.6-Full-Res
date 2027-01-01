# X96_529: the light changed during the burst, and hair was burnt for it

Parent **X96_528**. Owner, 1 Jan 2027 06:50, 528 beside Ray: "Ray still only more natural in hat and beard"; 07:15, of three pictures: "Just 2": the beard repaired, the colours of the hat left as they are.
classes5: `X96Base529` is new; `X96Dark483.choose` and `release`, `X96Light521.press` (one call each), the start line. `libx96light521.so` exchanged, the name stays. GCam's file stays as it is.

Off (file in Download): `x96_burnt529_off.txt`, both parts.

## What was wrong (photo of 1 Jan, 06:37:38, GR1, 85 mm)
The brightest hair and the top of the nose were flat cream patches with hard edges.

| Frame of the burst | 1/4 | 1/4 | 1/2 | 1/2 | 5th, regular | 6th, regular | later ones |
|---|---|---|---|---|---|---|---|
| its light against its exposure (log) | 0.82 | 0.82 | 0.82 | 0.83 | 0.83 | **1.00** | |
| full places in the middle of the picture (GCam's report) | | | | | 0.22 % | **1.06 %** | 1.05 to 0.85 % |

The light got 20 % more between the 5th and the 6th frame, most likely the TV. 483 counts what is over white in the darkest frames: 0.053 %, so 528 said "glitter at most" and took a regular frame as the reference, the one with more contrast: the 6th. There it was five times as much.
Of the other 47 bursts in the logs three change by more than 5 %: two in the street at dusk, where a dark frame is the reference anyway, and one with nothing over white.

On the desk, tonight's picture back in light and through GCam's finish (it gives his photo back to 1.4 levels): the places were at the limit of the RAW, and the light step of 521 lifts such places over their surroundings, which makes the edges harder.

## 1. The reference frame (`X96Base529.base`, `shares`)
Only when the light changed by more than 5 %, and not by day:
- Two regular frames are looked at. The one with less light is the reference when the other one has more than 0.02 % over its white, twice as much as it, and it is not blurred (contrast, measured at the same light, at least 0.6 of the other's).
- When both regular frames have more light than the dark ones, what is over white is what the regular frames say themselves. Then the rules of 483 and 528 decide as ever.

GCam's merge on the desk with this burst: 6 of 17 frames fit the 5th, 11 the 6th. No patches or borders; brightness of the merge within 1 % of the true light, in the deepest dark (under 2 % of white) up to 12 % more. Price, only in such a photo: a little more grain, and it is as bright as planned, about a quarter of a stop darker than with the 6th.

## 2. A softer end (`native/light529.h`, 5.)
For things only a little over white in the evening and indoors: peak under 1.3 times white, fading out up to 1.9. The top fifth of the shoulder is 0.6 times as steep.
- Tonight's beard with the same frames: steps of more than 12 levels from pixel to pixel 4.0 > 2.5 %, brightest hair 247 237 224 > 239 230 218.
- Strong lamps, the sun and everything by day: bit for bit as in 528. Weak lamps end 5 to 7 levels lower. In 14 of his evening photos at most 0.18 % of the picture changes by more than 3 levels.

## In the log
```
X96_483 6 frames (..): ..; X96_528 no lamp in it, glitter at most; X96_529 the light changed 1.20 times during the burst: number 5 has 0.054 % over its white, not 0.270 %; reference: number 5 of the burst, 1/1.0 of the light; ..
X96_529 the light changed between the dark and the regular frames: 0.270 % is over white, not 0.053 %
```

## The hat, left alone
Threads as sharp as Ray's. Ray's reds lie 6 to 8 degrees nearer to orange and its gaps are 1.3 times deeper. By day his camera shows the hat red (hue 24; ours under the lamp 37, Ray 45). Offered as number 3, not wanted.

## Build and checks
```sh
python3 build529.py XENIUS_X96_528_UNSIGNED.apk XENIUS_X96_529_UNSIGNED.apk              # clang, ld.lld, llvm-readelf (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                  # of both APKs, then:
python3 verify529.py SMALI5_528 SMALI5_529 SMALI2 SMALI4 GCAM_SMALI...                   # the phone model, 3 minutes
python3 test/light529.py XENIUS_X96_528_UNSIGNED.apk XENIUS_X96_529_UNSIGNED.apk [IMG.jpg ..]
```
- Phone model: 6000 made-up bursts as the rules in Python say; his burst gives his log line, then number 5 instead of 6; the jump before the regular frames; a blurred 5th frame; off; the same light in all frames, and SR, GR3, GR1 on three lenses: frame for frame as in 528.
- Light step: not asked for, the same as 528 bit for bit (lamps, sun, photos, GR1 and GR3). 521's memory check (address, undefined) with and without the softer end: 2661 checks each, 0 wrong.
- Built twice, the same file. outsck, dexlayck 0; refck and tyck the old notes only.

Not checked: a real phone.
