# X96_324 — burst stall watchdog

Parent: exact X96_323 (`3dcb2935…42ea`). Only classes5.dex changes.

## Problem (pre-existing)
Sometimes a night HDR+e burst (~120–200 ms × 28 full-size frames) gets **no answer at all** from the camera HAL: no RAW
frames, no failures, preview results stop too — until the owner leaves the app; reopening works. Logs 8771d236 (313/315)
and 96e0b382 (323); 2 of 9 such bursts; no common factor found in our logs (time since open, memory, VF state, fallback).

## What 324 does
- `fire150`, right after `captureBurst`: clears `X96WD324`, creates a watchdog `acquire` instance (`ae309View` null,
  `ae309Session` = this burst's generation object) and posts it on the burst handler with `postDelayed(…, 5000)`
  (reflection, same mechanism as the 310 AE guard).
- `X96C.onCaptureCompleted / onCaptureFailed / onCaptureBufferLost`: heartbeat `X96WD324` = any answer for the burst.
- `acquire.run()` view-null path: when `ae309Session` is set it is the watchdog. It does nothing if the generation changed,
  a heartbeat arrived, the session is gone (`X96S`), the shot is manual exposure (`X96MANUALNS`, may be long) or
  `Download/x96_wd324_off.txt` exists. Otherwise: log
  `X96_324 STALL: no answer from the camera 5 s after the burst was sent -> restarting the camera (shot lost)` and
  restart like the LMC menu does (`mod.add.camera_fast_restart = 1; mod.add.onRestart()` → relaunch CameraActivity,
  process exit). The stuck shot is lost; the app comes back by itself instead of freezing.
- Not a warm-up; answered bursts are unchanged (first RAW normally 0.5–0.7 s after FIRE; 500 ms frames ≈ 1.5 s).
- Kill switch: `Download/x96_wd324_off.txt` (then it only logs `X96_324 STALL detected, watchdog off ...`).

## Checks
Methods equal; only fire150, run and three X96C callbacks changed; branches land on instructions (a self-loop in the
first draft — not-a-watchdog branch pointed at the block start — was caught by disassembly and fixed: it now jumps to
the original startup code); tyck 0; APK byte equality/alignment; reproducible.
- classes5 `de3a50e8e5bfbdaa865f844b718d4588548d356f69b04157898630e6ece7dd01`
- APK (unsigned) `ddc91de42dfc824e2b3866ef0b4e140b7805afdf15f0c44c608d000e6169fac3`

## Device test
Normal use (incl. night HDR+e). Expect no `X96_324` lines on good shots. On a stall: the STALL line, then a new startup
marker within a few seconds. Also check: startup normal, menu restart normal, manual-shutter shots unaffected.
