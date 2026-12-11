> **Superseded by [X96_323_HANDOFF.md](X96_323_HANDOFF.md) — landscape AF fixed, see [LANDSCAPE_AF_FIX.md](LANDSCAPE_AF_FIX.md).**

# X96_311 handoff — 11 December 2026

> **323 (current): LANDSCAPE AF FIXED — session/preview use stock Photo keys (no `scenery.subfunction`, `uiSwitch_state 0`); owner: "perfect, not a single spike". AF-test switches 316–322 removed; menu back to 4 items. Confirm 50 MP stills are still full size** ([README323](../rebuild/X96_323/README323.md)).
> **322 (test build): opt-in uiSwitch_state 0 (stock Photo). Owner: item 8 (no scenery key) best, one spike; 9 alone terrible; 8+9 spiky** ([README322](../rebuild/X96_322/README322.md)).
> **321 (test build): opt-in stock-like preview AF (no 136/152 AF tricks). dumpsys: stock = logical camera 2, CONTINUOUS_PICTURE, weight-0 regions, AF state steady; ours toggles video/hold/AE lock** ([README321](../rebuild/X96_321/README321.md)).
> **320 (test build): opt-in session without `scenery.subfunction=5` (vivo Landscape-mode key; RawR copied the set from stock Pro/scenery-pro ProRAW). 319 gyroID: tag does not exist in HAL — keep off** ([README320](../rebuild/X96_320/README320.md)).
> **319 (test build): opt-in session key `vivo.control.gyroID` = gyroscope version, as stock sends on every session. 318 verified working on device but AF still rescans only in landscape** ([README319](../rebuild/X96_319/README319.md)).
> **318 (test build): opt-in preview `android.jpeg.orientation` from the accelerometer, re-sent on rotation, like vivo stock; 316 key sent on device and did not help** ([README318](../rebuild/X96_318/README318.md)).
> **317 (test build): menu ticks for 314/316 now honoured (marker153 whitelist); 316 key was never sent on device before this** ([README317](../rebuild/X96_317/README317.md)).
> **316 (test build): opt-in `vivo.control.advance_fullsize = 1` on the main session, the key vivo's stock camera sends in 50 MP mode; landscape AF test** ([README316](../rebuild/X96_316/README316.md)).
> **315 (test build): Experimental menu item for 314, 250 AWB item removed** ([README315](../rebuild/X96_315/README315.md)).
> **314:** opt-in 500 ms HDR+e frames, `Download/x96_long314_on.txt`** ([README314](../rebuild/X96_314/README314.md)).
> **313 (current, device-checked): retry limit 3 → 12** ([README313](../rebuild/X96_313/README313.md)), after a first-shot
> HDR+e ER picture came out magenta (12 MP stand-in skipped mode processing). 312 started fine on device.
> **312:** HDR+e keeps GCam's plan when the sensor can deliver it. See
> [README312](../rebuild/X96_312/README312.md). 311 stays the baseline until 312 passes the device test.

## Status
- **311 is the new working baseline** (device check below). 310 is the fallback, 308 the older one.
- **311 = 310 + faster UW stripe correction**, native only. The output should be bit-identical to 310; only speed
  should change. Details, hashes and tests: [README311](../rebuild/X96_311/README311.md).
- 310 device check of 2026-12-11 (4 main + 2 UW): [X96_310_LOG_2026-12-11](X96_310_LOG_2026-12-11.md). UW
  8192×6144 is now verified end to end; no edge strip on any of the six JPEGs.

## Frame-camera geometry (review item) — not changed in 311
The review suggested taking the RAW50 active size from the frame's own camera instead of the `X96ID` system
property. Findings in the 310 DEX:
- `X96ID` is read in 27 methods, including the X96F/R/U constructors and six sites in `acquire.mg160`, which
  wraps each RAW50 frame. The frame objects there (`prw`/`png`, the HAL 8192×6144 buffer) carry no camera ID.
- In the logs, wrapping happens while the burst is captured (within ~1.5 s of FIRE), and a session change logs
  `X96_150 RESET invalidated previous burst and drained buffers`, so frames from a closed camera are not wrapped
  later under the new ID. Lens switching 3→9→5 always gave the right size in the 310 logs.
- A real fix would tag each frame with its camera at `accept150` (keyed by timestamp) and look it up in mg160:
  new bytecode in hot paths, the same kind of change that produced the 309 VerifyError.
Decision: not worth that risk for a race the drain already closes. Revisit only if a log ever shows a wrong-size
frame (a main frame wrapped as 8192×6144, or UW as 8160×…). The unknown-ID fallback to 8192×6144 is unchanged.

## Next
1. Owner: install 311, shoot UW GR1 (flat ceiling + detail), then one main and one tele as controls. Compare
   `PREP_MS` (310 UW ~530 ms/frame) and shot time; look for any visible difference vs 310 (there should be none).
2. Still open from 310: the stress test; TC edges checked OK by owner; AE guard timeout to be watched during
   the consistency plan. Then the rest of in [X96_310_HANDOFF](X96_310_HANDOFF.md), then [CONSISTENCY_PLAN](CONSISTENCY_PLAN.md).

## 311 device check, 2026-12-11 07:01–07:02
Log 3,536 lines, SHA256 `b8ce251fccc13823815300d770e998936ff57242afea6636aa7ac87a50e9a952`; 3 JPEGs (not in git).
- 3 BEGIN / 3 FIRE / 3 JPEG_EXIF, no crash (previous exits USER_REQUESTED / EXIT_SELF).
- UW GR1 ZSL x2: RGB and JPEG 8192×6144; all 34 UW frames `RAW_COLUMN v285 result=255` (correction still on).
  `PREP_MS` ~160–195 ms per frame (310: ~530), occasional 300–980 ms frames. FIRE→JPEG ~14–15 s (310: ~22 s).
- Main GR1 ZSL x1: 8160×6128, PREP ~45 ms/frame, ~11 s, EV −0.33. Unchanged, as expected.
- Contrast-stretched (×12) flat ceiling crop of the UW ISO 1064 shot: no visible row/column stripes.
- First UW shot after opening: 3 BUFFER_LOST / CAPTURE_FAILED, one hit the retry limit, JPEG still saved. Same
  first-shot pattern as 310 (HAL side, before our native step); not caused by 311.
- Bit-identity with 310 can't be shown from different scenes; it rests on the host equivalence test.

## Stress test 1, 2026-12-11 07:18–07:22 (311)
Log 15,982 lines, SHA256 of file not recorded in git; 19 JPEGs supplied (not in git).
- 18 × 50 MP BEGIN/FIRE/JPEG + 2 × 12 MP JPEG, all saved; no crash. Lens/mode switches restart the process
  (EXIT_SELF), as before.
- Covered: 7 rapid GR3 main shots (dark↔bright), lens cycle main→tele→UW→main→TC, SR, ER, GR3, GR1, two 12 MP
  (4080×3064), pause/resume, manual 1/8 s ISO 247, 2× zoom (5792×4344). Sizes correct for every lens.
- AE guard: 12 deferrals, all `released stable` within 0.1–0.5 s; no timeout.
- Only frame failures: 6 CAPTURE_FAILED/BUFFER_LOST on the first shot after opening (known first-shot pattern).
- Not covered yet: HDR+e (all shots enhanced=false), Home/lock or lens switch while a shot is still processing,
  volume-key shutter, real low memory (lowest free 2.98 GB).
- Consistency-plan notes: EXIF exposure bias −0.33 on tele/TC as well as main (UW 0.0); the X96_162 log line for
  GR3 shots reports the Bento ultra-short frame's ET/ISO, while the JPEG EXIF has the base frame.

## Stress test 2: HDR+e, 2026-12-11 07:53–07:56 (311)
Cumulative x96.txt (26,586 lines). New part: 10 HDR+e shots, main ×4, tele ×3, UW ×2 (+1 main), with app
pause/resume between shots.
- 10/10 BEGIN → JPEG, 20 RAW50 frames each, 0 capture failures; sizes main 8160×6128, tele 8160×6144, UW 8192×6144.
- No crash. The two `SIGNALED status=9` exits at 07:21 fall at the 50 MP ↔ 12 MP switches of stress test 1, in
  the foreground, with no crash report: consistent with the app restarting itself (killProcess). Watch, not a bug.
- Owner verdict on HDR+e images: fine.
- Consistency-plan note: in dark HDR+e scenes the RAW50 frames get more exposure than GCam's plan when ISO hits
  the RAW50 cap: `FM_MATCH ratio` 1.45 main (80 ms/ISO 1750 → 127 ms/ISO 1600), 1.25 and 1.57 tele (→ 200 ms/ISO
  3200), i.e. +0.3 to +0.65 EV. All brighter scenes ratio 1.00.
- Still untested: Home/lock or lens switch while a shot is processing, volume-key shutter, real low memory.

## Stress test 3: volume key + interruptions, 2026-12-11 08:03 (311)
Three tele HDR+e shots with the volume-up key (no `X96_144 UI shutter` line before them). Each time the app was
left 4–6 s after FIRE, while processing: screen lock, Home, settings. 3/3 JPEGs (8160×6144), 20 RAW50 frames each,
0 failures, FM_MATCH 1.00. Processing finished in the background and the JPEG was written before/at resume.
Not covered: volume key on main auto ZSL (where the AE guard applies; the guard hooks the on-screen
ShutterButton click, so the hardware key may bypass it), lens switch while processing, real low memory.

## 313 device check, 2026-12-11 10:01–10:06
Four cold starts (force-stop/reopen), startup marker `… X96_312 HDR+e plan rule; X96_313 retry 12; NO WARMUP`, no
crash. Three main HDR+e first shots: 3 failed frames (all resent), 0, 1 (resent); no NO_MATCH, no X96_273 stand-in,
all JPEGs 8160×6128. The shot with 3 resends took ~16 s instead of ~8 s. All HDR+e plans were two-group brackets,
so the 312 single-group rule has still not fired on device. Owner: "seems fine". 313 is the working build; 311 the
fallback.
- 10:14–10:15 (more 313): GR1, ER, GR3 HDR+e after restarts. The GR1 first shot lost 6 frames, all 6 resent (the old
  limit of 3 would have left 3 missing → stand-in); all three JPEGs normal (owner: fine). Again only two-group
  brackets; 312 rule not yet seen on device.
