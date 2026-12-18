# X9U_005 — OPPO Find X9 Ultra: skip 50 MP frames taken while the lens moves

Exact parent: **X96_362** (`ec31ce18…375a`), cumulative like X9U_004 (= X9U_004 + this). Only `classes5.dex` changes.

**Why:** a tester's X9U_004 night shot (HDR+e, 20 frames, 1/10 s) came out soft and smeared. In its log the last 6 of the
20 merged frames have `LENS_STATE=1` (lens moving): continuous AF (mode 3) hunted mid-burst, from 0.066 to 0.26 dpt.
The X9U_003 shot 17 min later had no lens movement and was sharp. The 32 + 8 burst was not the cause.

**What (no focus lock):** `takeInner150`, normal path (queue poll → GCam). For each 50 MP frame, its capture result
(`X96C.full153`, by SENSOR_TIMESTAMP) is checked:
- `LENS_STATE == 1` (moving) → frame closed and skipped;
- `LENS_FOCUS_DISTANCE` more than 0.05 dpt from the first frame given to GCam this shot → skipped (AF settled elsewhere);
- at most 8 skips per shot, then frames are used as before; no result yet → frame used.
The 32 + 8 burst leaves spare frames for the skips; a shot with hunting takes ~0.1 s longer per skipped frame.
Log: `X9U_005 skipped a 50 MP frame (lens moving or focus moved > 0.05 dpt …), rawTS=…`.
Off: `Download/x9u_lensskip005_off.txt`. Everything else as X9U_004 (32 + 8 burst, tele shutter 1/50 · 1/125 s, no lib bundling).

`python3 build_x9u_005.py XENIUS_X96_362_UNSIGNED.apk XENIUS_X9U_005_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); only the X9U_004 methods + takeInner150 differ; block read.
- classes5 SHA256 `ebaf252b59d2b9ab7a7da9876b35b66b2772f6ed4e33555ebf2dccaa70cfbffc`
- APK SHA256 `644c03fb83318fd35b639e005143342560015951522cab9afe1b9ac5695d9bf5`
- Sign with `apksigner … --alignment-preserved true`.
