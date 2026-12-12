# X96_332 — opt-in lamp highlight AE for 12 MP (DCG)

Parent: exact X96_331 (`14f112b8…48d76`). Only classes5.dex changes (`acquire.hp278`, `acquire.apply`, startup marker).
Switch: `Download/x96_hlev332_on.txt`. 331's level logging stays available (`x96_levels331_on.txt`).

## Why
DCG XML (main / UW white 8300, tele / TC 15700, black from the driver) fixed brightness and the lavender colour of the
lamp spots (now 252 / 252 / 251), but the spots are large: 331 showed the RAW itself clipped there. Code check: in 12 MP
ZSL the shot uses the viewfinder frames at the driver's exposure (no X96_186 plan lines in 12 MP), and all X96 EV offsets
(230 / 231 / 278 / 291) sit behind `on()` on the AeShotParams path, i.e. 50 MP only — which is also why 291 never kicked in.

## What
1. hp278, every 4th RAW_SENSOR 12 MP frame (frames 2, 6, 10 …; 331 uses 0, 4, 8 …), 1/64 sampling as in 331: share of
   samples at or above the clip threshold (main / UW 8600, tele / TC 16300) → clipped share ×1e5.
   AE compensation state per camera: share > 200 (0.2 %) → −2 steps, down to −10; share < 20 → +2 back to 0; between: hold.
   Camera change resets. Log on change: `X96_332 HL_EV id=<cam> clipped x1e5=<n> -> AE comp <n> (x0.1 EV)`.
   (The driver's AE step is not logged; LMC lists the range as −40…40, so one step is most likely 1/10 EV.)
2. apply, 12 MP request branch: GCam requests of that camera get `android.control.aeExposureCompensation` = state
   (only when non-zero). GCam gets the real, lower ET / ISO in the frame metadata; like X96_202/203 (ER/SR ZSL ×0.6,
   device: nice) it is expected to bring the room back up by TET while the lamps keep detail.

## Test
Switch on (and `x96_levels331_on.txt` too, for the numbers), force stop, 12 MP, lamp scene on main and tele; compare
with the switch off. Expected: `X96_332 HL_EV … -> AE comp -2 … -10`, lower ISO / ET in the zsl lines, smaller lamp
spots, room about as bright. If the room just gets darker, GCam does not normalise in 12 MP ZSL → back to the drawing board.

## Checks
tyck 0 (apply, hp278); refck 0; outsck 0; dex layout 0; disassembly read (state machine, request hook). The clipped-share
loop was run in an emulator on three synthetic frames (main 0.64 % clipped, UW none, tele 6.2 %) and matched a Python
reference exactly. Reproducible.
- classes5 `5017ac8084f8ce7bfcaab525556bf056c6da325249dad7fe967d7e52dfe314c0`
- APK (unsigned) `34b8a73a515ef4497d215855dbf8fa1f051f8ab660f22bf6efaf4cbde04f15b4`

Usage: `python3 build332.py XENIUS_X96_331_UNSIGNED.apk XENIUS_X96_332_UNSIGNED.apk`

## Result (owner test 2026-12-12 evening, night street + indoor, 54 HL_EV changes, no EX)
- The control loop works (−2 … −10, back to 0 when the lamps leave the frame), owner: pictures look fine.
- **But at night the RAW exposure did not change**: main stays ISO 3200 / 30 ms, tele ISO 6400 / 50–60 ms (sensor
  limits in DCG); the driver applied the AE compensation to its post-RAW boost only (main 525 → 384, tele 470 → 306–416).
  331 still shows the same clipping (16382 / 8696, hundreds of samples at the ceiling). So 332 cannot shrink lamp spots
  when the sensor is at its exposure limit; it can only act indoors / dusk, where ISO or ET is below the limit.
- Open: an indoor lamp test below the ISO limit (on vs off) to see whether the RAW exposure drops and GCam keeps the room
  bright; otherwise night lamp protection needs a shorter ET set directly (manual exposure on the ZSL stream).
