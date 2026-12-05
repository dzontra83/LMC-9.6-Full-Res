# X96_225 — 224 + log level setting in the app (Light / Full / Off)

Owner (17:00): "Maybe implement in the app main settings toggle for logging... And for example light and full log".
Base is X96_224 (see `../history/X96_224.md`: quiet per-frame log, RAW probe opt-in, reader pump, checked build).
Native lib identical to 219.

## Changes (helper)

- The X96 50 MP mode list (panel button) has a third button **Log: Light / Full / Off**. Each tap cycles
  Light → Full → Off → Light, stores LMC pref `x96_log_level` (0 Light, 1 Full, 2 Off) and shows a toast. No camera
  restart; it applies at once (cached in Properties `X96LOG224`).
- `lg()`: **Off** writes nothing (no file, no logcat). **Full** writes every line: the 224 per-frame traces, the 173
  preview traces, and the X96_213 RAW probe runs. **Light** (default, also when the pref is unset or unreadable) is
  the 224 behaviour. Markers still work on top: `x96_verbose_log.txt` (traces), `x96_lean_log.txt` (logcat only),
  `x96_diag_on.txt` (RAW probe).

## 224 on the device (log 3b64046a, Light)

GR3 ZSL frame prep 40–45 ms per frame once running (69–80 ms in log 20cdff45), GR1 31 ms. No per-frame trace lines.

## Tests

- `tyck.py` / `refck.py classes5_225.dex`: 205 methods, 0 problems (the build script runs both).
- `test_225.py`: 9 checks (levels, lg per level, button cycle, no dialog). `test_225_219.py` (test_219 with the probe
  opt-in, pref read and the neutral button mocked): 115. test_224 (21), test_223 (31), test_222 (14), test_200,
  test_201, test_zsl186 pass. `t223_base.py`: a boxed Integer / Long 0 is no longer treated as null.

## Build

```
python3 patch225.py helper_gen.py      # from the 224 helper (c8949d9f…) -> b713f579…
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_225.dex
python3 sysz_run.py build_x96_225.py rebuilt_174.apk XENIUS_X96_225_UNSIGNED.apk
```

classes5_225.dex 4d180aed…, APK 6f8ab24838b2fe46a3c6075ab18eab8b604d79301230af663e020e5899838309 (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
