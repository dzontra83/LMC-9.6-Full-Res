# X96_519: haze of the lens taken off by day, and enough light for people by day

Parent **X96_518**. Owner, 30 Dec 12:07, with four GR1 photos of the 85 mm and a log: "Something is off with 85mm in daylight". Two proposals with a preview of the first one; "Build 519" (12:23).
classes5: `X96Haze519` and `X96Face519` are new, one line each in `acquire.apply` (press), `acquire.rg` (last step), `acquire.zsl186` (light of the frames), start line. New library `libx96haze519.so`.

## What was found
The two street photos (11:37) are fine. The two of the Christmas tree (12:05) were taken against the sun: a grey veil over everything, black at 57 and 61 of 255 instead of 8, about 4 % of white.
- It is the same amount in both, although one photo got 11 times less light: real light in the lens, not a wrong black level.
- **GCam took none of it off.** Its report measures the haze (`DehazeAndDha: haze_points 7.4 14.8`) and then says `t0=0, t1=0`. That step is off in all 15 GR1 and SR photos at hand; in GR3 it is on from the second photo in a row (what turns it on
  there was not looked for; LMC has a patch for that switch, `adr_AltGTMMode3`).
  Its other step for this ("stray light") is off on this phone in every photo: the setting "Stray Light fix" of LMC, or the library in use, takes the branch out (`adr_stray_light_fix`). Neither of our settings files has that key.
- Our own shadow curve of 154 makes the veil lighter still (black x 1.4). It runs on 85 and 14 mm (status 1), but not on the 35 mm (status -2: it does not know 8160 x 6128). Not touched, the owner decides.
- 12:05:10 had people in it, grainy and smeared: 1.92 ms where the viewfinder had 5.57. GCam planned that for a strip of bright sky (3.6 % of the viewfinder's picture over white even so), not for the faces. When it saw the frames it wanted 4.83 ms and
  made the photo 2.5 x brighter afterwards. The other five photos by day in that log got 1.0 to 1.56 x the light of the viewfinder.

## What is new
**1. Haze** (`native/haze519.c`), outdoors by day (`X96Sky505.outside`, at the press), 35 / 14 / 85 / 200 mm, all kinds of photos. The last step on the finished picture, before a LUT.
The darkest tenth of a percent of the picture tells how much veil there is; that much is taken off in linear light, with a soft end at black; colours keep their proportion, a fixed pattern of less than a level keeps smooth places free of steps.

| darkest places | what happens |
|---|---|
| under 30 of 255 | nothing, bit for bit the same |
| 30 to 52 | more and more |
| 52 to 91 | all of it, they end at 17; at most 4.8 % of white, at most 0.19 of the picture's middle brightness (asphalt, a grey wall) |
| over 91 | less and less, nothing from 126 on: fog, only sky, nothing dark to measure by |

The two photos: 3.0 and 4.1 % of white taken off, within a few levels of the preview the owner had seen. The veil is not the same everywhere; right beside a very bright sky some of it stays.

**2. People by day** (`X96Face519`), normal mode, SR, GR1, GR3: with faces in the picture and no tap the frames get at least 0.85 of the viewfinder's light, but not more than 8 x the light of the dark frame that GCam takes for the sky (street photos
have 6 to 9), without such a frame not more than 2.5 x the plan. Longer shutter up to 20 ms, then ISO. 12:05:10: 1.92 -> 4.74 ms, the dark frame stays at 0.93. How bright the photo gets is still up to GCam.
Price: where GCam wanted the sky darker than that, a little more of it can burn. HDR+ Enhanced as before, it takes long frames anyway.

## Log and off files
```
X96_519 haze of the lens: the darkest places were at 61 of 255, 4.12 % of white taken off, 99 % of the picture; 180 ms (off: x96_haze519_off.txt)
X96_519 haze of the lens: none, the darkest places are at 7 of 255; 9 ms
X96_519 by day, faces: 1; the frames get 4.74 instead of 1.92 (viewfinder 5.57, dark frame 0.93; ms at ISO 50; off: x96_dayface519_off.txt)
```
Off: `x96_haze519_off.txt`, `x96_dayface519_off.txt` in Download.

## Build and checks
```sh
python3 build519.py XENIUS_X96_518_UNSIGNED.apk XENIUS_X96_519_UNSIGNED.apk             # clang and ld.lld (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                 # for both APKs, then:
python3 verify519.py SMALI5_518 SMALI5_519 GCAM_SMALI... [photo.jpg ..]                 # whole photos on the phone model
python3 test/native519.py libx96haze519.so [photo.jpg ..]                               # the finished ARM code, through ../X96_516/test/arm2c.py
```
Built twice, the same file; one file changed, one new. outsck / dexlayck / refck 0, tyck = the 3 old notes. Fields, starting values and code of the 75 old classes as in 518 but for the four methods above.
- `verify519.py`: in the evening, indoors, without faces, after a tap, HDR+ Enhanced, switched off: call for call as in 518, SR, GR3, GR1, four lenses; the plans of the five other photos of 30 Dec frame for frame; people by day in all three modes on four lenses;
  the haze step through the compiled classes: order, off file, front camera, lamps, evening, library missing, no second thread.
- `native519.py`: against exact numbers within the pattern (mean 0.01 of a level), nothing written beside the picture, the halves in any order, no jump from clear to fog. The owner's four photos: the street bit for bit the same, the tree as above.
- Not tested on the phone when this was written.
