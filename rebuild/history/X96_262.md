# X96_262 — every planned frame kept; wait for the previous shot instead; why the app quit

Base: X96_261 (`../history/X96_261.md`). Owner 18:41: "do both" (MSL-style recovery and memory handling), "but safely
preserve 30 frames in ZSL and HDR+e". Ideas from MSL 2.36's changelog strings (hold few camera frames, cancel instead
of crashing); no MSL code is used.

## What the logs say

- z30: a 50 MP shot taken while the previous one is still processing. GCam keeps every frame of a shot until its merge
  is done (12–20 frames of 96 MB each, still held 10 s later). The new shot's frames come on top, the 32-image reader
  fills ("maxImages (32) has already been acquired"), free memory drops to 147 MB, and Android kills the app.
- 260 answered that by cutting HDR+e frames (12 / 8). The owner wants all frames, so 262 waits instead.
- 260's wait ran inside the burst lock, which also blocks the image listener, reset and the frame hand-over to GCam.
- z31 18:23: the app ended itself (EXIT_SELF) without a crash line in our log. GCam has its own fatal-error handler
  ("Activity received a fatal error. Finishing activity"); the per-frame retry (179) and the 12 MP fallback when no
  50 MP frame comes in 3 s already exist, so the missing piece is seeing what GCam logged before it quit.

## Change (helper only, `patch262.py`)

- `hold262` / `live262`: every 50 MP frame accepted for GCam is remembered; `live262` counts those GCam still holds
  (a closed Image throws on `getTimestamp()`).
- `wait262`, before the burst and outside the lock (`fi` → `wait262` → `fiL262` = the old locked `fire150`): while the
  previous shot still holds frames and free memory is below 3500 MB, wait (100 ms steps, at most 15 s; 2 s on the main
  thread). Then the burst runs with every planned frame. Log: `X96_262 waited N ms for the previous shot: frames held
  H -> L, avail A -> B MB (all planned frames kept)`. Off: `x96_wait262_off.txt`.
- 260's frame cut only with `x96_framecut262_on.txt`. `x96_memguard260_off.txt` is no longer read.
- `prev262` / `dump262`: when the newest exit record is EXIT_SELF, a Java / native crash or an ANR from the last 3 min,
  the next start logs this app's logcat from 8 s before that exit (up to 1500 lines). Off: `x96_logcat258_off.txt`.

## Not done (and why)

- Copying each frame out and returning the camera buffer at once (MSL keeps only two camera buffers): with GCam keeping
  every frame until the merge, the copy needs the same memory for 16-bit frames (GR1, merge 1). Packing to 10 bits would
  save 37.5 % but changes what GCam's merge receives. With the wait in place the reader no longer overflows, so this
  stays a measured follow-up, not a blind change.

## Tests

- `test_262.py` (26): hold / live counting, wait until frames return, stop when memory is back, 15 s / 2 s limits, no
  wait without held frames / with enough memory / 12 MP / front / off marker, fi order, fire150 without a wait, cap260
  opt-in, prev262 reasons / age / index / off marker / 1500-line cap, exit259 and drain150 wiring.
- `test_261.py` updated (old exit records), 8 + 8 pass on the 262 DEX. `test_260.py`'s cap check is superseded
  (cut is opt-in now). `tyck.py` / `refck.py`: 229 methods, 0 problems. Native libs unchanged.

## Build

```
python3 patch262.py helper_gen.py      # expects the X96_261 helper_gen.py (2754ab8b3b6f) -> cdb1c41391b4
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_262.dex    # 61ac91c69358
python3 sysz_run.py build_x96_262.py rebuilt_174.apk XENIUS_X96_262_UNSIGNED.apk
```
