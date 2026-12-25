# X96_471 — the 50 MP burst has the camera to itself, GCam's own 12 MP stills are gone

Parent **X96_470**. Owner, 24 Dec, 23:42: "Could you tear the Gcam apart, and maybe implement these things as native, maybe the shooting experience, to run in native 50mp, not running
besides 12mp session, and maybe change up a few things to improve accuracy".

## What can be native 50 MP and what cannot
- A camera that runs in 50 MP all the time (viewfinder included) is not possible on vivo's driver: full-size frames only come from single stills with the keys `scenery.subfunction 5`, `uiSwitch_state 2`,
  `current_ui_module 74`. A repeating 50 MP stream gives no frames (P376L, X96_152), stills with the viewfinder's keys stall (325), module 74 on the viewfinder blocks the shutter (417).
- Those three keys are session keys for vivo: every change between viewfinder / 12 MP still and 50 MP still drains and rebuilds the session, 0.3 to 0.7 s without a frame.
- The photo itself can be native: from the first to the last frame nothing but 50 MP, no 12 MP still in between, and GCam works with the time, exposure and noise of these very frames.

## What tore the photos apart (his logs of 8-24 Dec, 108 bursts, medians in ms from the press)
98 of 108 bursts had a hole because GCam's own requests (2 stills in the normal mode, 20 in HDR+ Enhanced, viewfinder) were taken in between.

| Lens / mode | First frame | Last frame | Burst | Burst without holes | Viewfinder back |
|---|---|---|---|---|---|
| 35 normal | 742 | 1818 | 1102 | 600 | 2141 |
| 35 HDR+ Enhanced | 816 | 2806 | 1886 | 837 | 3105 |
| 14 normal | 556 | 2119 | 1517 | 874 | 2485 |
| 14 HDR+ Enhanced | 585 | 2789 | 1830 | 825 | 3197 |
| 85 normal | 811 | 2118 | 1463 | 1029 | 2472 |
| 85 HDR+ Enhanced | 803 | 2549 | 1635 | 1137 | 3107 |

On 469 / 470 (GCam's stills first in HDR+ Enhanced): first 1.2-2.4 s, last 2.8-4.6 s.

## Changes (photo mode, rear 50 MP lenses, both HDR modes)
1. **Order.** Class `X96Hold` stands in for the camera session inside GCam (field `a` of its wrapper `pmw`, set when GCam sends its first viewfinder request). When our burst leaves, the viewfinder is stopped and
   GCam's requests wait. When the last frame GCam needs is in, they go to the camera in their order and the viewfinder request that ran before (or a newer one of GCam) is sent again. No frame for 3 s (the first) or
   0.8 s + 3 shutter times (later ones): the waiting ends. HDR+ Enhanced takes the 20 frames it needs instead of 23, a lost frame is asked for again as before (179).
2. **Native.** GCam's stills are not taken at all: each one is answered with the 50 MP frame it stands for (`Still.run`: listeners, frame, RAW picture, data, in the order of a real capture; GCam's distributor for its
   12 MP frame buffers is left out). HDR+ Enhanced now gets the true time (gyro), exposure, noise, black level, white balance and lens shading of every frame (`X96Pro471`); until now it got those of a 12 MP still
   taken one to two seconds earlier. 379 (tele x0.55) and the face rule of 469 work as before. Stills that also want something else (focus trigger, flash, a second picture) go to the camera after the burst.
3. **Start.** File name / sharpness (`tg()`, 35 ms) after the burst has left, no polling for a second exposure group when GCam's own request comes in (32 ms in 43 of 109 photos, never needed).

Unchanged: 418c decision frame, exposure rules, everything from 0.5 s shutter time on, portrait / night / motion mode (order as in 470), DCG and 12 MP profiles, menu.

| File in Download (empty, then close the app) | |
|---|---|
| `x96_order471_off.txt` | order and stills as in 470 |
| `x96_native471_off.txt` | burst alone, but GCam's 12 MP stills after it |
| `x96_fast471_off.txt` | start as in 470 |

## Log
`X96_471 GCam's requests go through our stand-in for this session` (once per session), `X96_471 50 MP burst alone with the camera: 20 frames, 9 at once; viewfinder stopped, GCam's requests wait, its stills get our frames`,
`X96_471 20 still(s) of GCam wait for 50 MP frames, 0 frame(s) before them`, `X96_471 all 20 frames are in after 1300 ms: viewfinder back`. Trouble: `GCam's stills look different (...)`, `no 50 MP frame for ... ms`,
`still of GCam not filled`, `stand-in not possible`.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                           # only after a change in java/src: writes smali/
python3 build471.py XENIUS_X96_470_UNSIGNED.apk XENIUS_X96_471_UNSIGNED.apk apktool.jar       # needs ../X96_467, JDK, apktool 2.12.1
python3 verify471.py s470 s471 GCAM_SMALI...                                                  # smali of classes5 of both builds and of GCam's classes / classes2 (not in this repo)
sh java/test/run.sh 600 1                                                                     # real threads: sessions, first seed
```
Reproducible, only classes5 differs (changed: `accept150`, `fi`, `fire150`, `in467`, `run`, `sb273`, `zsl186`, `X96V.hw`, `X96V.vf`; new: `tga471`, `tgb471` and the five classes). outsck / dexlayck / refck 0, tyck = the
3 old notes. All checks of 470 (with those of 469 to 467 in them) pass on 471.

`verify471.py` takes whole photos in a model of the phone (`cam471.py`): one clock, vivo's driver with its rebuild at every change of mode, GCam's session wrapper, callbacks, frames, picture and metadata
distributors as their real code, our classes5 as built. 174 jobs: every lens in both modes, lost frames, a driver that goes silent, little memory, shutter dial 1/125 s to 4 s, photo without stills, stills with
focus trigger / flash / a second picture, refused requests, Bento, portrait / night / motion mode, camera closed in the middle, shutter pressed twice, each off file (`x96_order471_off.txt` + `x96_fast471_off.txt`:
request by request and log line by log line as 470), 48 random phones. It shows the holes of his logs with 470 and none with 471:

| Model, ms from the press | 470 first / last frame, viewfinder back | 471 |
|---|---|---|
| 35 normal, first photo / later ones | 757 / 1950, 2257 / 449 / 1030, 1409 | 724 / 1305, 1649 / 412 / 993, 1335 |
| 35 HDR+ Enhanced, first / later | 1920 / 3496, 3813 / 1339 / 2359, 2676 | 724 / 1603, 1959 / 416 / 1294, 1651 |
| 14 normal, first / later | 427 / 1620, 1927 / 449 / 1030, 1409 | 394 / 975, 1317 / 410 / 990, 1334 |
| 14 HDR+ Enhanced, first / later | 1353 / 2929, 3246 / 1338 / 2358, 2675 | 394 / 1273, 1626 / 412 / 1291, 1648 |

`java/test`: the same classes with real threads (camera, burst, GCam's camera thread, photo thread and one that disturbs), 3000 sessions and 13000 photos: every still answered once, picture and data
belong together, nothing left waiting, no deadlock.

Not checked: a real phone (ART, vivo's driver). First run: look for the four log lines above.
