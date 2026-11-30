# P383 — current Xenius 8.3 build (vivo X300 Ultra, 50 / 25 MP through GCam HDR+)

Same app as P382C (byte-identical APK); P383 is the cleanup: shared tooling in `tools/dex/xasm.py`, abandoned
experiments removed. How the pipeline works: `HANDOFF.md`. Per-build history: `history/CHANGELOG.md`.

## Build
Base `XENIUS_P174B_UNSIGNED.apk` (not in the repo, ask the owner).
```bash
cd rebuild/P383
export PYTHONPATH=../../tools/dex
OISB=off SETTLE=200 SETTLEN=500 python3 build_p383.py XENIUS_P174B_UNSIGNED.apk XENIUS_P383_UNSIGNED.apk
OISB=off SETTLE=200 SETTLEN=500 TBLOG=1 python3 build_p383.py XENIUS_P174B_UNSIGNED.apk XENIUS_P383L_UNSIGNED.apk   # log build (merge.txt)
```
Output is unsigned (the owner signs with his K13 key). `libtbin.so` is prebuilt from `tbin.c` (clang line in `BUILD_SO.txt`).
Run without `python -I` (it ignores PYTHONPATH).

## Files
| File | What |
|---|---|
| `build_p383.py` | patches classes.dex / classes2.dex of P174B (camera hooks, LMC prefs, UI), adds resources, writes the APK |
| `dexgen.py` | generates classes3.dex: helper `TemporalBinning` (50 MP burst, HDR+E plan / hold, pacing, arrival ER, watchdog, AE / night key, profiles, UI helpers) and small classes (`LTBHq`, `LTBEr`, `LTBHe`, ...) |
| `tbin.c` | libtbin JNI entry points; includes `quad.c` (ER remosaic, Ed's RawR Detail port, GPL-3.0), `merge.c` (25 MP pre-merge + resample), `natural.c` |
| `icons.py`, `textpath.py`, `axml.py`, `axedit.py`, `arsc.py` | text icons and resource / manifest editing |
| `test_quad.c`, `tp288.c`, `test_merge/` | host tests of the native code (synthetic bursts) |
| `LICENSE-RAWR` | GPL-3.0 (libtbin contains a port of RawR's remosaic) |

Credits: Ed (RawR) for the ER remosaic and tone; Ray for the handheld 1/50 s idea.
