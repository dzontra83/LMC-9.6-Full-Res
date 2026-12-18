# X96_319 — send `vivo.control.gyroID` like the stock camera (landscape AF test)

Parent: exact X96_318 (`ba2fa4a1…07ee`). Only classes5.dex changes.

## Evidence (318 log fb9b82c9)
318 worked as built: accelerometer registered, landscape detected (device 270), preview re-sent with
`android.jpeg.orientation=0` (GCam had sent a fixed 90). AF still unstable. Same darkness (ISO 4551, 60 ms):
portrait preview (lines 3918–4169) 137/139 frames FOCUSED, no scans; landscape (2574–3708, 4244–4810) 175 + 77
PASSIVE_SCAN frames with the lens moving. So the HAL's continuous AF behaves differently by orientation and the
jpeg orientation is not the input it is missing.

## Stock
`c5/h.m` sets session key `vivo.control.gyroID` on every session from `SessionParam.mGyroid`; the base module
(`c9/d.s()`) fills it with `c9/d.y()` = `getDefaultSensor(TYPE_GYROSCOPE).getVersion()` (1 if no gyro). Third-party apps
never send it. Continuous AF rescans on detected camera motion; a wrong gyro identity / axis mapping would be
orientation-dependent.

## What (opt-in: Experimental item 7 / `Download/x96_gyro319_on.txt`)
- `startGyro205`: stores `Sensor.getVersion()` of the gyroscope (reflection) as `X96GYROV319`; logs `X96_319 gyroscope version=N`.
- `apply` session-key block (cameras 3/4/5/9): adds `vivo.control.gyroID = N`; logs `X96_319 session key vivo.control.gyroID=N`
  (or `... not sent: gyroscope version unknown`).
- Menu item 7 + `marker153` entry.

Checks: methods equal; only startGyro205, apply, two X96E onClick, marker153 changed; branches; tyck 0; disassembly read;
APK byte equality/alignment; reproducible.
- classes5 `2eebca4ae035d044b342c0dec105a6a35c6a728ec10b20ba38c5a23e901be683`
- APK (unsigned) `0e4f9bf2fe3da748b38a023cdc66a9aa36f47ea1062f2636ef8cf6d9d13bdf9f`
