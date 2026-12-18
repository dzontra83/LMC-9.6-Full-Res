# X96_371 — GR1 viewfinder smooth while a photo processes (235 / 239 on by default again)

Exact parent: X96_370 (APK `6c6d8c0d…731f`, classes5 `cf70e7bc…7d44`). Only `classes5.dex` changes: `acquire.gpu235`
(4 instructions, same length) and the startup marker text. No change to capture, exposure, colour, noise or merge.

## Why
Owner 2026-12-15: "after a shot is fired, viewfinder is choppy". Screen video (14:01, main camera, GR1): after each shot
13-15 display holes of 125-159 ms, one every ~235 ms, for ~3.3 s while GCam processes; the camera keeps delivering
viewfinder frames at 33 ms (log). That is the signature X96_235 was made for: GCam's Sabre merge draws on 50 MP targets
are single GPU jobs of up to ~0.15 s, and the viewfinder cannot be drawn until each one ends.

- X96_235: GCam's GL processing contexts at LOW GPU priority (`EGL_CONTEXT_PRIORITY_LOW_IMG`).
- X96_239: GCam's large off-screen draws split into 2 Mpx scissored strips with a flush between them (device: smooth).
- X96_343 made both opt-in (`x96_gpulow235_on.txt`, `x96_gpusplit239_on.txt`) after one tele GR1 timing
  (last frame -> JPEG 8.2-10.0 s without, 10.6-10.9 s with). Logs from 344 on: `gcamContexts=0 lowered=0`, `split=0`.

## Owner's A/B (X96_370, 14:24-14:26, main GR1, same room)
| shot | 235 + 239 | GCam frames | all frames in -> GCam done | all frames in -> JPEG | shutter -> JPEG |
|---|---|---|---|---|---|
| 14:24:36 | on (6 contexts lowered, 70 draws -> 762 strips) | 17 | 7.1 s | 8.9 s | 12.3 s |
| 14:24:54 | on (6 lowered, 152 draws -> 1650 strips) | 20 | 9.8 s | 11.7 s | 16.1 s |
| 14:25:37 | off | 20 | 9.1 s | 11.0 s | 15.4 s |
| 14:25:57 | off | 17 | 8.4 s | 10.5 s | 12.7 s |

No consistent speed difference (one pair faster with them, one slower; X96_253 measured 11.8 s on vs 12.5 s off).

## Change (`acquire.gpu235`)
| pc | X96_370 | X96_371 |
|---|---|---|
| 1 | `const-string 'x96_gpulow235_on.txt'` | `'x96_gpulow235_off.txt'` |
| 7 | `if-nez v0` (LOW only with the file) | `if-eqz v0` (LOW unless the off file exists) |
| 10 | `const-string 'x96_gpusplit239_on.txt'` | `'x96_gpusplit239_off.txt'` |
| 16 | `if-eqz v0` (split only with the file) | `if-nez v0` (split unless the off file exists) |

Default mode 7 (1 LOW priority, 2 split, 4 X96_240 Sabre capture) instead of 4. Both `*_off.txt` strings were still in
classes5 from 235 / 239 (unused since 343), so no new strings except the marker.

## Switches (Download, read once per app start: swipe the app away after creating one)
- `x96_gpulow235_off.txt`: GCam's contexts keep the default GPU priority.
- `x96_gpusplit239_off.txt`: one GPU job per GCam draw.
- Both: X96_370 behaviour. 343's `*_on.txt` files are ignored now (they can stay). `x96_sabrecap240_off.txt` unchanged.

## What the log shows
`X96_235 GPU_PRIO hook rc=1 mode=7` after start (`rc=-2` first is normal: GCam's library not loaded yet, retried), and
on each GR1 `X96_217 SABRE_QUAD` line `X96_235 GPU_PRIO gcamContexts=6 lowered=6 … granted=12547` and
`X96_239 SPLIT large=70 split=70 strips=762 … rc=1027`.

## Build and checks
`python3 build371.py XENIUS_X96_370_UNSIGNED.apk XENIUS_X96_371_UNSIGNED.apk`
- Every other method equal to 370 after string remapping; APK CRC, byte equality, alignment PASS.
- `python3 test371.py`: 18 checks, the BUILT gpu235 in a Dalvik interpreter: mode for all 8 combinations of the three off
  files, 343's on files ignored, rc log only on change. Fails on X96_370's classes5 (mode 4 by default), as it should.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); disassembly read.
- classes5 SHA256 `d7940a4a17ef43036eff9ffdcf2d25021f46e13b189dab7fb3acf024e5ac8e81`
- APK SHA256 `8cf3778b6e8976d58489aa75ec0565aaa44c66be23c9b60793ff2f47bfb58f73` (unsigned; sign with
  `apksigner … --alignment-preserved true`)
