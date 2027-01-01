# X96_520: the 85 mm by day no longer flat

Parent **X96_519**. Owner, 30 Dec 13:14, with two photos of the 85 and two of the 35 mm from the same minutes: "85mm still goes overboard". 13:15, two more of the 85 mm: "These two were good, but probably darker scene".
classes5: `X96Tone520` is new; it stands in `acquire.rg` where `X96Lift154.apply` was called, one line at the press, start line. New library `libx96tone520.so`. 519's haze step had nothing to do with it, it found none in these photos.

## What was found
The 35 mm photo laid over the two of the 85 mm (the same tree, pine and lamp), levels of 255:

| 35 mm | 85 mm, 519 | 85 mm, 520 |
|---|---|---|
| 29 | 43 | 30 |
| 48 | 66 | 49 |
| 71 | 91 | 73 |
| 88 | 107 | 91 |
| 195 | 182 to 186 | 188 to 193 |
| 205 | 191 to 193 | 198 to 200 |

- **Two boosts at once.** Since 28 Dec 503 plans the shadows of daylight photos 20 of 255 lighter, on every lens. The 85 mm also has our old shadow curve of 154 (black x 1.4, 1.2 at 60). The 35 mm lost that one with 306: it knows only 8160 x 6144 and 8192 x 6144.
  That is 8 to 10 of the 14 to 19 levels.
- **The rest is GCam's own.** It planned the ground 3.9 and 3.4 times over the highlights there, 2.4 on the 35 mm (more street in its picture), and draws the two closer together. Its report says so itself: "midtones and highlights will desaturate and lose local contrast".
- **Why the other two were good:** they are dark scenes. Without 154 their shadows would be too black. So 154 can't simply be switched off.
- Detail and sharpness at full size: nothing to object to.

## What is new
85 mm, outdoors by day, 50 MP, normal mode (154 never ran in HDR+ Enhanced), SR, GR1 and GR3. `native/tone520.c` looks how much of the picture lies in the dark (mean of 1 - level / 80 under 80, before our curve):

| in the dark | what it gets |
|---|---|
| .190 and less (the two flat ones .17 and .18, the street of 11:37 .14) | the contrast of the 35 mm (`KNOTS`, from the pairs above), 154 not at all |
| .190 to .245 | a mixture |
| more (the two good ones .26 and .34) | 154 as before, bit for bit |

- With haze in it (12:05, the tree against the sun) a photo stays as 519 makes it.
- It goes out with 503 as the day ends, and is off when 503 is switched off.
- The curve works on the brightness, the three colours keep their proportion; a fixed pattern of half a level keeps the sky free of steps.
- Whites stay a little duller than on the 35 mm: more would need a curve so steep that it shows in clouds. By day the 85 mm is also planned 0.1 EV darker (231), not touched.
- 14 and 200 mm: they have both boosts too, left as they are.

Log: `X96_520 85 mm by day: contrast of the 35 mm instead of our shadow curve: 100 % (17 % of the picture in the dark, the darkest places at 4 of 255); 110 ms (off: x96_tone520_off.txt)`. 0 %: 154 as before. `X96_154 SHADOW_CURVE status=2`: the new curve.
Off: `x96_tone520_off.txt` in Download.

## Build and checks
```sh
python3 build520.py XENIUS_X96_519_UNSIGNED.apk XENIUS_X96_520_UNSIGNED.apk             # clang and ld.lld (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                 # for both APKs, then:
python3 verify520.py SMALI5_519 SMALI5_520 GCAM_SMALI...                                # the phone model
python3 test/native520.py libx96tone520.so [photo.jpg ..]                               # the finished ARM code, through ../X96_516/test/arm2c.py
```
Built twice, the same file; one file changed, one new. outsck / dexlayck / refck 0, tyck = the 3 old notes. The 77 old classes as in 519 but for the three methods.
- `native520.py`: against exact numbers within the pattern (mean 0.01 of a level, worst 1.1), nothing written beside the picture, lighter stays lighter, no steps in a blue sky. The owner's eight photos of the 85 mm: as in the tables. Our old curve was taken
  out of the finished JPEGs for that; on the phone it is not in yet at this point, so the numbers there can differ a little.
- `verify520.py`: photos frame for frame as in 519; who gets the new curve and who goes straight to 154 (other lenses, lamps, evening, off files, library missing).
- Not tested on the phone when this was written.
