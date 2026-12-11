# X96_323 — landscape AF fix made permanent (stock Photo session keys)

Parent: exact X96_322 (`efdb02af…545d`). Only classes5.dex changes.

## Root cause
The vivo key set every third-party 50 MP app on the X300 Ultra sends (from RawR's probe) was copied from vivo's stock
camera in its **Pro / Landscape ("scenery pro") ProRAW** session. Two of those keys put the HAL into non-Photo behaviour:
- `vivo.control.scenery.subfunction = 5` — in VivoCamera.apk only the Landscape module's high-res path (yb/l.c6) and
  the AI agent set 5; Photo never sends the key.
- `vivo.control.session.uiSwitch_state = 2` — Photo always sends 0 (bit mask changed only by video modules).
With key40 the HAL treats us as vivo's camera, so it ran Landscape-mode AF: preview AF rescanned/parked near infinity,
mostly with the phone held sideways. Owner A/B (2026-12-11): 320 alone best (one spike), 320 + 322 **"perfect, not a
single spike"** (log 9170abe3: both keys confirmed in the session, no errors).
Not the cause (tested): `advance_fullsize` (316), preview `jpeg.orientation` (318), `gyroID` (319, tag not in HAL),
our dark-scene AF machinery (321: removing it made AF much worse — it stays).

## What
- `acquire.apply`: `scenery.subfunction` always left out; `uiSwitch_state` always 0 (session + preview requests).
  Logged per session as `X96_323 session: stock Photo keys (no scenery.subfunction, uiSwitch_state 0)`.
  50 MP stills (`fire150` / `warmInner282`) still carry the old values — **full-size shots still to be confirmed on device**.
- AF-test switches 316/318/319/321 hard-disabled (flag results forced to 0; Download txt files no longer act);
  319's gyro-version probe nopped.
- Experimental menu back to 315's 4 items (long HDR+e, highlight priority, RAW dump, bright-area EV).

Checks: methods equal; only apply, sm, ov, startGyro205, two X96E onClick changed; branches; tyck 0; disassembly read;
APK byte equality/alignment; reproducible.
- classes5 `d42dc408664a3bd76d93e24cb6a94bb9716cad28a6371dbf0a8ec2c062bfccc5`
- APK (unsigned) `3dcb293579afbab2608f83b52cc08ebd773fae32c1cf78554c6b5229062942ea`

## For RawR / Ray
Leave out `vivo.control.scenery.subfunction` and send `vivo.control.session.uiSwitch_state = 0` in the session and
repeating preview requests.
