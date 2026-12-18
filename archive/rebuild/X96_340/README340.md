# X96_340 — stall watchdog off by default

Parent: exact X96_339 (`a409be12…6000`). Only `classes5.dex` changes (`acquire.run` + marker string).

| | SHA256 |
|---|---|
| APK (unsigned) | `b15e0ff4fd3285f9d847ac2483d60287b50537f9f56f0e9b262f5b89255cabee` |
| classes5.dex | `4812b51fdbdcd1cc16e0eaf943073a8ca493992ff587d11d2443eedee7e82766` |

## Why
Owner 2026-12-13 07:09: the 324 watchdog restarted the camera twice right after switching from the DCG XML to the
50 MP XML although the picture had started processing (no log). Likely a slow cold first 50 MP burst (> 5 s to the
first callback after the 12 MP DCG → 50 MP sensor change + cold GCam engine), cf. MSL's fix of a false 15 s timeout
with separate per-stage timers. Owner 07:11: kill the watchdog.

## What
`x96_wd324_off.txt` check → `x96_wd324_on.txt`, branch inverted. Without the file: a stall is only logged
(`X96_324 STALL detected, watchdog off by default (x96_wd324_on.txt turns it on): no restart`). With it: 324 behaviour.

Checks: build asserts, tyck / refck / outsck / dexlayck 0 problems, disassembly read.
