# X96_470 — lamps in the evening: all the way to the light of GCam's dark frame

Parent **X96_469**. Owner's test of 469 (24 Dec, 22:57-23:00, x96.txt and six photos: 14 / 35 / 85 mm, normal and HDR+ Enhanced).

## What the six photos on 469 showed
- The change of 469 works on the phone: byte written ("dark end of the photo by the light of the frames: 1", 0 again for the 85 mm photo without a dark frame), GCam's reports say
  "Preserving highlights, final short TET 466 -> 244 / 354 -> 180 / 522 -> 268 / 221 -> 212", brightness of the rest as in 468, noise in flat areas the same or lower than in 468 at every level,
  no crash, no lost frame. HDR+ Enhanced on the 85 mm: 4585 -> 1656, no longer blown out.
- 35 and 14 mm still clip much earlier than the 85 mm. Compared on the same piece of wall (final tone curve taken as slope 1 to 1.8): the white limit of the 35 mm photos is 1.4 to 2.3 EV below that of the 85 mm
  ones, the 14 mm another 0.2 to 0.8 EV. White share of a crop around the flowers (crops not identical, white lamp partly in them): 85 mm 0.8 %, 35 mm 13-17 %, 14 mm 35-46 %; 468: 35 mm 33 %, 14 mm 47-56 %.
- 469 went half way (in stops) to GCam's dark frame out of care for the noise. There is room for the rest.

## Change
One branch in `hl469`: what `x96_light469_more.txt` did is now the default. Regular frames get the light of GCam's dark frame, at least 0.2 of the plan (2.3 EV), by ISO; below ISO 100 by the shutter, at most x0.6.
Everything else of 469 stays (only with a dark frame in the plan, only above a viewfinder light of 5e9, full from 1.5e10, GR1, both HDR modes).

| File in Download (empty, then close the app) | |
|---|---|
| `x96_light470_off.txt` | half way, exactly 469 |
| `x96_light469_off.txt` | none of it, as 468 |

GCam's final step on his photos (its own machine code in the emulator; reproduces the four phone reports to the digit), light in ms x gain:

| Photo | Frames 469 > 470 | White from | Brightness |
|---|---|---|---|
| 14 mm normal | ISO 421 > 211 | 180 > 90 (1.0 EV more room) | 634, same |
| 14 mm HDR+ Enhanced | ISO 520 > 254 | 268 > 131 (1.0 EV) | 605, same |
| 35 mm normal | 66.7 ms ISO 201 > 64.9 ms ISO 100 | 244 > 118 (1.0 EV) | 964, same |
| 35 mm HDR+ Enhanced | ISO 240 > 125 | 212 > 111 (0.9 EV) | 692, same |
| 85 mm, both | no dark frame in the plan | same | same |

Price, from the measured noise of the 50 MP frames (`tools/analysis/noise/nzfit.npy`), 71 logged photos that change: noise x1.03 in bright, x1.09 in dark and x1.2 to 1.5 in almost black parts.

## Build and checks
```sh
python3 build470.py XENIUS_X96_469_UNSIGNED.apk XENIUS_X96_470_UNSIGNED.apk apktool.jar        # needs ../X96_467, JDK, apktool 2.12.1
python3 verify470.py s470 s469 s468 s467                                                    # smali of the four classes5, see ../X96_467; also needs ../X96_468 and ../X96_469
```
Reproducible, only classes5 differs (`hl469`, `hiso469` log text, `run` marker). `verify470.py`: 278 logged photos = 469 with its "more" file, with the half way file = 469; 7500 random cases the same way;
the model gives for his six photos exactly what the phone did; all checks of 469 (with those of 468 and 467 in them) with the new default. outsck / dexlayck / refck 0, tyck = the 3 old notes.

Not run on the phone yet. To watch: almost black parts on the 35 mm (ISO 100 now); lamps that look grey on the 14 mm (GCam stretches the bright end at most x1.7 without Bento).

Seen, not changed: HDR+ Enhanced indoors is darker than the normal mode on the 35 mm (long 692 against 964), because the normal mode still brightens for the painted face on the wall and HDR+ Enhanced leaves all faces
out since 469, real ones too. A painted face could be told from a real one by colour: here it is only 10 % redder and 4 % less blue than the wall around it, skin is typically 40-80 % and 25-40 % (general figures, not measured here).
