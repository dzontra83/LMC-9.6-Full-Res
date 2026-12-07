# X96_258 — crash and freeze diagnostics

Base: X96_257 (`../history/X96_257.md`, 50 MP warm-up). Owner 17:07: stability and speed, start with "survive a
failed shot" + "a crash log of our own". This build is the log part: the recovery has to be built on what GCam and the
camera service actually do when a shot freezes or the app closes, and our log so far only shows our own lines.

## Change (helper only, `patch258.py`)

- **Crash handler** (`install258`, class `LX96Ueh258`): at every camera session start the process's default
  uncaught-exception handler is wrapped once (again if something replaced it). A Java crash writes
  `X96_258 CRASH thread=… + stack` and this app's logcat into `x96.txt`, then the previous handler runs (normal crash).
- **Logcat dump** (`dump258`): this app's last 400 logcat lines (`-v threadtime`, our `X96` tag left out) appended to
  `x96.txt` as one entry, at most every 5 s unless forced. Triggers:
  - a capture failure with reason 0 (ERROR), e.g. GCam's still request after the 7 s freeze;
  - the first `no 50 MP frame in 3 s` of a freeze;
  - a crash (forced).
- `Download/x96_logcat258_off.txt` turns the dumps off (the crash stack is still written).
- Apps can read their own logcat without any permission; nothing else is collected.

## Tests

`test_258.py` 8/8 (Dalvik interpreter: logcat command, one log entry, 5 s limit, forced dump, off marker, handler
wrapped once and kept, crash logs stack + logcat and hands over to the previous handler); 209 / 237 / 241 / 243 /
245 / 255 / 257 pass; `tyck` / `refck` 216 methods, 0 problems.

## Build

- `python3 patch258.py helper_gen.py` (257 `c2e157a05956…` → `1199d0709da3…`),
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_258.dex` → `6a1374f8577a…`.
- libx96cfa187 `0bb3477c8593…`, libtbin `03d68ab9c6f3…` (as 256 / 257).
- `python3 sysz_run.py build_x96_258.py rebuilt_174.apk XENIUS_X96_258_UNSIGNED.apk`
  → SHA-256 84b020d1a82732f04f25d83f39daf137133ef2767053c57b4755d15ddab1619a (unsigned).

## Owner test

Use it normally. After any failed shot, freeze or close, send `x96.txt`: it now holds the `X96_258 LOGCAT` / `CRASH`
entries. Next: recovery from a failed shot (12 MP fallback instead of closing), then shooting again while processing.
