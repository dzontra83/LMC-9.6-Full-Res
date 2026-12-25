# X96_468 — dark rooms on the 35 mm: GCam's exposure plan and a darker photo; first photo 9 + 8 again

Parent **X96_467**. Owner (24 Dec, 20:15, dark living room with a salt lamp, GCam / RawR / Ray): "the scene is looking as on Ray picture, RawR is tad
darker, but ours went bonkers"; 20:19: "Ok, do it".

## What was wrong
| 24 Dec, about 4 lux | GCam's plan (its HDR+ report) | shot by us (457, same rules in 467) | GCam's own remark in the photo |
|---|---|---|---|
| 19:50 HDR+ Enhanced | 1 x 44.9 ms/963 + 11 x 100 ms/1227 | 12 x 200 ms/1600 | highlights 99 % lighter than wanted, blown out |
| 19:54 normal | 1 x 38.3 ms/991 + 66.7 ms/1904 | 17 x 100 ms/1600 | 26 % lighter, blown out |

The plan was refused because the viewfinder was above ISO 3200 (HDR+ Enhanced, `vf158`) or the planned frame above 50 ms (normal, `zsl186`); then
our viewfinder rule decides. In the 127 photos of the 35 mm in the logs of 8-24 Dec this hit 11, all dark; every photo with an accepted plan got what was planned.
And the photo as a whole was about 1.7 EV brighter than Ray's, 2 EV brighter than RawR's: GCam aims for a bright room, our EV offset faded out in the dark (230).

## Change (35 mm in 50 MP, both HDR modes; other lenses, DCG and manual shutter as before)
- **Plan** (`plan468`): the viewfinder may be above ISO 3200 (as on the tele since 158), planned frames may last 100 ms in normal mode. Above ISO 1600
  the same light with a longer shutter (209; 200 ms HDR+ Enhanced, 100 ms normal), because the 50 MP stream stops at 1600.
- **EV** (`dark468`): light = viewfinder ns x ISO. Up to 1e11 (all approved room photos are below) as 467; from there down to **-1.3 EV** at 2.2e11 and flat after that,
  because the viewfinder stands at its limit (ISO 4551, 50-80 ms) from about 4 lux on. Was -0.12 (normal) / -0.3 (HDR+ Enhanced). -1.3 is what the owner chose for lamps in HDR+ Enhanced in X96_281;
  the regular frames then get as much light as Ray's (ms x gain 1228 / 1120; Ray 1176, RawR 1813).
  The EV slider moves the viewfinder by its full amount (23 Dec, 20:13: -1.0 EV -> light / 2), so it is taken out of the light first; otherwise the slider
  would be dead around the ramp. Our own offset does not move the viewfinder (8 Dec, three still scenes, offset +-1.0 EV: 0.05 / 0.00 / 0.00 EV), so nothing swings.
- **First photo** (`first468`, all lenses): the first 50 MP photo after the app start goes out as 9 frames + the rest, as before 467. All lost frames in the logs were
  in such bursts; with 17 at once 3 of 17 were lost (24 Dec, 20:10). Later photos in one piece as in 467.

In GR1 the short frame of the plan does not rescue the lamp in normal mode (Sabre merges it, but the highlights end at the regular frames: 23 Dec, 21:35). What saves the lamp
there is the lower exposure of all frames, so plan and EV belong together.

Off (empty file in Download, then close the app): `x96_plan468_off.txt`, `x96_dark468_off.txt`, `x96_first468_off.txt`. Darker still, about as Ray: `x96_dark468_more.txt` (-1.85).

## Build and checks
```sh
python3 build468.py XENIUS_X96_467_UNSIGNED.apk XENIUS_X96_468_UNSIGNED.apk apktool.jar        # needs ../X96_467, JDK, apktool 2.12.1
python3 verify468.py s468 s467                                                              # smali of both classes5, see ../X96_467
```
Reproducible, only classes5 differs. `verify468.py` on the phone model: all 262 logged photos again (251 as 467, the 11 dark ones as planned), 12000 random viewfinders and
plans against the rules written down a second time, EV curve and slider, first photo, off files, and the 74 checks of 467. outsck / dexlayck / refck 0, tyck = the 3 old notes.
`shots.txt` = viewfinder and plan of those photos, numbers only.
Not run on the phone yet. To watch: `X96_149 BRACKET` / `X96_186 ZSL_PLAN ET=` instead of "fallback" / "not used" in the dark, `EV offset ... x100=-130`; noise in the dark parts (less light per frame);
HDR+ Enhanced with a lamp (real short frame in the dark for the first time).
