# X96_525: the last step of merge 1, made for quad frames

Parent **X96_524**. Owner, 31 Dec 06:31: "to crank down merge 1 steps into Google code, maybe it can be upgraded". Merge 1 is GCam's Sabre, the merge of GR1.
classes5: `X96Res525` is new, `X96Learn524.press` is repaired, one call each in `acquire.apply` and `X96Soft496.y`, the start line. `libx96res525.so` is new. GCam's file stays as it is.

Off (file in Download): `x96_res525_off.txt`. It is asked at every press of the shutter.

## 524 crashes, this one does not
`X96Learn524.press` kept its lock in v5, the second half of the 64 bit number in v4. Android refuses such a class: the app would close at the first press of the shutter, and the off file does not help. In 525 the lock has v6.
`tools/dex/tyck.py` had said it, among old notes. `build525.py` now stops at any note but the three old ones in `crg212`.

## Merge 1, step by step
Run on a desk with GCam's own code (merge, last step, finish): 13 pieces of the owner's photos turned back into bursts of quad frames, with the noise of his sensor, so the right picture is known.

| Step | Found |
|---|---|
| Lining up the frames | off by 0.02 pixel; nothing to gain |
| How wide each frame's pixels are spread | GCam's widths are the best ones; nothing to gain |
| Which frames count at a place | works: a thing that walks through a still scene keeps 1 frame, what stands still keeps all; left alone |
| **Last step, places with under 4 frames** | **wrong for quad, see below** |
| Noise told to the finish | GCam's own model of the merge is off by 1.35 to 1.6 for quad, the sensor is cleaner than its profile by 1.4; the two cancel out, left alone |

GCam does not trust places with under 4 frames. It takes away two of the three merged colours of every pixel there and makes them again out of the neighbours, with a demosaic for an ordinary Bayer sensor. In a quad frame the neighbour has the same colour. So moving people, cars, twigs, water and fireworks get soft, with green, pink and yellow edges.

## What it does now (`native/res525.h`), only for quad frames, only where few frames fit
1. GCam's Bayer demosaic is left out. The merge itself is made for quad and has all three colours at every pixel.
2. The brightness stays as merged, the colour is made new out of the neighbourhood. Fully up to 3 frames, fading out up to 6. Where one rule cannot tell the colours (sparks, little lights of many colours) the merged ones stay. Burnt pixels are not touched.
3. The finish is told 1.1 (day) to 1.3 times (little light) more grain there, so moving things look like what stands still around them.

What stands still (6 frames and more) is bit for bit as before. SR, GR3 and 12 MP photos too.

## Numbers
Off from the right picture, compared with 524:

| Frames that fit | brightness | colour | grain | strong detail |
|---|---|---|---|---|
| 1 | -15 % | -46 % | -9 % | +29 % |
| 2 | -21 % | -46 % | +7 % | +34 % |
| 3 | -24 % | -44 % | +7 % | +33 % |
| 4 | -10 % | -33 % | -23 % | -1 % |
| 5 | -5 % | -18 % | -11 % | 0 |
| 6 and more | the same | the same | the same | the same |

Worst single piece: brightness +3 % (a nearly black kitchen, 3 frames), colour -3 %.
Drawn fireworks and coloured lights, 1 to 3 frames: colour 24 to 42 % less off, brightness 18 to 19 % less off, the colours keep 98 to 100 % of their strength.
A thing that walks through a still scene, GCam itself decides which frames fit: inside the thing brightness 10 to 18 % less off, colour 18 to 39 % less off, around it no change.

## The project the owner asked about, 31 Dec 08:46
github.com/matthew777777/lucas-kanade-burst-sr, the merge of the RawLens camera (Apache 2.0, made for Bayer sensors).
- **Taken over:** the idea to make the colour new where frames are missing. Written here from scratch, none of its code is used.
- **Tried, not taken:** its correcting step (compare the result with every frame, put back what is missing) on top of merge 1, 8 pieces, all frames. Better for twigs and a facade by day, worse for the other six (people, cat, town, sweater, sign, hedge). On average brightness 29 to 40 % and colour 68 % farther off, more grain. Plain sharpening did not do better.
- **The whole merge** is no option: it is for Bayer, and its own figure of 8 s for 16 frames of 12.5 MP on an Apple M1 would be about half a minute for our photos.

## Cost
50 MP on one core of the desk: 0.07 s when nothing moved, 0.2 s with a tenth of the photo, 0.5 s with a third, 1.7 s with all of it. The phone shares it among GCam's threads; the log says the real time.

## In the log, after every GR1 photo (this one is from the desk)
`X96_525 merge 1: 16 frames, 768 x 576; fewer than 4 fit (something moved) in 16.0 % of the photo; colour made new in 22.1 %, 39 ms`
GCam's own "Average merge factor" gets a little lower in photos with moving things; that comes from point 3.

## How it gets in (`native/res525.c`)
The one call of the last step (0x348cdd4) goes through four words of a block that never runs (0x3496bc8). 46 words are checked first. Another library, a Bayer frame, switched off, no memory: GCam's own way.

## Checked
- `test/check525.py APK`: GCam's last step in the ARM64 interpreter with the library of the APK. Switched off and for the four Bayer patterns bit for bit GCam's; quad: exactly the picture `res525.h` makes, places with 6 frames and more bit for bit as before; registers, stack, memory; 17 cases of a changed word or no write access: nothing changed. Six threads make the same picture as one, no races.
- `verify525.py`: whole photos frame for frame as in 524 (SR, GR3, GR1; 35, 85, 14 mm; evening, HDR+E, day), both classes with everything that can go wrong on the way.
- Built twice, the same file. dex checkers: 0 problems.
- **Not tested on a phone.** That goes for 524's taught exposure too, which is in here.
