# X96_310 geometry review and device check (2026-12-11)

Review of the X96_306 per-lens active RAW geometry (carried in 310), plus the 310 device log
from 2026-12-10, 22:03–23:05. The raw log is not in git.

## Background

The project originally assumed 8192×6144 for every lens. That is the HAL buffer allocation, which
is also the ultra-wide's real active size. On main and tele, the valid data is smaller and sits at
the top-left of the buffer. The rest is padding on the right and bottom, which caused the old
bottom stripe and the need for the 215/216 edge fill.

## Verdict: 306 geometry is correct

| Lens | Binned stream | 50 MP active (306) | Padding in 8192×6144 buffer |
|---|---|---|---|
| Main (ID 3) | 4080×3064 | 8160×6128 | 32 columns, 16 rows |
| Tele (ID 5) / TC (ID 9) | 4080×3072 | 8160×6144 | 32 columns |
| UW (ID 4) | 4096×3072 | 8192×6144 | none |

- Each active size is exactly 2× the binned stream and exactly half the Camera2 max pixel array
  (main 16320×12256, tele 16320×12288).
- The HAL buffer stays 8192×6144. Real frames are read from the top-left (0,0) corner, and every
  size is a multiple of 4, so the quad CFA phase is preserved.
- Row strides: RAW10 packed = w×5/4 (10200 for main/tele, 10240 for UW). RAW16 keeps the HAL
  stride of 16384.
- StaticMetadata (pixel array, active array, raw max), the SR/GR/ER packing paths and the
  hot-pixel bounds all use the active size. Edge fill is removed.
- The 273 stand-in is centered in its buffer. 306 shifts the view by main (16,8) and tele (16,0),
  which keeps the quad phase.
- `geometry_test306.py` runs the patched bytecode on the host for IDs 3/4/5/9 and passes.
- Owner confirmed: no bottom stripe on either lens with exact dimensions.

## Device log, 310 (2026-12-10)

- 11 FIRE, 11 JPEG. No shots lost. No crash, only normal exits (EXIT_SELF / user).
  - Main: 4 shots, RGB 8160×6128.
  - TC: 5 shots, 2× 8160×6144 and 3× 5792×4344 (zoom output).
  - Tele: 2 shots, 8160×6144.
- Switching 3 → 9 → 5 and reopening several times always gave the correct per-lens size, so the
  lens-ID lookup timing race is not seen in practice.
- Every `X96 failed reason=1` line comes from a session reset, a shutter-setting change or the
  activity stopping: these are discarded viewfinder/ZSL frames, not lost captures. The 6
  `CAPTURE_FAILED` lines at startup are the same.

## Remaining items

1. ~~**UW (ID 4) not tested on 310.**~~ Done 2026-12-11: two UW GR1 shots, 8192×6144 end to end, clean edges
   ([log check](X96_310_LOG_2026-12-11.md)).
2. **AE guard timeout.** On main the guard deferred 3 of 4 shots: 2 released stable after
   ~100 ms, 1 hit the 2.5 s timeout (same pattern as the earlier 310 log). Find out why the AE
   state does not settle instead of adding a fixed delay.
3. Minor risks to keep in mind:
   - The size is chosen from the stored `X96ID` when a frame is wrapped. Deriving it from the
     frame's own camera would be more robust. Looked at for 311 and deferred: see
     [X96_311_HANDOFF](X96_311_HANDOFF.md).
   - An unknown camera ID falls back to 8192×6144.
   - ~~TC edge pixels have not been checked in a RAW dump.~~ Owner checked TC, fine (2026-12-11).
   - The RAW10 stride of 10200 is not 16-byte aligned. It works today, but watch for it if GPU
     paths are added.

Next priorities otherwise unchanged from `X96_310_HANDOFF.md`: stress test, then the consistency
plan (`CONSISTENCY_PLAN.md`).
