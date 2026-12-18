# X96 411 / 412 — skip the 329 first-frame wait on a proven warm same session

Parent: **410** (classes5 `99d83d04…`). Only classes5.dex changes; all other 2565 APK entries are copied byte-for-byte.

| Build | Behaviour | Switch |
|---|---|---|
| 411 | opt-in | active only when `/sdcard/Download/x96_warm411_on.txt` exists |
| 412 | **default ON** | disabled (= exact 410) when `/sdcard/Download/x96_warm411_off.txt` exists |

Markers are cached per process (flag154): force-stop the app after creating/deleting one.

## Rebuild
```
python3 build411.py XENIUS_X96_410_UNSIGNED.apk XENIUS_X96_411_UNSIGNED.apk
python3 build412.py XENIUS_X96_410_UNSIGNED.apk XENIUS_X96_412_UNSIGNED.apk
```
Uses `../X96_406_410/build404.py` (repack). The parent classes5 hash is asserted; every unchanged
method is disassembled and compared to the parent (only the startup build-info string differs).
`reloc306.py` here is the 405 relocator with the placeholder name changed to `ztemp411`; it inserts an
unused `LX96V;->ztemp411(Object,Object)V` (return-void) at method index 145 (all later methods shift by one).

## Changed methods (see X96_41x_changed_methods.txt)
| Method | Insert | Effect |
|---|---|---|
| `Lacquire;->fire150` before old 3354 | marker check; `props.get("X96W411") == session` → log `X96_411 warm same-session: 329 first-frame wait skipped`, goto old 3514 (existing 329 bypass) | otherwise falls into the original 3354 (v3=1, remove X96G329) |
| `LX96C;->result150` before old 38 | `props.put("X96W411", session)` | only inside the block where the 329 first frame arrived and the rest of the burst was submitted |
| `LX96C;->onCaptureFailed` @9, `onCaptureBufferLost` @9 | `props.remove("X96W411")` | any failure → next shot protected again |
| `LX96C;->onCaptureSequenceAborted` @0 | getProperties + remove | same |
| `Lacquire;->run` @764 (366 soft reset), @794 (366 restart) | remove | stall paths clear warm state |

Registers: fire150 uses only v3/v4 (both overwritten by the original 3354/3355); no conflicted register is
read (the 405 v2 VerifyError cause). No new fields/types; state is one System.properties key.

Not changed: 9+8 split, 410 AE guard, 356 OFF, 404 thermal, 390 OFF on ID3, 393 guards, AF/OIS, processing graph.

## Why 410 waited on every ID3 shot (verified bytecode)
`fire150` 3245–3259 calls `X96P358.put("burst", list)`; X96P358 is a `set_progress` (classes6) whose
`put("burst")` returns `Order.take(list)`. `take` first checks `flag154("x96_gfirst358_on.txt")`, which on
ID3 is hard-wired false since 406 (logs `X96_390 ID3 GCam-first disabled by design`). put returns null →
3354: v3=1 and **X96G329 removed** → the same-session sentinel at 3362–3368 can never match → first-frame-only
path (~0.55–0.6 s) on every shot.

## Test 2026-12-18 (411, marker on) — results/x96_411_test_20261218_excerpt.txt
| # | Case | 329 | First pick | Last pick |
|---|---|---|---|---|
| 1 | cold GR1 | wait | 657 | 2781 |
| 2 | same session, shot 1 had BUFFER_LOST frame 35 (retried, 17/17 delivered) | wait (protection restored) | 1131 | 1926 |
| 3 | warm | **skipped** | 569 | 1753 |
| 4 | warm | **skipped** | 593 | 1898 |
| 5 | warm | **skipped** | 565 | 1790 |
| 6 | reopen GR1 | wait | 649 | 2003 |
| 7 | GR3 (camera restart) | wait | 1094 | 2112 |
| 8 | GR1 (camera restart) | wait | 697 | 2153 |

All 8 shots: 17 frames to GCam, done toast, no stall/restart/tombstone, no VerifyError.
JPEGs 6128x8160, 1/30 s, ISO 68–199; 100% crops of warm shots 3–5 show no ghosting/misalignment,
exposure/WB consistent with protected shots. Scenes and ISO differ → timings are indicative only.

## Still to test (412)
- Startup log contains `X96_412 warm same-session 329 skip ON by default`.
- Without any marker: shot 1 `X96_329 gentle`, shots 2+ `X96_411 … skipped`.
- `x96_warm411_off.txt` + force-stop → identical to 410 (gentle every shot, no X96_411 line).
- Fast AE change (dark → bright window, shoot immediately) and low light on warm shots.
- ≥5 shots per condition, same scene, for real latency distributions.

## Rollback
1. `touch /sdcard/Download/x96_warm411_off.txt` + force-stop (412) or delete `x96_warm411_on.txt` (411) → 410 behaviour.
2. Reinstall signed 410 (then 409 / 406).
