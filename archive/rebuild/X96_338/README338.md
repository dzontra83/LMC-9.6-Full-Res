# X96_338 — DCG night viewfinder may slow to 7 fps (default on)

Parent: exact X96_337 (`33ddda0c…1ac962`). Only `classes5.dex` changes (`X96V.pv` + marker string; one new field
reference `CaptureRequest.CONTROL_AE_TARGET_FPS_RANGE`).

| | SHA256 |
|---|---|
| APK (unsigned) | `2f2b0efe2c634e52a1fc769f3a802374e31ea25f890f5a640f1b3cf19f12eafe` |
| classes5.dex | `ee197ff1c3441194b5ad6bf3274e5d3db853073396051000f67497dae9d90aaf` |

## 337 result (owner 2026-12-13 00:37)
Tele DCG night HDR+e: plan 333 ms / 230 ms @ ISO 5100 → delivered 531 ms / 367 ms @ 3200, no boost. 100 % crops sharp,
clean. All 5 shots of the 00:3x log finished; app exits were EXIT_SELF (XML reload) + one force-stop.

## Why
Owner 00:41: night ZSL, especially tele, really dark. Tele DCG ZSL frames: 20 ms @ ISO ~4000–5300, no boost
(104454361, 105353364, 103854414) — ~1/16 of the light of a 337 HDR+e frame. 12 MP ZSL uses viewfinder frames at the
driver's own exposure, capped by the frame rate.

## What
At the start of `X96V.pv`: 12 MP, intent PREVIEW (1) or ZSL (5), rear 3/4/5/9, request carries
`vivo.control.forceSensorMode` → `CONTROL_AE_TARGET_FPS_RANGE = [7, 30]` unless GCam's range already starts at ≤ 7.
[7, 30] is in every rear camera's `aeAvailableTargetFpsRanges` ([15, 30] is not offered). The driver's AE decides
when to slow down (up to ~143 ms per frame); bright scenes keep 30 fps. `Range.create` via reflection (no new method
ids), created once (System property `X96R338`).
Log (only when the line changes): `X96_338 DCG_FPS id=<id> intent=<n> <GCam's range> -> [7, 30]`.

## Test
Night ZSL in DCG, tele and main: `JPEG_EXIF refET` should go above 20 ms; check preview smoothness and blur.
If the driver ignores the range in DCG, refET stays 20 ms (then option 2: fresh capture at GCam's plan).

Checks: build asserts (parent hashes, unchanged methods equal after string + field remap), tyck / refck / outsck /
dexlayck 0 problems, disassembly read by hand. Note: an exception in the block would skip the rest of pv for that
request (pv's single catch returns); every call used exists since API 21.
