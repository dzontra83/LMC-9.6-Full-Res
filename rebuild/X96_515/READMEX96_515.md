# X96_515 — outdoors at dusk, told by the distance in focus

Parent **X96_514**. Owner, 29 Dec 16:43, with two sunset photos taken with 514 (85 mm 16:27, 35 mm 16:28) and the log: "Scene recognition is not good I think, this two scenes were recognized as indoor with lamps, I'm almost sure". He was right.

## What went wrong in 514
| | 85 mm, 16:27 | 35 mm, 16:28 |
|---|---|---|
| light (as the 35 mm sees it), camera red / blue | 5.0e10, 1.19 | 2.2e9, 1.21 |
| lift of 514 (asks for 1.25 to 1.36) | none | none |
| our EV offset, by the amount of light alone | -0.40 (rooms at night) | -0.30 (in HDR+ Enhanced always, X96_381) |
| ground, GCam's plan on the viewfinder -> after a look at the photo's frames | 2826 -> 918 ms, as the sky was burnt in them | 31 -> 34 ms |
| under 30 of 255 | 84 % | 55 % |

A sunset is as warm as a room by day (1.05 to 1.30), so the colour alone cannot tell them apart.

## What is new
**The distance in focus.** 127 looked at photos of 23 to 27 Dec and 17 of 29 Dec: every room with daylight 0.22 dioptres and more (4.5 m and nearer), everything outside 0.107 and less (over 9 m). Big rooms with lamps and streets at night can be as far, but have the colour of lamps (0.47 to 0.64).
Outdoors at dusk = in focus at 8 m and more (nothing at 5.5 m) and red / blue 0.90 and more (nothing at 0.75); or, for something near, as cool as in 514. The last focus counts for 5 s while the lens searches; none, or another lens: as 513.

**There, 50 MP and 200MP, 35, 85 and 200 mm:**
1. The ground is planned 30 of 255 brighter (35 on the 35 mm in HDR+ Enhanced), so about as bright as in his daylight photos (GCam's target 93 to 105 there, 128 to 159 by day). By day 20 as since 503.
2. Our EV offset as by day: none, -0.3 on the 35 mm in HDR+ Enhanced. The sky keeps its exposure.
3. The ground is not taken for less than 0.9 of what GCam planned on the viewfinder (the way of X96_500), but at most 10 times the white.

In steps from 8e8 to 1.5e9 ns x ISO, in full up to 1e11, nothing from 4e11 on. **14 mm as 513:** its focus is far in rooms too. Rooms, lamps, day: as 513.
Off: `x96_dusk514_off.txt` (as 513), then start the app again.

Log: `X96_515 outdoors at dusk (.. ns x ISO, red / blue .., focus .. m): ground planned .. brighter, EV offset as by day to .. %` or `X96_515 a room, lamps or night (..): as before`; at the press `X96_515 dusk: the ground not under .. ms`.

```sh
sh java/build.sh d8.jar apktool.jar
python3 build515.py XENIUS_X96_514_UNSIGNED.apk XENIUS_X96_515_UNSIGNED.apk apktool.jar
python3 verify515.py SMALI5_513 SMALI5_514 SMALI5_515 GCAM_SMALI...
```

## Checks here
- `verify515.py`, 57 checks, ALL OK: his 7 dusk photos in both modes; `test/scenes515.txt` (127 photos: light, colour, distance): 75 with lamps as 513, 28 of 31 rooms as 513 and 3 up to 2 of 255 brighter, the dim ones outside in full; every lens over all light; focus searching, lost, of another lens; by hand; off files; the limit for the ground only at dusk, gone with the next photo; frames as 514.
- GCam's own exposure step (emulator) with the numbers of both photos: 85 mm ground + 1.9 stops, sky the same; 35 mm + 1.0 to 1.7, sky the same. How it looks after GCam's tone mapping only the phone can show.
- classes5 only: `X96Corner502`, `X96Sky505`, `X96Tap500`, one call in `acquire.apply`, start line. Dex checks as the parent. Built twice, the same file.
