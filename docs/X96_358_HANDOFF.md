# X96_358 handoff: taking 50 MP pictures (13 December 2026)

Branch `x96-358-capture`, on top of X96_356. Build notes: [README358](../rebuild/X96_358/README358.md). This branch holds only the
capture changes: no XML, frame-count, lens or exposure changes.
Answers to the questions of [X96_356_HANDOFF_SECOND_OPINION](X96_356_HANDOFF_SECOND_OPINION.md) are in section 5.

## 1. Status
| Item | State |
|---|---|
| Burst sized to what GCam merges, 6 at once + paced, first frame alone | on device: 48 bursts, 0 lost frames |
| Progress ring in HDR+ and HDR+e | on device, owner: both modes now look alike |
| Stand-in colours (violet photo) | on device: correct colours after a driver crash |
| Viewfinder recovery after a driver crash | host-tested only; no crash since it was installed |
| Shutter waits until the previous shot has handed over its frames (no 12 MP frames from quick shots) | on device: held 7.1 s, fired by itself, both photos complete |
| HDR+: GCam's own stills first (`x96_gfirst358_on.txt`, opt-in) | on device, 3 shots: 12 frames in 0.40 s, 2 rebuilds instead of 4 |
| Cause of the driver crash | **not fixed**, see 3 |
| Viewfinder frames slipping into a burst | fixed by the opt-in switch `x96_novf358_on.txt`: 6 of 6 shots on device, see 2 |

## 2. How a 50 MP shot runs on this driver (measured)
The driver treats `scenery.subfunction`, `session.uiSwitch_state`, `com.vivo.current_ui_module` (and Android's `aeTargetFpsRange`) as
session keys. A request whose values differ from the one before makes Android ask the driver whether to rebuild the session, and
this driver always answers yes (read in the phone's `libvcf_platform.so`: `isReconfigurationRequired`). Our 50 MP requests need
5 / 2 / 74; the viewfinder and GCam's own 12 MP stills must not have them (323: AF; module 74 on a RAW viewfinder = device error 4, found by Ed in RawR).
So every change between 50 MP frames (S), GCam's own stills (G) and viewfinder frames (P) costs 0.3-0.7 s without any frame, and the
owner hears the lens stabiliser click.

Sensor time stamps, ms from the first 50 MP frame (`X96 RAW50 frame`, `AF_FRAME`, `hdr+ frame`):
```
HDR+   good:   S1[0]  G2[275..342]  S11[572..941]                              P...
HDR+   usual:  S1[0]  G2[282..349]  S6[583..885]  P1[1198]  S5[1465..1633]     P...
HDR+e  good:   S1[0]  G20[282..961] S22[1221..1970]                            P...
HDR+e  bad:    S1[0]  G12[323..723] S8[1024..1324] P1[1659] S6[1970..2170]     P...
```
- GCam sends its own stills right after our first requests, so they always sit between our first group and the rest.
  With the first frame alone, all but one 50 MP frame come after them in one row. With 6 first (first version of this work) HDR+
  became 6 + 6 around G2 and HDR+e broke into 3-4 pieces. That is why 329's lone first frame now applies to every burst.
- 20 requests at once (355): 4-14 frames in a row, then the driver stalls and frames are lost (BUFFER_LOST) in cold cases.
  6 at once + one per arrived frame: no lost frame in 28 bursts. The driver config keeps 6 full-size buffers ready
  (`RDI_READY_QUEUE_MIN`).
- The paced chain has a margin of only 2-3 frames. When one frame is delivered 150-500 ms late, the request queue is empty for a
  moment, the camera service fills in one viewfinder frame (P1 above) and the burst gets a 0.6-1.3 s hole: HDR+ 6 of 7 shots,
  HDR+e 2 of 7 in the last round.
- With `x96_novf358_on.txt` the viewfinder request is stopped during the burst: no viewfinder frame inside any of 6 bursts, 4
  rebuilds per shot (in, around GCam's stills, out) instead of up to 8, HDR+e `S1 G20 S22` every time. A late frame now leaves a
  0.3-0.7 s hole without a rebuild, because the paced chain simply waits for it.
- Time from shutter to JPEG is unchanged by all this (HDR+e, 20 frames: 17-22 s on 355, 18-20 s now). About 2 s is capture,
  7-9 s is the per-frame preparation before GCam has all frames, the rest is the merge. Both get about 30 % slower when the
  phone is hot: after some 50 shots in an hour the preparation went from 340 to 445 ms per frame and the JPEG from 18-20 to 23 s
  (CPU sensors at 85-100 C).

## 3. The driver crash ("cold start")
13 crash records on the owner's phone (`/data/vendor/camera/OfflineLog_CrashLog_*`, `/data/tombstones`). In 11 the provider aborts
itself 1.06-1.19 s after the shutter (`ol request(N) error from platform is notified`), whether 20 requests were waiting or one.
Nearly all are the first 50 MP shot after minutes without one; app restarts play no role. So it is a different "cold" from the
app-start one. GCam gets `onDisconnected`, keeps the last viewfinder picture and never reopens the camera: the frozen viewfinder.
358 only repairs the consequences (4 and 2 in the README). One lead: 310-322 sent two of the three differing keys on the viewfinder
too and the few cold shots logged with 310 did not crash. `x96_keys310_on.txt` brings that back for a controlled test (about 10
minutes of rest before each shot, several times with and without; the landscape AF fix of 323 is off meanwhile).

## 4. Tried and not kept, or not working
| What | Result |
|---|---|
| No lone first frame (6 requests first) | worse, see 2; switch removed |
| Fewer frames against the crash | wrong theory: the crash comes with one request too |
| Putting the viewfinder request back through the framework's own records (`CameraCaptureSessionImpl.mDeviceImpl` ...) | Android 17 blocks these fields (`NoSuchFieldException`). Replaced by `X96V.ri()`, which works. |
| Switching a file switch between two shots | no effect: `flag154` reads each file once per app start |
| Fixed-time watchdog | 324 restarted good shots; recovery now reacts to the camera list only |

## 5. Next steps, in order of expected gain
1. **Viewfinder pause by default?** It is opt-in here (6 shots so far). 191's `x96_vfpause191_on.txt` did the same for a fixed
   1.5 s and resumed only on a later capture result; `Vf` resumes on the frame count. With the pause on, pacing no longer has to
   keep the queue full, so the hole after a late frame could be closed with 8-10 requests in flight instead of 6.
2. **GCam's own stills first** works for HDR+ (`G2 S12[0..402]`); make it the default after more shots. For HDR+e it would need
   the 3 s wait in `next150` to be longer than GCam's own burst. The 0.3-0.7 s hole after a late frame remains: more than 6
   requests in flight would close it, but that is what lost frames in 355 and earlier.
3. **Quick successive shots**: handled by the shutter wait. A press during a burst can still make GCam re-send its viewfinder
   request (one frame slips in, 0.9 s hole, no quality loss).
4. **Total time.** One HDR+ photo of 12 frames, ER, 10.0 s: first frame handed to GCam at 0.6 s, then 12 x 0.53 s (our
   preparation about 0.4 s of each: ER on the GPU 0.23-0.27 s, hot pixel / stripe / highlight steps 0.07 s), GCam done 0.5 s
   after the last frame, our final RGB steps 1.9 s (`NIGHT_RGB` 1.6 s), JPEG 0.25 s. So GCam's own share is small and ER is the
   cost. The owner's XMLs carry `x96_log_level` 1 (Full): the 213 RAW probe then runs every 1.8 s during the hand-over and
   costs 0.6 s per 12-frame photo and 1.3 s per 20-frame photo (median; up to 2 s). Light removes that.
5. Second-opinion questions: (1) no extra cost of a cold app was measurable, first and later shots of an app run take the same time;
   (2) no non-capturing pre-warm found for the driver, `CameraCaptureSession.prepare()` would allocate all 32 buffers; (3) avoiding
   the restart is comfort only; (4) see `Watch`; (6) `ImageReader.discardFreeBuffers()` (public API, callable from classes6) returns
   the up to 3 GB of buffers the reader keeps between shots; (7), (8) staging brought no speed, cutting frames (347) is right.

## 6. Rules followed
Unsigned build, exact parent checked by hash, no warm-up capture, no native / noise / merge / shutter-plan change, logging to
`Download/x96.txt`, no XML / APK / vendor files in the repo. The burst, ring, colour and recovery changes are on by default with
off switches, at the owner's request; everything else is opt-in. Driver libraries were only read on the owner's phone and are
not in the repo.
