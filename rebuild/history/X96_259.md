# X96_259 — why the app dies during big / quick bursts (exit reason, memory, reader errors)

Base: X96_258 (`../history/X96_258.md`). Owner 17:16: "Here 2 crashes" (log z28).

## What the log shows

- Death 1: GR1 shot (ISO 800) at 16:5x; death 2: ER, 20-frame HDR+e burst (bright scene). In both, 50 MP frames were
  arriving, then `X96_150 receive exception` (the 50 MP ImageReader, 32 images, could not hand out another frame),
  then the log simply stops and the app restarts later.
- No `X96_258 CRASH` line: not a Java crash. No `X96_258 LOGCAT`: no capture error before the end either. So the
  process was killed or crashed natively, most likely the system's low-memory killer: up to 32 × ~100 MB 50 MP frames
  in the reader, plus our 100 MB ER buffers, plus GCam's merge.

## Change (helper only, `patch259.py`)

- `exit259()`: once per app start (first camera session) logs Android's own record of how the previous runs ended,
  `ActivityManager.getHistoricalProcessExitReasons` (last 3): `X96_259 LAST EXIT #n ApplicationExitInfo(reason=…,
  status=…, importance=…, pss=…, rss=…, description=…)`. Reason LOW_MEMORY / SIGNALED / CRASH_NATIVE tells which fix.
- `mem259(why)`: `MemAvailable` from `/proc/meminfo` at every 50 MP burst (`X96_259 MEM at shot: avail=… MB`) and at a
  receive exception.
- `X96_150 receive exception: <exception text>`, plus the memory line and (rate limited) the 258 logcat dump.

## Tests

`test_259.py` 4/4 (meminfo parse, missing line, exit records logged once per start, no context); 209 / 237 / 241 /
243 / 245 / 255 / 257 / 258 pass; `tyck` / `refck` 218 methods, 0 problems.

## Build

- `python3 patch259.py helper_gen.py` (258 `1199d0709da3…` → `de01176f05f3…`),
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_259.dex` → `7c3e16431967…`.
- libx96cfa187 `0bb3477c8593…`, libtbin `03d68ab9c6f3…` (unchanged).
- `python3 sysz_run.py build_x96_259.py rebuilt_174.apk XENIUS_X96_259_UNSIGNED.apk`
  → SHA-256 b82fe0f2485bcc02847e83c3f6490942f51ae1904fdedf4909a2a51f1476cd3c (unsigned).

## Owner test

Install, open the camera once (the first session logs how the previous run ended, including the 17:1x deaths if
Android still has them), then shoot as before. After the next death, open the camera again and send `x96.txt`.
