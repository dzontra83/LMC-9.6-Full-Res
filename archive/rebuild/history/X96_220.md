# X96_220 — 219 rev 2 + GR1 with LMC's Sabre MTK fix off, like GR3 (test build) — FAILED, do not use

**Device result (owner 13:48):** GR1 with the fix off gives a completely black picture. Merge 1 (Sabre) really needs
LMC's Sabre MTK fix on this phone, so the X96_116 note is confirmed and the fix is not a variable we can change for
GR1. Current build stays **X96_219 rev 2** (GR1 keeps the user's setting = on). The warm-shadow question continues
without this lever (see X96_219 diagnostics).

Owner (13:34): "Try making it off as in GR3, to test".

## Why it was on

- GR3 turns LMC's "Sabre MTK fix" (`lib_merge3_sabre_fix_key`) off since X96_116: with it on, merge 3 made blocks on
  moving subjects.
- GR1 (merge 1) kept the user's setting because the X96_116 note says "merge 1 needs it" (ER / SR run with it on).
  That was never tested for GR1. It is one of the differences between GR1 and GR3 while GR1 shows a warmer white
  balance on some shots (see X96_219).

## Change (helper only; native lib identical to 219)

- LMC's `RamPatcher.NoiseModelLock` asks `acquire.equals()` and writes the stock bytes (fix off) when it returns true.
  The same `equals()` also drives `Lmod/add.merge_method_set` (merge 3 for GR3).
- GR1: `equals()` now returns true **only when called from NoiseModelLock** (helper `nml220`, stack check), so the
  MTK fix goes off and GR1 still keeps merge 1 (merge_method_set sees false, merge217 sets override 1 as before).
- GR3, ER and SR are unchanged.
- `x96_gr1_mtkfix220_on.txt`: GR1 keeps the user's setting again (219 behaviour).
- NoiseModelLock runs when the app starts: **after switching to GR1, close the app fully and reopen it** so the fix
  state is written for GR1.

## Log

- At app start in GR1: `X96_220 GR1 (50 MP): Sabre MTK fix off (RamPatcher.NoiseModelLock)`.
- Every GR1 shot: `X96_219 GR1 shot iso=… Sabre MTK fix pref=N (GR1: off) | …` (`(GR1: pref kept)` with the marker).
  `pref` is LMC's switch; `(GR1: off)` is what GR1 applies.

## What to test

GR1 vs GR3 (and GR1 with `x96_gr1_mtkfix220_on.txt`) on the same scene, tripod: colour / white balance (warm
shadows), detail, and a moving subject (the blocks the fix caused in merge 3; if merge 1 really needs the fix,
this is where it would show).

## Tests

- `test_220.py` (Dalvik interpreter on `classes5_220.dex`): 122 checks PASS — GR1 + NoiseModelLock → true (logged),
  GR1 + merge_method_set → false, marker → false, GR3 unchanged (true, X96_116 log), ER / SR → false, GR1 shot log
  text; all 219 checks.
- `tyck.py`: 198 methods, 0 problems. Native tests as in 219 (lib unchanged).

## Build

```
python3 patch220.py helper_gen.py        # from the 219 rev 2 helper_gen.py (SHA 5406eb1c…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_220.dex
python3 sysz_run.py build_x96_220.py rebuilt_174.apk XENIUS_X96_220_UNSIGNED.apk   # lib = 219's
```

| Item | SHA-256 |
|---|---|
| APK (293,566,061 B, unsigned) | b129319cb5858334ce882b4b9919e3993671733c24c08fae7ea5ea3639f48a80 |
| classes5_220.dex | a5252266c675355eedb153d94993761a4982bf147889ca452d7274446892e386 |
| helper_gen.py (patched) | 0558722b8f9fac16dd3a388839cf13b2452182739e0a34b39b9e8f2adf550d89 |
| libx96cfa187.so | f6a4dbfbb359aeced735cabfb3481a2bb9d42d95b88780c73157f024fb9a4102 (= 219) |

Everything else (GR1 colour detail, per-ISO sharpness default, diagnostics): see [X96_219](../X96_219/README.md).

## Credits

Original code. Idea credit for the quad-corrected Sabre pieces: MSL GCam (Cocco-san / Bunsaku) and juhana. RAW
pipeline credit: Ed (RawR).
