# X96_375 — DCG frames get the camera driver's own black level (purple / blotchy DCG night shadows)

Exact parent: X96_374 (APK `aa23dfcf…f329`). Changes: `classes2.dex` (`Ltbt;->w`, GCam's FrameMetadata builder,
in place, same size) and `classes5.dex` (`acquire.apply` prologue + startup marker).

## Why
Tester (Martin) 2026-12-15: "colour noise visible on the 85 mm". His shot: tele, 12 MP DCG HDR+e, 25 × 100 ms,
ISO ~2000, 0.24 lux, build 374. GCam's own report inside the JPEG (decoded with the makernote tools):

- `Black levels at FinishRaw: {1024, 1024, 1024}`, every frame black 1024 = the tester XML's manual black
  (`pref_black_level_key` 8, `black_level_*` 1024; see [DCG audit](../../docs/DCG_AUDIT_2026-12-15.md)).
- The driver's per-frame black in DCG, measured by X96_331: **tele 1028–1030.75**, main ~1021.5. The owner's XML uses
  black mode 1 (driver per frame), so his DCG shots don't show this.
- WB gains R 1.42 / B 3.23. The 4–7 leftover raw levels go through WB + colour matrix: blue gets ~5× the
  leftover, so all near-black areas turn purple-blue. The night shadow lift (and the tele Sabre Brightness 1.5) makes it
  blotchy.

Colour of the JPEG by brightness (16 × 16 blocks, linear):

| brightness (linear Y) | share of frame | R / G | B / G |
|---|---|---|---|
| 0.0005–0.001 | 28 % | 3.74 | **5.88** |
| 0.001–0.002 | 41 % | 2.49 | 2.03 |
| 0.002–0.004 | 8 % | 1.52 | 0.53 |
| 0.004–0.2 (scene) | 18 % | 1.41–1.56 | 0.68–0.84 (warm lamp light) |

Solving the darkest band back through GCam's own WB and colour matrix gives leftover raw offsets R : G : B ≈
1.6 : 1 : 0.9; the 331 range over 1024 (+4 to +6.75 levels) has the same spread (largest ≈ 1.7× smallest). Above the
deep shadows the colour is the normal warm scene.

## Now (on by default)
For every frame whose driver black is 14-bit (all four values in [512, 4096): the DCG streams), GCam gets the
driver's per-frame `SENSOR_DYNAMIC_BLACK_LEVEL`, **whatever the XML sets** (manual, presets, static, correction).
- 10-bit streams (50 MP GR / ER / SR, normal 12 MP; black ~64) never pass the test: unchanged.
- 50 MP mode (`on()`), a missing / short / NaN driver array: LMC's value, as before.
- Off: `x96_dcgblack375_off.txt` in Download (restart the app).
- Log (at most one line per 2 s):
  `X96_375 DCG black from the camera driver [1028.5, 1028.0, 1028.25, 1030.75] cam 5 (XML / LMC: [1024.0, …])`
- GCam's report in the JPEG then shows the driver values in `Black levels at FinishRaw`.

## Change
- `classes2` `Ltbt;->w`: pc 1840 `invoke-static getBlackLevel(v7, v2)` / `move-result-object v2` → `goto/16 1871`, 2 nops.
  1871–1913 was dead code (LMC left GCam's old static-black branch unreachable; nothing branches there; same try range
  `[811, 2120)` and handler as 1840). New code there:
  `v10 = getBlackLevel(v7, v2)` (LMC, unchanged); if the driver array `v2` is not null:
  `v10 = (float[]) ((BiFunction) Class.forName("acquire").newInstance()).apply(v2, v10)`; `v2 = v10; goto 1844`
  (1844 on: FloatArray4 → `FrameMetadata.w`, unchanged). The same forName / newInstance / BiFunction call is already made
  per frame by the `noise` hook at 1745 of the same method.
- `classes5` `acquire.apply`: new prologue, only for a `float[]` key (all old keys are Strings → old code untouched).
  Outside the method's try range, so it is written not to throw (instance-of before every cast, length checked).

## Checks
`python3 build375.py XENIUS_X96_374_UNSIGNED.apk XENIUS_X96_375_UNSIGNED.apk` (reproducible):
- classes2: only `Ltbt;->w` 1840–1843 and 1871–1913 change (90 bytes); reachability: the new block is reached only from
  1840, nothing else in the method changes reachability. tyck on `Ltbt;->w`: output identical to X96_374's (5 old
  approximations in GCam's own code); refck `Ltbt;` 0 (46 methods); outsck 0 (34427); dexlayck 0.
- classes5: every other method equal after string remapping, `apply` = prologue + old code; tyck / outsck / dexlayck /
  refck 0 problems (247).
- `test375.py`: the BUILT `Ltbt;->w` 1830→1870 and the BUILT `apply` run in a Dalvik interpreter, 17 checks (tele / main
  DCG with XML 1024 → driver black; XML already mode 1; 50 MP; 10-bit; off file; null / NaN / 4096 / 511.99 / short
  arrays → LMC; log every 2 s; String / null keys → old code). X96_374's dex files fail the first check (1024).
- APK CRC, byte equality, alignment PASS (2564 entries); disassembly read.
- classes2 SHA256 `e4e5b4b5e7f66a749e1e8e23f2c3052c6c5617e6138ae31ec6951321defb7991`
- classes5 SHA256 `2b8bf25464b2ed0b90077085b20964392f219e88d37b71f26b42192c1903994c`
- APK SHA256 `0765402871c3ba383bff5d2e838a1998fc47525aa42e043141b0191c664e06f2` (unsigned)

## Test on the phone
1. Tester's XML (manual 1024) or any XML; DCG 12 MP, tele, dark room, a black area in the frame (TV, dark corner).
2. Log: `X96_375 DCG black from the camera driver […] cam 5 (XML / LMC: [1024.0 …])`.
3. Deep shadows neutral black instead of purple. Main DCG shadows slightly less crushed (driver ~1021.5 < 1024).
