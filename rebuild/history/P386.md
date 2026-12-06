# P386 — release candidate: P384E + burst remosaic for 25 MP ER (50 MP ZSL stays on GCam's merge)

Build: libtbin.so with `-DBRM=1 -DPM_COPYONLY=0` (BUILD_SO.txt), APK with env `BRM=1`:
`BRM=1 PYTHONPATH=../../tools/dex OISB=off SETTLE=200 SETTLEN=500 python3 build_p386.py base out` (ZSLGM default 1).
P385B: add env ZSLGM=0 (50 MP ZSL uses our pre-merge, so the burst remosaic too; HDR+E unchanged).
Everything else as P384E. See history/CHANGELOG.md (P385).

# P384 — current Xenius 8.3 build (vivo X300 Ultra, 50 / 25 MP through GCam HDR+)

P384 = P383 + auto QSC for main / tele (port of the 9.6 X96_046 self-calibration in `quad.c`): per-frame quad
sub-pixel gain correction before the ER remosaic, also scheduled in the 25 MP pre-merge (log ` aqsc=`). Only libtbin changed.
P384B (same folder): 25 MP fix (the pre-merge only starts from copy-mode payload calls; auto-QSC estimated
on the first 3 frames, then reused). How the pipeline works: `HANDOFF.md`. Per-build history: `history/CHANGELOG.md`.

## Build
Base `XENIUS_P174B_UNSIGNED.apk` (not in the repo, ask the owner).
```bash
cd rebuild/P384
export PYTHONPATH=../../tools/dex
OISB=off SETTLE=200 SETTLEN=500 python3 build_p384.py XENIUS_P174B_UNSIGNED.apk XENIUS_P384_UNSIGNED.apk
OISB=off SETTLE=200 SETTLEN=500 TBLOG=1 python3 build_p384.py XENIUS_P174B_UNSIGNED.apk XENIUS_P384L_UNSIGNED.apk   # log build (merge.txt)
```
Output is unsigned (the owner signs with his K13 key). `libtbin.so` is prebuilt from `tbin.c` (clang line in `BUILD_SO.txt`).
Run without `python -I` (it ignores PYTHONPATH).

## Files
| File | What |
|---|---|
| `build_p384.py` | patches classes.dex / classes2.dex of P174B (camera hooks, LMC prefs, UI), adds resources, writes the APK |
| `dexgen.py` | generates classes3.dex: helper `TemporalBinning` (50 MP burst, HDR+E plan / hold, pacing, arrival ER, watchdog, AE / night key, profiles, UI helpers) and small classes (`LTBHq`, `LTBEr`, `LTBHe`, ...) |
| `tbin.c` | libtbin JNI entry points; includes `quad.c` (ER remosaic, Ed's RawR Detail port, GPL-3.0), `merge.c` (25 MP pre-merge + resample), `natural.c` |
| `icons.py`, `textpath.py`, `axml.py`, `axedit.py`, `arsc.py` | text icons and resource / manifest editing |
| `test_quad.c`, `tp288.c`, `test_merge/` | host tests of the native code (synthetic bursts) |
| `LICENSE-RAWR` | GPL-3.0 (libtbin contains a port of RawR's remosaic) |

Credits: Ed (RawR) for the ER remosaic and tone; Ray for the handheld 1/50 s idea.
