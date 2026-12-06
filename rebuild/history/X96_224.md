# X96_224 — 223 rev 2 + quieter per-frame log + RAW probe opt-in + reader pump + checked build

Owner (16:49): "Do all" (speed-up / cleanup list after log 20cdff45). Base is X96_223 rev 2. Native lib identical to 219.

## Changes (helper)

1. **Quieter per-frame log.** Every `lg()` line opens, appends and closes `Download/x96.txt` (and goes to logcat). A 50 MP
   frame produced about 10 trace lines, several inside the frame prep GCam waits for. These are verbose-only now
   (`x96_verbose_log.txt`, the X96_173 mechanism): AF_RAW, CBACK, FRAME_MAP, JOIN, EXIF_INPUT, NATIVE_TCR, GAIN_OUTPUT,
   META_JOIN, FM_MATCH, HOT_QUAD, EDGE_FILL, the per-frame GR3 / GR1 line, AF_OVERRIDE, the still-request lines, GYRO
   calls and the session request dump. Kept: shot lines (BEGIN, PACE, TRIM, X96_222, KEEP / PREV), every frame arrival
   (`X96 RAW50 frame`) and hand-over (`X96 hdr+ frame`), PREP_MS, final RGB, EXIF, errors.
2. **RAW probe opt-in.** X96_213 RAW_PROBE (200–370 ms on the first frame of every shot, diagnostics only) now needs
   `x96_diag_on.txt` (was on unless `x96_probe213_off.txt`).
3. **Reader pump (X96_224).** While GCam waits for a 50 MP frame and none is queued, next150's 10 ms wait loop tries
   the reader once (`pump224` → `receive150` under the acquire lock, exceptions ignored). An image that could not be
   acquired earlier because all 32 buffers were in use ("X96_150 receive exception") is picked up as soon as a buffer
   is free, instead of waiting for a frame callback that may never come (the last frames of a burst).
4. **Checked build.** `build_x96_224.py` runs `tyck.py` and `refck.py` on the helper DEX first and refuses to build on
   any problem (223 rev 1's VerifyError would have stopped here).

## Not done (why)

- **Background frame prep** (prepare each 50 MP frame on arrival instead of when GCam asks): frames can be closed
  by a new shot / reset while a worker is still reading them, and the native code has no threads of its own (the lib is
  built without libc). Needs a frame-ownership scheme first; measure 224 (quiet log, probe off) before deciding.
- **Multi-threaded NIGHT_RGB / hot-pixel pass**: same lib constraint; splitting the chroma NR across bands changes the
  result at band edges. Deferred until a timing log shows it is worth it.

## Tests

- `tyck.py` / `refck.py classes5_224.dex`: 203 methods, 0 problems each.
- `test_224.py` (quiet / kept lines, pump, probe): 21 checks. `test_224_219.py` (test_219 with the probe opt-in):
  115 checks. test_223 (31), test_222 (14), test_200, test_201, test_zsl186 pass.

## Build

```
python3 patch224.py helper_gen.py      # from the 223 rev 2 helper (d89e961b…) -> c8949d9f…
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_224.dex
python3 sysz_run.py build_x96_224.py rebuilt_174.apk XENIUS_X96_224_UNSIGNED.apk
```

classes5_224.dex 69d6e69f…, APK fadd3146de5604c8f01bab65c312d91079e318b196670589855d9beca6934be1 (unsigned).

## Repo cleanup (with 224)

`rebuild/` kept only the 174 baseline (X96_174) and the current build (X96_224, which carries every patch script
187 → 224). The 96 older build folders (77 MB, including 54 committed `.so` files from the P3xx era) are removed from
the tree; their READMEs are in `rebuild/history/`, and the full old tree is in commit `30748ae` (the commit before the cleanup).

Marker audit: see `MARKERS.md` in this folder.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
