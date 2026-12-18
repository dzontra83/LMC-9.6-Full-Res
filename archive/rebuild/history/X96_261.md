# X96_261 — 50 MP warm-up off by default, crash report saver

Base: X96_260 (`../history/X96_260.md`). Owner 18:23, log z31 and screen recording: "stuttering a lot now, and crashed without reason".

## What z31 and the recording showed

- The camera itself delivered frames at the usual rate (viewfinder ~120 ms, ZSL ~200 ms, same as z12–z30) whenever it ran.
- The stutter and black screens line up with the 257 warm-up request (one 50 MP still sent ~1 s after each camera open):
  - 18:22:40.67 warm-up sent, 0.7 s later the app went to the background. On return the camera could not be opened for
    3 s (8 retries, 400 ms apart): the black viewfinder at the start of the recording.
  - 18:22:50.79 warm-up sent 50 ms after an activity stop. Then almost no camera results for 9 s: the frozen viewfinder
    in the middle of the recording.
  - 18:23:02.16 warm-up sent; 3 s later the app quit itself (exit record: EXIT_SELF), the next start died 1.6 s later
    with a native crash (reason 5, SIGSEGV), and the third start worked.
- A 50 MP still takes the sensor out of its ZSL stream for a moment; when the camera is closed or reconfigured while it is
  in flight, closing waits for it. Fine once, but GCam opens and closes the camera on every app switch.
- Android kept no Java stack and our log had no CRASH line, so the native crash is still unexplained.

## Change (helper only, `patch261.py`)

- The 257 warm-up is now **off** unless `Download/x96_warm257_on.txt` exists (the old `x96_warm257_off.txt` does nothing).
- `crash261`: when `exit259` logs a previous run that ended with a native crash (5), a Java crash (4) or an ANR (6), it
  copies Android's crash report for it (`ApplicationExitInfo.getTraceInputStream()`, the tombstone for a native crash)
  to `Download/x96_crash_<pid>.pb`, once, and logs `X96_261 saved crash report …`. Off with `x96_logcat258_off.txt`.

## Tests

- `test_261.py`: the 257 cases with the on marker, nothing without it; crash261 (copied whole, once, ANR and Java crash
  too, other reasons ignored, no report, off marker); exit259 saving only the crash record. 17 checks.
- `test_257.py` and the exit part of `test_259.py` are superseded by `test_261.py` (default off; exit259 now calls crash261).
- `tyck.py` / `refck.py`: 222 methods, 0 problems. Native libs unchanged.

## Build

```
python3 patch261.py helper_gen.py      # expects the X96_260 helper_gen.py (2769a461a2cc) -> 2754ab8b3b6f
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_261.dex    # e187b164d3ea
python3 sysz_run.py build_x96_261.py rebuilt_174.apk XENIUS_X96_261_UNSIGNED.apk
```
