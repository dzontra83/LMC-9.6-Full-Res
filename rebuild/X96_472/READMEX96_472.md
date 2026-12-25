# X96_472 — the 50 MP frames count as GCam's own stills now: HDR+ Enhanced saves again, the normal photo shows the moment of the shutter

Parent **X96_471** (do not use 471). Owner, 25 Dec, 05:55, with two logs: "It's not good, when I get the toast message, that I can move the phone, I move it, but get the moved position picture in zsl.
HDR+e not saving pictures. But it's fast as hell"; 06:03: "GR3 is working fine in zsl".

## What the logs show (22 photos of 471)
| GCam's stills in this photo | Photos | Result |
|---|---|---|
| filled with our 50 MP frames, normal mode (GR1) | 5 | GCam lets all 17 frames go 2 ms after the last one and asks for one more still; 272 sends the burst again; the picture is made of one frame taken 4.5 to 4.9 s after the press |
| filled with our 50 MP frames, HDR+ Enhanced | 5 | all 20 frames given back 10 to 150 ms after the last one, no picture |
| GCam's own (GR3 / Bento: ultra-short frame in the plan) | 12 | saved, frames held 4 to 5 s for the merge |

The message "you can move the phone" came at the right moment (all planned frames in); the photo was thrown away after it.

## Why
GCam's HDR+ library (`libgcastartup.so`) knows a still by two values of its result: `CONTROL_MODE` = auto and `CONTROL_AE_MODE` = off. GCam asks for exactly that in every still (`ldp.d`), and the camera repeats it.
471 took these values from the newest viewfinder frame, where the exposure mode is "on".
- `Shot::AddPayloadFrame` (0x32d3f10): once the ring buffer's frames are in, a frame without the two values ends the photo ("Adding ZSL frame ... after EndZslPayloadFrames", fatal). GCam then takes a single still.
- `ChooseBaseFrameNonZsl` (0x3307770), filter `FrameIsPsl` (0x330db28): in HDR+ Enhanced only a still can be the base frame. No frame passes, "base_index_ == -1; ... aborting the shot".

The phone model of 471 stopped at "GCam got its frames" and did not know these rules.

## Changes
1. **Still.** `X96Pro471` answers the nine 3A values that a camera only repeats (3A mode, exposure mode / lock / compensation / precapture, white balance mode / lock, focus mode / trigger) from GCam's own request. Time,
   exposure, noise, white balance, lens shading, focus still come from the 50 MP frame. Stills whose request does not say "auto, exposure off" go to the camera after the burst, as with GR3.
2. **Net.** `X96Hold.gone` hears when GCam lets a 50 MP frame go (`X96F.close`, `X96R.close`). Within 0.6 s after it stood in for a still = the library did not take it (a photo that works holds its frames 3.7 s and more
   in all his logs). From the next photo on GCam gets its own 12 MP stills again, HDR+ Enhanced in the order of 470, until the app is closed. Log: `X96_472 GCam gave our frames back at once ...`.

Speed, order of the burst, message, exposure rules, 418c, menu: as in 471. Off files as in 471: `x96_order471_off.txt` (as 470), `x96_native471_off.txt` (GCam's own stills after the burst), `x96_fast471_off.txt`.

Known and unchanged since 470: when the very first frame of a two-exposure HDR+ Enhanced photo gets lost, a brighter frame takes its place and the library drops it (more than 2 % over the light asked for,
0x32d5774). Never in his logs; the 6 lost frames in about 120 bursts were all later ones of normal photos or of the long group.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                           # only after a change in java/src: writes smali/
python3 build472.py XENIUS_X96_471_UNSIGNED.apk XENIUS_X96_472_UNSIGNED.apk apktool.jar       # needs ../X96_467, JDK, apktool 2.12.1
python3 verify472.py s470 s472 GCAM_SMALI... -471 s471                                        # smali of classes5 of the builds and of GCam's classes / classes2 (not in this repo); needs ../X96_471
sh java/test/run.sh 600 1                                                                     # real threads: sessions, first seed
```
Reproducible (built twice, identical), only classes5 differs (changed: `X96Hold`, `X96Hold$Still`, `X96Pro471`, `X96F.close`, `X96R.close`, `acquire.run` = the version line). outsck / dexlayck / refck 0, tyck = the 3 old notes.
The checks of 470 (with those of 469 to 467 in them) pass on 472.

`verify472.py`: the phone model of 471 with the library's rules added (`cam472.py`, `library()`): the end of the ring buffer part, the base frame of HDR+ Enhanced, the light of a frame against GCam's request, the values that GCam's
conversion needs. 200 jobs, all ok:
- `before`: 471 fails in this model exactly as on his phone in both modes, 472 and 470 do not. With GR3 (ultra-short frame in the plan) all three save, as in his log.
- `values`: 3A settings and light of every frame are the same as with GCam's own stills.
- `net`: when the library is made to refuse, only that photo is affected; the next one goes the way of 470 / GCam's own stills. `kept`: photos that work never trip it. `closing`: both closing methods still close and count as before.
- the 174 jobs of 471 (lost frames, silent driver, shutter dial, Bento, portrait / night / motion, lens closed in the middle, shutter pressed again after 0.3 to 1.4 s, each off file, 48 random phones). Times as in 471.
- The light rule is judged only where our burst follows GCam's plan: the random plans often do not fit the random viewfinder, 470 has the same there. In his logs all 14 HDR+ Enhanced photos since 468 followed the plan.

`java/test` (real threads, the library's answer included): 900 sessions, 4027 photos, 13537 stills filled with 50 MP frames, library refusing in 172 sessions: every still answered once, picture and data belong together, no deadlock.

Not checked: a real phone. Look for `its stills get our frames` followed by a saved photo, and that the line `X96_472 GCam gave our frames back at once` does not appear.
