# X96_330 — opt-in 12 MP DCG (14-bit) for main and tele

Parent: exact X96_329 (`acb48d2a…cfdb366`). Only classes5.dex changes (`acquire.apply`, plus the startup marker text).

## Why
Image-quality roadmap (2026-12-12): the LYT-901 main and the HP0 tele have DCG, which gives a deeper, cleaner RAW than
the 10-bit ZSL frames GCam gets today. DCG exists only in the 12 MP (binned) mode. Owner recipe, proven in the 8.3 P24
build (done in code there): DCG sensor mode via `vivo.control.forceSensorMode` (**main 17, tele 19**), GCam told the
RAW is 14-bit — **white level 16383, black level 64 64 64 64**.

## What (only with `Download/x96_dcg330_on.txt`)
- **Requests:** in the 12 MP branch of the request hook (where camera 9 already gets `extLensInfo`), every 12 MP GCam
  request of camera 3 gets `forceSensorMode` int[]{17}, camera 5 int[]{19}. GCam derives the session parameters from its
  requests, as for `extLensInfo`.
- **Static metadata:** in the 12 MP branch of the StaticMetadata hook (it used to leave everything stock), camera 3/5
  get white level 16383 via `GcamModuleJNI.StaticMetadata_white_level_set` (reflection; LMC otherwise forces 1023 on
  Snapdragon). Black level is not touched: LMC's `getBlackLevel` uses the camera's BlackLevelPattern = 64 64 64 64.
- 50 MP mode is untouched (its own sensor modes, white level 1023). UW and TC unchanged.
- Both blocks sit inside `apply`'s existing catch-all (logs ` EX ` and returns the object unchanged), so a failure
  falls back to stock instead of crashing.
- Log, once per static-metadata build: `X96_330 DCG 12 MP: white level 16383, forceSensorMode on 12 MP requests, camera <id>`.
  Startup marker ends `…; X96_330 DCG 12 MP opt-in (x96_dcg330_on.txt); NO WARMUP`.

## Test
1. Create `Download/x96_dcg330_on.txt`, force stop, open. LMC raw format for the 35 / 85 lenses must be RAW_SENSOR
   (16-bit container) — RAW10 cannot carry 14 bits.
2. 12 MP mode, main then tele: one bright high-contrast scene, one dim scene. Compare with the switch off.
3. Check: the X96_330 line per camera; ZSL frames `Image-RAW_SENSORw4080h3072…`; no ` EX `; JPEG blacks not lifted or
   crushed (if blacks look milky, the frame pedestal is 1024 rather than 64 — the next build then sets 1024);
   highlights / shadows vs. off.
4. Switch to 50 MP and back: 50 MP must behave exactly as 329.

## Checks
Methods equal; only `acquire.apply` (and the marker string) changed; branches land on instructions; outs (build assert +
outsck 0); tyck 0; refck 0 (it caught an Object→String argument in the first draft, fixed with a check-cast); dex layout 0;
disassembly read; APK byte equality / alignment; reproducible.
- classes5 `6acd708838050a2732194069cf893c815fdba4748c5b0287a92ec89eae7725bc`
- APK (unsigned) `38d1f5dba68274926275cdcf17722ac59f92a1782221f4e9fb437c14723e4332`

Usage: `python3 build330.py XENIUS_X96_329_UNSIGNED.apk XENIUS_X96_330_UNSIGNED.apk`
