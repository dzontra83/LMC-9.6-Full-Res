# X96_505: outdoors the sky keeps its clouds with the sun behind branches; 85 mm: 50 MP with the colour of DCG in daylight

Parent: X96_504. Owner, 28 Dec, with a tester's eight photos, log and chat ("Hdr looks weird", "Sky needs fixing definitely"): fix the sky outdoors, leave lamps and rooms as they are ("indoor already works ok"), so tell the two apart; and "12mp dcg has better WB then 50mp in wood logs".
Changed in the APK: classes5 (`X96Dark483`, `X96Tap500`, `X96Wb487`, `X96Sky505` new, one line and the start line in `acquire`) and `libx96cfa187.so` (`native/ae505.c` in place of `ae490.c`).
Off, as empty files in Download (then close the app): `x96_sky505_off.txt`, `x96_wb505_off.txt`.

## Why the sky was burnt
GCam plans on the viewfinder, where such a sky is burnt several times over, and all frames of the photo got the light of that plan. On the photo itself it then found the sky too bright and could not go back (its reports):

| Photo | sky too bright by | burnt | tester |
|---|---|---|---|
| 150619, 151129, 151142 (sun behind trees) | 1.9, 2.0, 2.5 | 2.4 to 3.4 % | "look at the difference", "Hdr looks weird" |
| 151839, 151857 | 1.0, 1.0 | 0.05, 0.2 % | "these look fantastic" |
| 31 photos of the owner, 24 to 27 Dec | 1.0 to 1.2 | | |

## What is new
- **Which place** (`X96Sky505`): outdoors by day = little light needed (under 1.2e9 ns x ISO as the 35 mm sees it) and the colour of daylight (red / blue of the viewfinder 0.95 or more). 146 logged photos: 27 of 29 outside are found, none under lamps or inside is taken for outside.
- **Outdoors, and the viewfinder shows something burnt:** one frame of the burst gets 1 / 1.75 of the light and one 1 / 3, by a shorter shutter, the same ISO. More than 1.2 % of the photo burnt in the regular frames: the first of them is the reference frame, over 3 % burnt there too: the second. Else a regular one, as before.
- **Ground:** not planned brighter than 12 times the photo's white. GCam's tone mapping lifts it by about 7 to 10 and made up for the rest by brightening everything.
- Not after a tap and not with a face in the picture. Lamps, rooms, evenings, DCG, GR3: frame for frame as 504.
- **85 mm, 50 MP, daylight** (by the colour of the light; nothing under lamps): camera's red x 0.98, blue x 0.96. The camera's own numbers say that DCG needs red x 1.05 and blue x 1.02 against 50 MP there, not 1.03 and 0.98 as measured under lamps. DCG stays as it is.

## Expected, GCam's own exposure code with the tester's numbers
| Photo | room for the sky | ground |
|---|---|---|
| 150619 | + 0.8 stops | the same |
| 151129 | + 0.8 | - 0.35 |
| 151142 | + 0.8 | - 0.45 |

GCam's tone mapping comes after that; how it looks can only be seen on the phone. The same places in another app's photo of that minute: its ground is 1.4 to 2.2 times darker than ours in 504, its sky 1.4 times brighter and less yellow (blue / green 0.91, ours 0.74 to 0.80). 505 brings the ground nearer to it, not the colour of the sky.

## Build
```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build505.py XENIUS_X96_504_UNSIGNED.apk XENIUS_X96_505_UNSIGNED.apk apktool.jar
```

## Checks here
- `verify505.py` (phone model, code from the finished APK): four lenses, normal and HDR+ Enhanced, three skies; off file, tap, face, warm lamp, white balance or shutter by hand, portrait, room by day, 32 evenings by chance: frame for frame as 504; lamp after outdoors; lost frames.
- `java/test/run505.sh`: the lamp photos of 486 word for word as with the class of 500, outdoor photos, threads (3000 photos), the 146 logged scenes (`scenes.txt`: photo, light, red / blue, lens, looked at).
- `java/test/runwb.sh`: the 6068 checks of 488 and the wood photos. `test/native505.py`: GCam's own library, everything of 490, the tester's numbers, 500 random cases digit by digit as 504 without the limit.
- `verify503.py` 502 against 505: as it should be (its two lines "nothing else differs" excepted). Dex checks as 504, built twice the same.

Log: `X96_505 outdoors by day (...)`, `X96_483 blown in the viewfinder: ... one dark frame each, ... outdoors`, `reference: number ...`, `X96_505 85 mm in daylight ...`.
