# X96_272 — 50 MP burst sent again once when nothing arrives

Base: X96_271 (`../history/X96_271.md`). The colour stays as in 271 (owner 07:21: "acceptable, better than stock").

## Problem (owner 07:21 / 07:42)

This happened after a clean force stop, so it isn't the dirty-install case.

- **07:17:31:** the first GR1 ZSL shot submitted its 28-frame 50 MP `captureBurst` (3.0 GB free). Nothing came
  back for 12 s: no frames, no `onCaptureFailed`, no lost buffers.
- GCam got 12 MP stand-ins, one per 4 s wait.
- **07:17:45:** the activity restarted and the rest of the shot was filled with stand-ins.
- **07:17:46:** GCam's native code crashed (SIGSEGV in `GcamTasks`; one frame in `libgcastartup.so`, no symbols).
- In the new process, the next shot had frames 0.5 s after its burst (3.1 GB free).
- The owner says it is happening more often.

## Change (`patch272.py`)

- `fire150` keeps the shot's burst list and session (`X96BL272`, `X96SES272`).
- When GCam waits for a 50 MP frame and the wait has run 2 s, `retry272()` resubmits the same burst with the shot's
  callback and handler, if:
  - no 50 MP frame of the shot was taken yet (`X96TAKEN264` absent), and
  - no retry was done for this shot (`X96RT272`).
- It runs at most once per shot; the keys are cleared with the shot.
- Normal shots never reach it, since their first frame arrives at about 0.5–0.7 s.
- No `abortCaptures`, so the viewfinder isn't flushed. Nothing runs on the viewfinder path.
- Log: `X96_272 RETRY: …`, followed by `X96_259 MEM at retry272: avail=…`.

If the retried burst also delivers nothing, the shot falls back to 12 MP stand-ins as before. The crash from
stand-ins in a GR1 shot isn't fixed here; the planned fix is a stand-in enlarged 2× into a 50 MP quad buffer.

## Build

```
python3 patch268.py helper_gen.py; python3 patch269.py helper_gen.py; python3 patch270.py helper_gen.py; python3 patch271.py helper_gen.py   # from X96_267
python3 patch272.py helper_gen.py      # c3a9d0089e40 -> 2ce83536d2a1
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_272.dex    # 407475713cd2
python3 sysz_run.py build_x96_272.py rebuilt_174.apk XENIUS_X96_272_UNSIGNED.apk   # ecd98d89d508…
```
