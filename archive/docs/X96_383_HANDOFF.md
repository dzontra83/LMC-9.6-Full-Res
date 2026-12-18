# X96_383 • Autofocus under lamps

16 December 2026 · vivo X300 Ultra · test build · parent X96_382

**Status** — Verified on the host. Lamp performance, tap response, near-to-far tracking and image sharpness still need a phone test. Keep 382 as the device-tested baseline. See [build instructions and hashes](../rebuild/X96_383/README383.md).

## What 382 actually does

The [AF handoff](https://github.com/dzontra83/LMC-9.6-Full-Res/blob/d4805a57e44102b88efd9ac9356dc4493c4af6fc/docs/AF_HANDOFF_2026-12-16.md) describes a moving lens while the camera reports passive focus, including a change from 0.93 to 4.05 diopters. That can happen even at 10 ms exposure. The original lamp log was unavailable for this build. Its summary did not establish an infinity lock. A request for 0.0 with continuous AF active does not establish one either.

Reading the uploaded 382 bytecode identified three different uses of X96FD in acquire.fire150. The early message at offset 1576 predicts the outcome before the decision. The physical telephoto path at 1711 locks by default unless x96_tele_aflock208_off.txt is present. The main path at 1786 locks only with x96_main_aflock212_on.txt. Otherwise it normally changes idle continuous-picture AF to continuous-video. Both legacy lock paths accept zero. In the host reproduction, after three stationary readings at 0.93 D followed by a moving 4.05 D reading, the enabled 382 locks used 4.05 D. With the same sequence, 383 chose 0.93 D. This tests the request decision only.

## What 383 changes

1. **50 MP focus.** The normal main profile (ID 3) and physical tele (ID 5, respecting its existing opt-out) use a fresh stationary sample. Main no longer requires the old opt-in file. The motion profile on main avoids the new lock. X96V.vf reads the actual preview or ZSL request and result together. It checks increasing sensor timestamps, positive finite focus distance, stationary lens and a focused state. Passive focus needs three qualifying readings within 0.10 D of the first, with at most 250 ms between callbacks. An explicit focused lock needs one stationary result. Movement cannot supply a new distance. A shot must match the current camera and session and be younger than 1.5 seconds. Without a usable sample the new path keeps autofocus active. X96FD remains available to older consumers.
2. **Main viewfinder.** After 500 ms of stable focus, a moving lens that still reports passive focus and jumps at least 0.30 D can trigger a brief hold. This avoids freezing every stationary scene. It uses the existing repeating request path, restores the retained builder, and checks expiry on incoming frames at 850 ms. Triggers, camera changes, a replacement repeating request or more than one stop of exposure-product change can release it earlier. The original dark-focus logic, AF region checks, preview mode and motion profile take priority. The detector has no gyro-based pan test. A quick change of subject at similar brightness may feel sticky. A driver that never reports stationary focus may never qualify.
3. **Main preview anti-banding.** Only an AUTO setting on an eligible auto-exposed preview or ZSL request changes to 50 Hz, and only if the camera reports support. Explicit choices stay intact. The app never rounds shutter time or rescales ISO for this change. AF_FRAME reports req_AB and res_AB. A returned 1 means 50 Hz was reported. It cannot confirm flicker removal.

Only classes5.dex changed. The X96_323 landscape session keys, 382 native highlight handling, DCG processing, still exposure plans, merging and warm-up policy are unchanged. The 12 MP DCG still request gets no new forced distance. The main preview changes can affect both capture modes.

## First phone run

1. Sign with the usual key, keep the existing XML and open a normal main-camera profile. Use more than five ZSL frames for the first run. Start with no 383 off files. Save any previous Download/x96.txt separately before opening the camera.
2. Hold the phone upright at a fixed distance from fine print under the problem lights for 10 seconds. Watch the viewfinder for focus changes. Tap a near target, then a far one. Check that the indicator responds and the new subject comes into focus.
3. Take three 50 MP photos and three 12 MP DCG photos of the same subject. Check sharpness in the originals. Save the fresh Download/x96.txt and the photos. A brief landscape pass and one telephoto shot are useful follow-ups.
4. In the log, check for X96_383 in the long build marker. Look for AF_STABLE lock with d, last_d and age_ms, or AF_STABLE no usable sample. Compare those decisions with X96_151 AF_RAW requests. Look for AF_HOLD start and release and inspect AF_FRAME req_AB and res_AB. To compare runs, open offline/AF_log_check.html locally. It separates requested and measured distances and counts large changes per observed second. Deliberate refocusing can also produce large changes.

## Isolate a regression

Create one empty file directly in Download, force-stop and reopen the camera. Remove it and restart to re-enable that change. All three features are enabled by default.

| Symptom or comparison | File | Effect |
| --- | --- | --- |
| Near-to-far or panning feels sticky | x96_afhold383_off.txt | Disables only the short preview hold |
| Compare AUTO under lamps | x96_antiflicker383_off.txt | Keeps the original preview anti-banding choice |
| Compare 50 MP shutter behavior | x96_afstable383_off.txt | Restores 382 lock rules, including the original zero-distance behavior and main opt-in |

## Verification record

The unsigned APK has 2,565 entries. The builder checked CRCs, stored-entry alignment and all other payloads against 382. Four DEX checkers reported zero problems, including type and reference checks across 247 helper methods. The 19 autofocus tests cover the parent regression, invalid values, timeouts, manual requests, taps, session resets, repeated timestamps, hold release, failed request building and switches. Host checks cannot establish Android runtime compatibility or real camera behavior.
