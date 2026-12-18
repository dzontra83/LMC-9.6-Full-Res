# X96_335 — opt-in DCG HDR+e ISO fix (÷8)

Exact parent: X96_334 (`8dbea843…15413`). Only classes5 changes (`X96V.pv` + marker). Switch:
`Download/x96_dcgiso335_on.txt`. 333/334 lamp recolouring, 331/332 switches unchanged.

## Why
- Owner 19:59 log, 12 MP DCG HDR+e: frames came back at **exactly 8× GCam's planned ISO** with the planned exposure time
  (tele plan 60.4 ms / ISO 391 → 60.4 ms / ISO 3128; main plan 33.3 ms / ISO 377 → 33.3 ms / ISO 3012). 3 stops over the plan,
  so HDR+e, which plans short frames to keep lamps, clips them like ZSL. 8.0 = the DCG data scale
  ((8696 − 1024) / (1023 − 64)).
- 12 MP HDR+e requests go from GCam straight to the driver: no X96_149 / 157 / 186 plan lines in 12 MP. 50 MP (GR3)
  captures at the plan and keeps the lamps (owner 20:01 photo) — the target look.
- 333/334 (final-RGB recolouring) works (spots white) but cannot shrink a clipped spot; stop tuning it.

## What
`X96V.pv` sees every GCam request while it is still a `CaptureRequest.Builder`. At its start, when: switch on, 12 MP,
CONTROL_CAPTURE_INTENT = 2 (still / HDR+e frames), rear camera 3/4/5/9, and the request carries
`vivo.control.forceSensorMode` (the DCG XML is active — normal 12 MP is never touched):
`SENSOR_SENSITIVITY = max(50, ISO / 8)`; log `X96_335 HDRE_ISO id=<cam> mode=<17/19/23> ET=<ns> ISO <requested> -> <new>`.
A builder that still holds the value 335 wrote is not divided again (X96B335 / X96V335).

## How to read the test
Per shot: the `HDRE_ISO` lines show what GCam requested; the shot's `X96_162 JPEG_EXIF … refISO` shows what the driver
delivered.
- requested ≈ plan (≈ 391) and refISO ≈ new × 8 (≈ 400): the driver multiplies by 8 in DCG; frames now at the plan → lamps
  should keep their gradient, the picture as bright as before.
- requested ≈ 3128 (GCam asked for ×8 itself) and refISO ≈ new: also at the plan now.
- refISO unchanged: the driver ignores the request in DCG → different route needed.

## Checks
tyck 0 (pv), refck 0, outsck 0, dex layout 0, disassembly read. The first build had a register clash (the camera2 keys
reused `v1`, the properties map, so `Map.get` / `put` would have hit a key object at run time and the catch would have
silently skipped the change) — **not caught by tyck / refck** (interface receivers are not type-checked); found by reading
the disassembly, fixed (keys in `v5`). Reproducible.
- classes5 `a29bc9f7195ceeed22b9ff1628be597ecca2ccab3c55523f9ddf145688245869`
- APK (unsigned) `45fb64aa3f4e776f7aceef4f014ecb1fad1c36e35d330021f7db3ce93dd3a179`

Usage: `python3 build335.py XENIUS_X96_334_UNSIGNED.apk XENIUS_X96_335_UNSIGNED.apk`

## Result (owner 2026-12-12 20:10: "much better")
- **Confirmed: in DCG the driver multiplies the requested ISO by 8.** Main HDR+e: GCam asked 287, 335 sent 50, driver
  delivered **400** (50 × 8). Tele HDR+e: asked 732, sent 91, delivered **727** — exactly GCam's plan. No EX.
- HDR+e lamp beams now keep their gradient like 50 MP GR3. ZSL shots are unchanged (still viewfinder frames, lamps clip).
- Floor: ISO 50 × 8 = 400 is the lowest DCG ISO, so plans below 400 still land up to that much over (main: 287 → 400,
  +0.48 EV). Next: below the floor, shorten the exposure time instead (same ET × ISO).
