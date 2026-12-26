# X96_486 — no dots in dark walls beside lamps; dark frames also in bursts of 8 to 11

Parent **X96_485**. Owner, 25 Dec 23:23: seven photos and x96.txt of 485; 23:32: a comparison with another camera app ("just to see what is the goal").

## What the test of 485 showed
- All seven HDR+ Enhanced with 20 frames (the fix of 484 holds). Six got dark frames, reference 1/2 to 1/8 of the light, room as bright as planned or as measured; the seventh had nothing blown. No crash.
- Living room spots: the rings of the lens in the lamp are there; flat white 0.015 % of the picture instead of 0.088, wall lamp 0.025 instead of 0.049 (other framing, so only roughly comparable). Kitchen lamps: discs still white, as expected.
- **Fault:** dark and coloured dots, some pixels wide, in the dark walls of 23:20:20 and 23:20:40 (best seen with the shadows opened). Not in the same kitchen on 484. GCam's "average merge factor" says the same: 0.67 and 0.76, usually 0.94 to 1.0.

## Why
GCam leaves a frame out where it differs from the reference by more than the noise it was told. In HDR+ Enhanced it is told half (X96_131). A dark reference frame has much grain for its light, so the grain passed for movement and in small spots only the reference was left.
The simulation for 485 had used higher values than the phone does. With the phone's own it gives the merge factor of the photo (0.67) and the dots.

| Told for the dark frames | frames taken, 23:20:20 | dots per million, dark part (two runs) | noise, dark part |
|---|---|---|---|
| as 485 | 0.72 | 711, 852 | x 1.21, 1.28 |
| x 1.5 | 0.83 | 66, 159 | x 1.18, 1.22 |
| x 2 | 0.87 | 37, 103 | x 1.17, 1.21 |
| **x 2.5** | 0.89 | 28, 75 | x 1.17, 1.20 |
| x 4 | 0.91 | 28, 66 | x 1.16, 1.20 |

(noise against a burst of regular frames only)

## What is new
- S and O of the **dark frames only**: x 2.5 in HDR+ Enhanced, x 1.5 in normal photos (told more already). The regular frames keep their values, so the noise GCam expects in the finished photo goes up by little (about 1/3 in S, about 15 % in strength) and it hardly smooths more.
- **Bursts of 8 to 11 frames** get two dark frames of one kind, 1/4 of the light at most. The photo of 22:13 in the comparison was HDR+ Enhanced with 8 frames, on another phone: 485 leaves those alone (12 at least). Simulated: noise x 1.02 in the room, x 1.07 in dark parts.

Off: `x96_dark486_off.txt`: as 485. Log: `X96_486 noise of the dark frames x 2.5` at the end of the line "X96_483 blown in the viewfinder".

## About the goal
The edited picture was developed from a DNG (highlights -62, exposure -0.71), and its filament is flat there too: what it has more is the glass of the bulb. As a JPG straight from the phone both apps show a white bulb.

## Changed code
`X96Dark483`: `fits`, `noise`, `plan`, constructor, `as485`; start line in `acquire`. No native part, library and all other entries as in 485.

```sh
sh java/build.sh r8.jar apktool.jar                                                       # java/src/X96Dark483.java -> smali/
python3 build486.py XENIUS_X96_485_UNSIGNED.apk XENIUS_X96_486_UNSIGNED.apk apktool.jar   # patch486.py
sh java/test/run486.sh                                                                    # X96Dark483 on a JVM
python3 -B verify486.py SMALI470 SMALI486 GCAM_SMALI...                                   # whole photos on the phone model
```

## Checks
Reproducible (built three times). Only classes5 differs from 485. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `run486.sh`: all of 485, and: the noise values in both modes, for regular frames, long after, off file; bursts of 7, 8, 9, 11, 12 frames, both modes, with and without a dark frame of GCam's, lamp or none; six runs of 250 photos with real threads.
- `verify486.py`: all 234 jobs of 485 and its parents and 18 new ones (HDR+ Enhanced with 7 to 11 frames, off file): ALL OK.
- As before: whole photos of 472, `../X96_477/verify477.py`, threads, 1818 lens switches: ALL OK.
- That the dots go is shown by simulation only, with the noise values the phone wrote into its photos.

On the phone: see the notes of X96_488 (no dots any more).
