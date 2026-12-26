# X96_489 — the right number of frames on every lens, nothing sent twice, and a burst that stays short is used as it is

Parent **X96_488**. A tester's log (build 484, 26 Dec 08:01-08:04): "a lot of force closes, missed shots, phone got unusable for 10 s". Then the owner, 08:58: "if it requests 30, if it gets 27, it processes 27 ... from 20 you get 18, let it process 18."

## What the log shows
Android's note for the close at 08:02:39 is `LOW_MEMORY`: the system ended the app. He has 30 ZSL frames on the 85 mm and 25 on the 35 mm; a 50 MP frame is 100 MB.

| Photo | Our burst | GCam took | |
|---|---|---|---|
| 85 mm, +7.1 s | 28 (our cap, 358) | 30 + 2 | whole burst sent again after 2 s, 795 MB left, saved |
| 35 mm, +45.6 s, after the fast lens switch | 27 | 30 + 2, still the number of the 85 mm | the same, 4841 -> 241 MB, app ended, photo lost, 15 s until the camera was back |
| 35 mm, three photos after the restart | 27 | 25 + 2 | fine |

1. LMC writes the frame numbers of the selected lens into GCam's settings only at the start of the app (`mod.Fix.var.getFrameCount`). GCam reads them for every camera it opens (`kvq` -> `let.b`), so after a fast lens switch (442) it kept those of the first lens.
2. The burst was capped at 28, GCam's number was not.
3. `retry272` sent all of the burst again for the few missing frames, and there was no look at the free memory.

There is a second entry, `APP CRASH(EXCEPTION)` at 08:01, from before the log starts: Android kept no report, so its cause is not known.

## Change (`X96Mem489`, new)
- **Numbers.** At the start (`hoh.<init>`, one call in classes.dex) and right before the screen is made new for another lens (`camera_fast_restart.onRestart`, one call in classes7) GCam gets the numbers of this lens: ZSL frames, at most 26 (+ 2 stills = our longest
  burst), and as LMC does it the HDR+ reader. GCam makes room for its frames only once, so that is the largest number of all rear lenses. Our code asks for GCam's number everywhere instead of the setting.
- **Nearly all is enough.** 9 of 10 frames in (rounded: 25 of 27, 18 of 20, 15 of 17) and nothing more for 1.2 s + 3 shutter times: GCam goes on. All in and GCam still asks: goes on after 0.3 s.
- **Fewer:** the missing ones, and only as many as fit into the memory (110 MB each, 700 MB stay free), are asked for once, now also in HDR+ Enhanced; after 2 s + 3 shutter times GCam goes on with what is there. Until now every missing frame cost 4 s.
- **A frame that never came is left out.** GCam does that itself with a missing raw frame ("Ignoring missing raw frame"); 388 did it on the 35 mm. On the other lenses GCam's 12 MP frame was enlarged and merged (273). Without a single 50 MP frame all stays as before.

Off, all of it: `x96_mem489_off.txt` in Download. Log: `X96_489 app start | lens switch, lens '_3': GCam takes 26 ZSL frames (setting 30, ...)`, `X96_489 no 50 MP frame for .. ms: GCam goes on with 25 of 27`, `X96_489 RETRY: ..`, `X96_489 this frame is left out`.

```sh
sh java/build.sh r8.jar apktool.jar                                                       # java/src/X96Mem489.java -> smali/
python3 build489.py XENIUS_X96_488_UNSIGNED.apk XENIUS_X96_489_UNSIGNED.apk apktool.jar   # patch489.py
python3 verify489.py SMALI488 SMALI489 GCAM_SMALI...                                      # classes5 as smali, GCam's frame code
python3 counts489.py SMALI489 LMC_SMALI settings.xml                                      # classes4 as smali
```

## Checks
Reproducible (built twice). Only classes.dex (one line), classes5.dex and classes7.dex (one line more) differ from 488. outsck / dexlayck / refck 0 (classes.dex: the notes on GCam's own code as in 488), tyck = the 3 old notes.
- `verify489.py`, 111 jobs with GCam's real frame code. The tester's photos: 488 sends 56 and 54 frames, 489 28 and 27. Every number from 6 to 26: as 488. A camera that stops in the middle:

| Frames that come | 488 ready after | 489 |
|---|---|---|
| 25 of 27 | 10.8 s | 2.9 s |
| 19 of 27 | 33.4 s | 5.5 s |
| 18 of 20, HDR+ Enhanced | 10.6 s | 2.7 s |
| 11 of 20, HDR+ Enhanced | 38.4 s | 6.4 s |

- `counts489.py`, LMC's own lens code: 1500 random settings, 4538 lens switches: GCam's number = ours = a fresh start on that lens, always room enough.
- As before: `../X96_486/verify486.py`, whole photos of 472, `verify477.py`, threads, lens switches: ALL OK.

Not tried on a phone: that a photo with left out frames on 85 and 14 mm is saved (on the 35 mm the way is the one of 388).
