# X96_469 — GR1 in the evening: lamps and what they shine on keep their drawing; HDR+ Enhanced on 85 mm as bright as the normal mode

Parent **X96_468**. Owner (24 Dec, evening, 468): 21:39 "seem better", 21:44 "HDR+e even worse... Here is UW also, also bad, and one UW shot got discarded".

## What was wrong (photos of 20:57-21:43 with GCam's own HDR+ reports, x96.txt)
1. **Lamps.** GCam plans one dark frame for them (ultrashort, 3-7x darker) and lets the regular frames clip. Only the spatial merges (GR3) have the code that uses it
   (`GenerateBentoMask` has no caller in Sabre), so in GR1 everything the regular frames cut off stays white. Taking the frames darker alone does not help: at the very end GCam sets
   the dark end of the photo to `max(what it would like, light of the base frame / 1.1)` and squeezes everything brighter into levels 246-252. Both have to go down.
2. **HDR+ Enhanced on 85 mm** (21:41:59, picture mean 83, normal mode of the same wall 44): a painted face on the wall was detected (score 0.96). GCam then aims 2.9x brighter for the
   whole photo (long TET 4585 instead of 1569) and vivo's viewfinder follows it too. And the EV offset of the normal mode (231, -0.3 indoors) never existed in HDR+ Enhanced.
3. **85 mm normal:** GCam's plan was refused when its frames were longer than 50 ms (fixed for the 35 mm in 468); the viewfinder rule took 2.2x the light.
4. **Lost 14 mm photo** (21:43:07, HDR+ Enhanced): vivo's camera driver died 2.8 s after the burst, before the first 50 MP frame. 366 restarted the camera, the photo was gone. 11 of the 272
   50 MP shots in the logs of 8-24 Dec ended like that, always the first one after opening. Normal shots: at exactly 1/30 s 3 of 18 on the 85 mm (none of 25 since 368 keeps the first one at 1/50 s)
   and 2 of 8 on the 14 mm, with other shutters 0 of 50 on 85 mm and 0 of 13 on 14 mm. HDR+ Enhanced: 4 of 26 on 14 / 85 mm, no pattern found, **not fixed**.

## Change
| | What | Off (empty file in Download, then close the app) |
|---|---|---|
| Lamps, all lenses, both HDR modes, GR1 | `hl469`: plan with a dark frame and viewfinder light above 5e9 (ns x ISO; full from 1.5e10): regular frames take `max(sqrt(dark / regular), 0.4)` of the planned light, by ISO, so the photons stay (below ISO 100 by the shutter, at most 0.6). `pres469`: for such a shot one byte in GCam's library, `0x5a86fe4` 08 -> 28 (`fcsel s8, s0, s1, mi` -> `s8, s1, s1`), so the dark end follows the frames; back for every other shot, GR3 and DCG. Written with LMC's own `com.RamPatcher`, only if the 16 bytes there are the expected ones; otherwise nothing is written and later photos are taken as planned | `x96_light469_off.txt`; all the way to the dark frame, at most 2.3 EV: `x96_light469_more.txt` |
| | HDR+ Enhanced, noise (`iso469`): LMC's noise table goes by the ISO of GCam's own 12 MP frame; for these shots it gets the ISO of the 50 MP frame. Normal mode always did | with the above |
| 85 / 200 mm normal | `tplan469`: plan accepted up to 100 ms | `x96_teleplan469_off.txt` |
| 85 / 200 mm HDR+ Enhanced | `tev469`: EV offset of the normal mode; 0 up to 5e9 (daylight), all of it from 1e10 | `x96_teleev469_off.txt` |
| HDR+ Enhanced, GR1, viewfinder light from 1.5e10 | `face469` / `X96Faces`: the frames go to GCam without their faces. The normal mode (people) keeps them; the plan at the shutter still sees them | `x96_face469_off.txt` |
| 14 mm normal | `uw469`: first photo of a camera session at most 1/50 s, same ET x ISO (368 for the 14 mm) | `x96_uwfirst469_off.txt` |

Daylight (viewfinder light up to 5e9) is as in 468.

GCam's final step run with its own machine code (library in an emulator; reproduces the reports of the two 85 mm photos to the digit), light in ms x gain:

| Photo | Frames 468 > 469 | White from 468 > 469 | Brightness |
|---|---|---|---|
| 85 mm normal 21:25 | 797 > 217 | 724 > 197 (1.9 EV more room) | 1275, same |
| 85 mm HDR+ Enhanced 21:42 | 744 > 497 | 1142 > 452 (1.3 EV) | 4585 > about 1275 without the face |
| 14 mm normal 21:43:40 | 444 > 178 | 440 > 162 (1.4 EV) | 660, same |
| 14 mm HDR+ Enhanced 21:43:19 | 473 > 189 | 440 > 172 (1.4 EV) | about 700, same |
| 35 mm normal 21:31 | 716 > 287 | 703 > 261 (1.4 EV) | 817, same |

## Build and checks
```sh
python3 build469.py XENIUS_X96_468_UNSIGNED.apk XENIUS_X96_469_UNSIGNED.apk apktool.jar        # needs ../X96_467, JDK, apktool 2.12.1
python3 verify469.py s469 s468 s467                                                         # smali of the three classes5, see ../X96_467; also needs ../X96_468
```
Reproducible, only classes5 differs (9 methods changed, 13 new in `acquire`, new class `X96Faces`). `verify469.py` on the phone model: all 272 logged photos again (204 as 468; the others as the rule written down a
second time says), 24000 random viewfinders and plans, 14 mm first photo, the byte (right place, only when it has to change, back again; foreign library, no library, failing access), EV, faces, noise, one
HDR+ Enhanced frame through the whole chain, off files, and the 75 checks of 468 with those of 467 in them. outsck / dexlayck / refck 0, tyck = the 3 old notes.

Not run on the phone yet. To watch: `X96_469 bright spots: ... -> ...` and `X96_469 dark end of the photo by the light of the frames: 1` in x96.txt (`stay as they were` = the library is another one);
noise in the darkest parts (lower ISO, more digital gain); real people in HDR+ Enhanced indoors (no face brightening any more). vivo's white balance still reacts to a painted face (R +5 to 21 %).
