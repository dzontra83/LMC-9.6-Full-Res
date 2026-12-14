# X96_366 — stall recovery, GCam's stills first in HDR+e, quiet logcat dumps

Exact parent: **X96_365** (`d36bd825…0d630b851`, classes5 `e93d5fdf…`). Only `classes5.dex` changes (`run`, `fire150`,
`next150`, `X96V.vf`, `apply`). All three changes are **on by default**; each has an off file in `Download/`.
Background: [X300U audit](../../docs/X300U_AUDIT_2026-12-15.md) (two frozen night HDR+e shots on 14 Dec).

## 1. Stall recovery (off: `x96_stall366_off.txt`)
The frozen shots: main camera, night, first HDR+e of a camera session; after our first 50 MP request the driver went
completely silent (viewfinder results stopped 134 ms after the shutter, nothing for 13 s, no error).
- `X96V.vf` (called for every camera result) stamps `X96HB366` = `elapsedRealtime`.
- The 324 watchdog now runs **6 s** after the burst (was 5 s). It acts only if our burst got **no answer at all** and the
  camera delivered **no result for 4 s**. If the camera is alive it only logs.
- Stage 1 (burst thread): posts itself to the main thread for 2.5 s, then `abortCaptures()` (reflection) and
  `X96V.ri()` (viewfinder request again). These calls run inside `run()`'s existing try; if one throws, the line
  `X96_310 AE guard reflection failure` follows (shared handler) and stage 2 still runs.
- Stage 2 (main thread): if our burst answered or a camera result arrived in the last 2 s → "answered again" (shot lost,
  app alive); otherwise the 324 restart (`camera_fast_restart = 1; onRestart()`): CameraActivity relaunches by itself.

Log lines: `X96_366 STALL: no answer 6 s after the burst and no camera frame for 4 s -> soft reset …`,
`X96_366 soft reset sent …`, then `X96_366 soft reset: the camera answered again …` or
`X96_366 STALL: camera still silent 2.5 s after the soft reset -> restarting the camera (shot lost)`;
`X96_366 no 50 MP answer 6 s after the burst, but the camera still delivers frames: no reset`.
With the off file: 324 / 340 behaviour (log only, restart with `x96_wd324_on.txt`).

## 2. HDR+e: GCam's own stills first (off: `x96_gfirst366_off.txt`)
GCam builds its 12–20 stills right after our hook returns; our first 50 MP request used to land before them, so the
driver switched to 50 MP and straight back. Now in HDR+e `fire150` holds our burst (first frame alone or the whole list)
for **150 ms** on the burst handler: a fresh `acquire` with the list in `ae309Session`; `run()` sends it
(`vparm191` + `captureBurst`) unless the shot or session changed. GCam's stills (viewfinder keys, no rebuild) run first,
then all 50 MP frames in one row. The 1–3 s hole in the middle of HDR+e bursts should go.
- `X96GF366G` = the shot's generation; `next150` waits 2 s longer for those shots (start150 2.1 s, retry272 4 s,
  give-up 6 s instead of 0.1 / 2 / 4 s), because our first 50 MP frame now comes after GCam's stills.
- HDR+ (ZSL) unchanged (358's `x96_gfirst358_on.txt` stays opt-in there).
- Log: `X96_366 HDR+e: 50 MP burst held 150 ms so GCam's own stills go first`, then
  `X96_366 HDR+e: 50 MP burst sent after GCam's own stills`.

## 3. Quick re-create logcat dump at most once a minute (off: `x96_qr366_off.txt`)
The 326 "UI built again within 4 s" line and its 400-line logcat dump (forced, past dump258's 5 s limit) fired on every
step of the manual shutter dial (67 dumps in 9 s on 13 Dec). Now once per 60 s; other dumps unchanged.

## Test
1. Night, main camera, HDR+e, **first shot right after opening the app** (and after a lens switch): several times. Expect no
   freeze; if it does freeze, the app comes back by itself after ~8 s and the log has the `X96_366 STALL` lines.
2. Normal HDR+e shots (day and night, main and tele): log shows `held 150 ms` + `sent after GCam's own stills`;
   photo and timing as before or faster.
3. HDR+ (ZSL) shots: unchanged.
4. Scroll the manual shutter dial: at most one `X96_326 UI built again` + LOGCAT per minute.
Send `x96.txt` afterwards.

## Build and checks
`python3 build366.py XENIUS_X96_365_UNSIGNED.apk XENIUS_X96_366_UNSIGNED.apk`
- Asserts the original instruction at every insertion point; only the five methods differ; all branches land on
  instructions; APK byte equality / alignment.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); disassembly of every changed spot read.
- Not run here (needs the phone over adb): `rebuild/X96_358/test/artverify/run.sh` on the Mac.
- classes5 SHA256 `c877dfb0317d33b2286f2daaaa0404ce86fb14c9207b62722ee46c4e685f7041`
- APK SHA256 `aa3719fbbc657deb81b1b6357011d441184b04694b1a66cf40e3a794325f64ca`
- Sign with `apksigner … --alignment-preserved true`.
