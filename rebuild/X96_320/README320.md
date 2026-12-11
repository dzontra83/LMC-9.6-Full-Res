# X96_320 — opt-in: leave out `vivo.control.scenery.subfunction` (landscape AF test)

Parent: exact X96_319 (`0e4f9bf2…df9f`). Only classes5.dex changes.

## Evidence
- 319 (log c53842a1): `IllegalArgumentException: Could not find tag for key 'vivo.control.gyroID'` — the key does not
  exist in this HAL; gyroscope version is 1 (= stock's fallback). Dead end; keep item 7 OFF (the exception also skips
  the rest of the session-key block).
- Our session sends `ai_highresolution 1, ultra_highresolution 0, is_ProRaw_on 2, echo.mode 2, scenery.subfunction 5,
  session.uiSwitch_state 2`. RawR's notes: this set was copied from vivo stock running its Pro / "scenery pro" ProRAW
  session (`camera_scenery_pro 1`, `is_pro_mode 1`, ui module 74); "Night AF stayed at infinity" there.
- VivoCamera.apk: `scenerySubFunction = 5` is set only by the Landscape (scenery) module `yb/l.c6` (high-res path) and
  the AI agent; Photo leaves 0 and `c5/h.m` sends the key only when it is 5. So we tell the HAL "Landscape mode".

## What (Experimental item 8 / `Download/x96_noscen320_on.txt`)
Session-key block skips the scenery key and logs `X96_320 session without vivo.control.scenery.subfunction`.
Stills (fire150) unchanged. Menu item 8 + marker153 entry.
Risk: full-size RAW50 may need the key; if shots fail with it on, that answers that too.

Checks: methods equal; only apply, two X96E onClick, marker153 changed; branches; tyck 0; disassembly read; reproducible.
- classes5 `5b29bf94673c6077a4d1d267fd7e8b082acbe81a7e23ff1dd5e0813c37f731dd`
- APK (unsigned) `c4a0bbae55a0b5a9d92275c99d9243f027c996053f58be21b8880ff38eba0f67`
