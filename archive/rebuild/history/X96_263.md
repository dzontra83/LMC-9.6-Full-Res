# X96_263 — no waiting on GCam's shot thread; frame cut back as the low-memory default

Base: X96_262 (`../history/X96_262.md`). Owner 18:55, log z32: "instant crash after first HDR+e, tried another, the
first one didn't finish".

## What z32 showed

- GR1 HDR+e, 20 frames planned: all 20 handed to GCam by 18:54:03.4 (plus 3 unused paced spares, 23 held).
- The next shutter press ran 262's `wait262` inside `fi()`, which GCam calls on its shot thread (`ila.B`). The same
  serial executor (`ldj` / `ldm` / `ktx` in the stacks) also carries the previous shot's work, so shot 1 stopped:
  frames held 23 -> 23 for three full 15 s waits, avail 2296 -> 1777 MB, then a capture error and a force stop.
- The 3 paced spares are closed only by the next burst's reset, so "frames held" never reaches 0 between shots anyway.
- The EXIT_SELF records were the app's own restarts (`X96_217 50 MP mode -> 3 ... camera restart`); the 262 logcat dumps
  of the previous run came back empty.

## Change (helper only, `patch263.py`)

- `fi()` calls the locked `fire150` directly again; `wait262` stays in the DEX but is not called.
- 260's HDR+e frame cut is the default again: below 3000 MB free at the shutter 12 frames, below 2000 MB 8 frames.
  Idle the phone has 3.2-4.9 GB free, so a first shot keeps every frame (z32: 3254 MB, 20 frames). Off:
  `x96_framecut263_off.txt` (every frame, with the low-memory-kill risk of z29 on quick shots).
- `prev262` only with `x96_prevlog262_on.txt`.

## Tests

- `test_263.py` (9, harness of `test_262.py`): no wait in `fi` / `fire150`, cut thresholds and off marker, old 262
  marker inert, prev262 opt-in. `test_261.py` 8 pass. `test_262.py`'s fi / cap / prev checks are superseded.
- `tyck.py` / `refck.py`: 229 methods, 0 problems. Native libs unchanged.

## Build

```
python3 patch263.py helper_gen.py      # expects the X96_262 helper_gen.py (cdb1c41391b4) -> 8b92aad71518
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_263.dex    # 95f949f02c55
python3 sysz_run.py build_x96_263.py rebuilt_174.apk XENIUS_X96_263_UNSIGNED.apk
```
