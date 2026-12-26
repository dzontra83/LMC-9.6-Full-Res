# X96_490 — blurred frames stay out, the shutter follows the scene, DCG keeps its lamps, clean photos are saved faster

Parent **X96_489**. Owner, 26 Dec: "Now we are inside GCam code and ripping it inside, what else can we do?" -> four ideas -> "Do all 4", "Do all in one". One build, every part with its own off switch.

| Part | Where | Off (file in Download) |
|---|---|---|
| 1 Blurred frames stay out | 50 MP and DCG, photo mode, normal and HDR+ Enhanced | `x96_blur490_off.txt` |
| 2 Shutter follows the scene | 50 MP, dim light, normal and HDR+ Enhanced | `x96_motion490_off.txt` |
| 3 Blown lamps in DCG | DCG, 1x, normal photos, dim light | `x96_dcglamp490_off.txt` |
| 4 Clean photos without noise reduction | 50 MP | `x96_clean490_off.txt` |

## 1. Blurred frames (`native/ae490.c`, `X96Sharp490`)
GCam measures the sharpness of its frames and has a step that throws blurred ones away, but only for bracketed photos, and its limit is 0 here (LMC): every frame is merged. In 19 of 78 photos of his reports with enough detail to tell, three or more frames had less than half the detail of the reference frame.

Both kinds of photos end with GCam's look at the scene brightness of their frames (0x3305230, called at 0x32fe0a8 and 0x32d65d4), right before the merge. Our part runs behind it, over 20 bytes of a block that never runs (0x5a88178, after the 64 of 484):
- The frames with the light of most frames count; dark ones for lamps stay.
- The last two frames of a normal photo GCam never measures; they are measured with its own function (0x33bb2dc, about 1 ms each).
- Detail = GCam's gradient less the median noise term. Under half of the reference frame's = blurred; it goes with GCam's own `Drop()`. The reference frame always stays (the moment of the press), and so do half of the frames, at least five. Nothing is done under six frames, or when the reference frame shows less detail than 0.4 x the noise.
- `X96Hold.gone` (472's net: "GCam gave our frames back at once") ignores frames our own part let go.

34 words of the library are compared first; another library: nothing is changed, the log says so.
Replay of GCam's numbers of all 173 reports through the finished code: 51 photos lose frames, in the middle 12 %, at most half. Expected from the same numbers: detail +8 % in the middle, +20 % for the worst quarter, noise +8 %.
Log: `X96_490 3 of 17 frames were blurred and stay out, detail against the reference frame: 0.21 0.30 0.44; its detail is 1.5 x the noise`.

## 2. Shutter (`X96Move490`)
GCam has a rule for the shutter (at most 4 px of movement per frame), but in all 173 reports it was told "movement unknown", and our rule 254 stretches the shutter to 1/30 s at ISO 50 to 350 indoors.
`acquire.apply("raw")` sees a RAW viewfinder frame every 200 ms. Cells of 32 px, logarithm, less their surroundings (light that changes, another exposure), laid on the last picture (shift, turn, size), rest against noise and fine detail. What is left has changed. Found again up to 5 cells further on, together with its neighbours, it has moved.

| Last looks | Shutter |
|---|---|
| Something moves (two of the last four looks) | 3 px per frame, at most to a third |
| Something only changes: television, light, hands that turn | at most to 1 / 1.7, not over ISO 800 |
| Nothing for a second, ISO over 400 | up to 50 ms by hand (not on the 200 mm: no photos of it to go by), up to 100 ms when the phone lies still (gyro), ISO 400 at least |
| Not known, daylight, manual, other modes | as in 489 |

Whole flicker periods (10 ms; 8.3 ms with 60 Hz), ISO at most 1600 (35, 14 mm) or 3200 (85, 200 mm), shutter x ISO unchanged. It comes before the highlight rules (469 to 486), so the dark frames follow. In his bursts by hand, frames with less than half the detail of the best: at 50 ms 85 mm 1 %, 14 mm 3 %, 35 mm 7 % (12 % at 33 ms, 28 % at 67 ms). About 7 ms per look on the build machine.
DCG can't follow: its frames are the viewfinder's.

Simulation with 30 of his indoor photos as scenes, six comparisons each. Nothing moves (by hand, much shake, ISO 6400, flicker, light bands, exposure step, parallax, 14 bit): no false movement in 1440 comparisons, "nothing moves" for all 240 photos.

| Something that moves | 0.1 px / ms | 0.2 | 0.4 |
|---|---|---|---|
| 600 x 900 px | found in 30 of 30 (measured 0.16) | 30 (0.24) | 30 (0.47) |
| 250 x 400 px | 17 (0.13) | 29 (0.24) | 30 (0.43) |
| 120 x 160 px | 3 | 18 (0.24) | 24 (0.41) |

A television with another picture at every look (18 scenes): "something changes" in all, "movement" in none.
Log: `X96_490 movement in the viewfinder, 50 px in 100 ms, on 5.0 % of the picture: 33333333 ns ISO 120 -> 10000000 ns ISO 400`.

## 3. Lamps in DCG (`X96Lamp490`)
**Does not work, removed in X96_491.** On the phone (26 Dec, 16:04) GCam never finished a DCG photo with merge 3: five of five lost. The two DCG photos that kept merge 1 were fine.

GCam takes a dark frame (1/6 of the light) for 29 of 47 DCG photos anyway: this library has Bento always on, whatever 369 writes into the settings. But DCG merges with 1 (Sabre), which only mixes it in. Merge 3 puts it into the lamps, as in GR3 (mask in 6 of 6 photos, used in 4).
So a DCG photo gets `merge_method_override` 3, `bento_enabled`, `bento_force_apply` (what GR3 has) when at least 500 of a million places are blown in the viewfinder (raw 8500 on 35 / 14 mm, 16000 on 85 / 200 mm). The reference frame stays a regular one.
Log: `X96_490 DCG, lamps blown in the viewfinder (2310 of a million places): this photo gets merge 3 with GCam's dark frame`.

## 4. Clean photos (`X96Sharp490.luma`, in `crg212`)
Our noise reduction takes 1.1 to 1.6 s. With viewfinder ISO up to 662 its strength is 28 of 128 or less and nothing is done for the colours: in all logged photos at most 0.18 % of the picture changed. There its strength becomes 0, the pink highlight fix still runs (52 to 97 ms). 23 of his last 146 photos.

```sh
sh java/build.sh r8.jar apktool.jar                                                       # java/src -> smali/
python3 build490.py XENIUS_X96_489_UNSIGNED.apk XENIUS_X96_490_UNSIGNED.apk apktool.jar   # patch490.py, native/build.sh
python3 test/native490.py libx96cfa187.so libgcastartup.so [reports] [-first]             # both libraries in an emulator
sh java/test/run490.sh                                                                    # the three classes
python3 verify490.py SMALI470 SMALI490 GCAM_SMALI...                                      # whole photos
```

## Checks
Reproducible (built twice). Only classes5.dex and libx96cfa187.so differ from 489, the other 2565 files are the same, in the same place. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `test/native490.py`, both libraries in an emulator: another library is refused, 484's part still works, in both orders. Bursts with blurred, dark, missing and unmeasured frames through GCam's own code; the bursts of all 173 reports.
- `java/test/run490.sh`: the shutter rule (200,000 made-up photos: always whole flicker periods, inside the limits), when nothing may be done (12 MP, DCG, portrait, manual, daylight, off file, no looks), 192 comparisons of made-up rooms, lamps, log.
- `verify490.py`, whole photos with GCam's real frame code: 14, 35, 85, 200 mm, normal and HDR+ Enhanced, four kinds of light, seven kinds of scene: regular frames as the rule says, all frames keep their light, number and order. A frame our filter gives back does not trip the net of 472; one that GCam gives back does.
- As before: `../X96_486/verify486.py`, `../X96_489/verify489.py`, `counts489.py`, whole photos of 472, `verify477.py`, threads, lens switches: ALL OK. (`verify489.py` counts log lines in its two off-file cases: 490 writes one more per photo, everything else is equal.)

On the phone (26 Dec): parts 1, 2 and 4 do what they should, part 3 does not (see there); a photo with a shorter shutter got too little noise reduction (X96_491). Open: how much sharper photos get with fewer frames; whether 1/50 s with a television on is wanted.
