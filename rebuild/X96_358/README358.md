# X96_358: taking 50 MP pictures (burst, progress ring, stand-in colours, viewfinder recovery)

Parent: X96_356 (classes5 `2e2f2129…861b`). Changed: `classes5.dex` (`fire150`, `accept150`, `sb273`, `apply`, startup marker),
`classes2.dex` (`ldp.c`, same size), new `classes6.dex` (`java/src/set_progress.java`). 12 MP / DCG unchanged. No change to
exposure, colour, noise, merge or the number of frames GCam merges. Background, measurements and next steps:
[docs/X96_358_HANDOFF.md](../../docs/X96_358_HANDOFF.md).

## What changed
1. **Burst (`fire150`).** Captures what GCam will merge (HDR+: LMC's ZSL frames + 2; HDR+e: the plan + 3 spare) instead of always 28,
   6 requests at once, then one per arrived frame (158 / 222 pacing). The first frame of every burst goes alone (329; before:
   HDR+e only, first burst of a session). Log `X96_358 burst: total 12, at once 6, then one per frame: 6, GCam needs 12`.
   `Download/x96_burst358_off.txt` = 355's bursts.
2. **Stand-in colours (`sb273`).** The 12 MP stand-in was handed to ER / SR in quad order: all channels averaged to one value and
   white balance made the photo violet. Now standard order there; in GR modes a metered source frame is put back first.
3. **Progress on GCam's own ring.** HDR+e: the 50 MP frames are steps of GCam's counter (`ktk`). HDR+: GCam passes a dummy
   progress object, so the photo-mode ring view (`nka`) is driven directly. `x96_ring358_off.txt` = off.
4. **Viewfinder comes back after a driver crash** (`set_progress.Watch`): the app watches its own camera list from the shutter on;
   cameras vanish from it only when the driver process died. When all are back for 1 s the activity is recreated. No time-out
   decides anything (324). `x96_revive358_off.txt` = off, `x96_revive358_test.txt` = pretend a crash 6 s after each shutter press.
5. **Opt-in: no viewfinder frames inside a burst**, `x96_novf358_on.txt` (`set_progress.Vf`): the repeating viewfinder request is
   stopped while the burst is out (again at every frame) and sent again with `X96V.ri()` when the frames GCam needs are in, or
   after 5 s without a frame. On device: 6 of 6 shots without a viewfinder frame inside the burst, 4 session rebuilds per shot
   instead of up to 8. The viewfinder stands still during capture.
6. **Shutter waits for the previous shot** (`apply` shutter hook, `set_progress.Gate`): a new shot empties the frame queue, so a
   shot fired while the previous one was still handing its frames to GCam made that one finish with enlarged 12 MP frames (3 of
   6 shots taken 5 s apart). The press is now held back and repeated by itself when the frames are through (queue empty, or
   untouched for 2.5 s), at the latest 12 s after the previous burst. Typical: next shot possible 5-7 s after an HDR+ shot of 12
   frames, 8-11 s after HDR+e with 20. `x96_wait358_off.txt` = off. On device: a quick second press was held 7.1 s and fired
   by itself; both photos kept all their 50 MP frames.
7. **Opt-in: GCam's own stills first**, `x96_gfirst358_on.txt` (`set_progress.Order`): the 50 MP burst of an
   HDR+ shot goes out 60 ms later, after GCam's two own stills, so all 50 MP frames come in one row and a shot has 2 session
   rebuilds instead of 4. HDR+e is left alone (its first GCam frame waits only 3 s for a 50 MP frame). If anything is missing,
   classes5 sends the burst as before. On device (3 shots): `G2 S12`, the 12 frames within 0.40 s (before: 0.95-1.2 s), no 12 MP
   frame. A shutter press during the burst let one viewfinder frame in once.
8. Test switch, off: `x96_keys310_on.txt` (viewfinder sends scenery.subfunction 5 / uiSwitch_state 2 again, as 310-322).
Switch files are read once per app start (`flag154` caches).

## classes6
`classes2` `ldp.c` creates `set_progress` by name (the string exists there) and calls it as a `BiFunction` with the shot's progress
object; the instance stores itself in the System properties and `classes5` talks to it as a `java.util.Map`
(`put("ses" | "fire" | "step" | "click" | "burst" | "src" | "std", …)`). No new method ids in classes2 / classes5; ordinary Java behind it.

## Build and checks
`java/build.sh`, then `python3 build358.py XENIUS_X96_356_UNSIGNED.apk XENIUS_X96_358_UNSIGNED.apk`
- `java/test.sh`: 40 host tests of ring, recovery, shutter wait and burst order against copies of the GCam classes, virtual clock.
- `test/standin_colour.py <photo>`: stand-in colours with the repo's native code (355: all channels equal; now the scene's).
- tyck / refck / outsck / dexlayck 0 problems in classes5, none new in classes2; only the named methods differ from 356;
  disassembly read; reproducible; `test/artverify/run.sh <apk>`: all changed and new classes accepted by the X300 Ultra's ART.
- classes2 `0e98968d25dad8e94f1a1957538ec3faeb62ee4f2d9d7d7905bfd1da2bccb3ae`
- classes5 `fc2799c520c996505b2ead9acde78a804c5d9ac773e430625f5a2590b1f92174`
- classes6 `ad2a4fa594a704bce7918995a693984cdcc257d87d576633a8036f56ecd9e9a1`
- The APK was built from a 355 whose signature had been stripped, so its hash differs from one built on the published 356.
Sign with `apksigner … --alignment-preserved true` (else `libx96cfa187.so` / `libx96shadow154.so` lose their alignment).

## Device status (2026-12-13, X300 Ultra, a local build with the same capture code)
48 full-res bursts, 0 lost frames. Ring seen in HDR+ and HDR+e. Stand-in conversion ran 3 times. Viewfinder pause: 6 of 6.
Not exercised: recovery
(no driver crash since), `x96_keys310_on.txt`.
