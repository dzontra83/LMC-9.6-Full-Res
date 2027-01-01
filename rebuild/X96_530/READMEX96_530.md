# X96_530: bright hair under lamps, not burnt and not lifted to white

**Replaced by [531](../X96_531/READMEX96_531.md) and [532](../X96_532/READMEX96_532.md).** On the phone only the part with the highlights ran. The darker reference frame failed at every photo (`IllegalAccessError`), which left the photos as in 529.

Parent **X96_529**. Owner, 1 Jan 2027 07:56, a photo with 529: "529 beard". The hard edges were gone, but the top of the beard was nearly white and flat. 08:01, to both changes below: "Yup".
classes5: `X96Bright530` is new; `X96Dark483.release` (two calls), `X96Soft496.y` (one), the start line. `libx96cfa187.so`: `native/ae530.c` in place of `ae528.c`. GCam's file stays as it is.

Off (file in Download): `x96_bright530_off.txt`, both parts.

## What was wrong (07:54:47, GR1, 85 mm)
1. **The highlight step of 496.** It lifts the highlights when the brightest 0.1 % of a photo (p) is under 240 of 255, up to 245. What is bright somewhere in the picture decides, here the TV:

| | TV | p | 496 | hair, brightest 1 % |
|---|---|---|---|---|
| 528, 06:37 | bright | 246 | off | 246 235 221 |
| 529, 07:54 | dark | 215 | **215 > 237** | **253 245 238** |
| the same without 496 (worked back from the photo) | | | | 247 238 230 |
| Ray, 06:41 | bright | | | 241 230 214 |

   Of his lamp photos marked "good" four had no lift, three had one. The check of 529 used the morning's photo, where 496 had not run.
2. 0.025 % of the photo was over the white of the regular frame that 528 takes as the reference when there is no lamp in the picture. That much hair is burnt.

## 1. The highlights (`X96Bright530.stretch`)
In a room under lamps (`X96Calm528.lamp`, in parts as there), SR, GR3 and GR1: p goes up to 215 only, with p = 215 and more nothing is done. 496 itself is not changed, it is told a higher p.

| p | 180 | 195 | 200 | 206 | 212 | 218 | 230 |
|---|---|---|---|---|---|---|---|
| 529 | 190 | 210 | 217 | 225 | 233 | 241 | 245 |
| 530 | 190 | 210 | 215 | 215 | 216 | 218 | 230 |

## 2. The reference frame (`X96Bright530.base`, `keep`, `native/ae530.c`)
When 528 says "no lamp in it" and more than 0.01 % is over the white of the regular frame that was chosen: the photo is laid on the sharper of the two frames with about half the light, if it holds everything (under 0.003 % over its white) and is not blurred.
GCam would then plan a darker white and even the room out. Its lower limit for the white is 0.9 of the reference frame's; that limit is raised by the ratio of the two frames, so GCam plans as on the regular one: same white, same room, 500's limit for faces and 528's calmer room as before.

In GCam's report the gain goes from 0.90 to 1.80. It uses gains up to 2.5 by itself in his photos.

On the desk, this burst through GCam's own merge and finish: away from the hair +0.2 levels against the regular frame, flat burnt places in the hair 3.1 > 0.4 %.

## In the log
```
X96_483 6 frames (..): ..; X96_530 0.025 % over white, bright hair or the like: laid on number 3, as bright as on number 6 (off: x96_bright530_off.txt); reference: number 3 of the burst, 1/2.0 of the light; ..
X96_485 room as GCam measured it on the dark frame, not under 0.0: ..              the plan was asked for; 0.0: no faces
X96_530 a room under lamps: highlights (brightest 0.1 % at 215 of 255) are not lifted (off: x96_bright530_off.txt)
```

## Build and checks
```sh
python3 build530.py XENIUS_X96_529_UNSIGNED.apk XENIUS_X96_530_UNSIGNED.apk              # clang, ld.lld, llvm-objcopy, llvm-readelf (LLVM 18); no JDK, no apktool
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                  # of both APKs, then:
python3 verify530.py SMALI5_529 SMALI5_530 SMALI2 SMALI4 GCAM_SMALI...                   # the phone model, 4 minutes
python3 test/native530.py libgcastartup.so libx96cfa187.so                               # the plan
```
- Phone model: 6000 made-up bursts and every level of the highlights as the rules in Python say; his bursts of 07:54 and 06:37; faces; a lamp, glitter under 0.01 %, a big bright thing, blurred dark frames, off, the street, by day: frame for frame as in 529. SR, GR3, GR1 on three lenses too.
- Native part: 528's own 19 checks on it; 2000 photos on a darker frame planned as on the regular one; 2000 without the request bit for bit as in 528. GCam's exposure step is played there as its report describes it, it is not GCam's own code.
- That a plan of ours reaches the photo: in six photos of his logs the finish got exactly the ratio our step had set.
- Built twice, the same file. outsck, dexlayck, refck 0; tyck the three old notes.

Not checked: a real phone. First photo to look at: is it as bright as with the off file?
