# X96_311 handoff — 11 December 2026

## Status
- **310 stays the working baseline** until 311 is device-tested. 308 remains the older fallback.
- **311 = 310 + faster UW stripe correction**, native only. The output should be bit-identical to 310; only speed
  should change. Details, hashes and tests: [README311](../rebuild/X96_311/README311.md).
- 310 device check of 2026-12-11 (4 main + 2 UW): [X96_310_LOG_2026-12-11](X96_310_LOG_2026-12-11.md). UW
  8192×6144 is now verified end to end; no edge strip on any of the six JPEGs.

## Frame-camera geometry (review item) — not changed in 311
The review suggested taking the RAW50 active size from the frame's own camera instead of the `X96ID` system
property. Findings in the 310 DEX:
- `X96ID` is read in 27 methods, including the X96F/R/U constructors and six sites in `acquire.mg160`, which
  wraps each RAW50 frame. The frame objects there (`prw`/`png`, the HAL 8192×6144 buffer) carry no camera ID.
- In the logs, wrapping happens while the burst is captured (within ~1.5 s of FIRE), and a session change logs
  `X96_150 RESET invalidated previous burst and drained buffers`, so frames from a closed camera are not wrapped
  later under the new ID. Lens switching 3→9→5 always gave the right size in the 310 logs.
- A real fix would tag each frame with its camera at `accept150` (keyed by timestamp) and look it up in mg160:
  new bytecode in hot paths, the same kind of change that produced the 309 VerifyError.
Decision: not worth that risk for a race the drain already closes. Revisit only if a log ever shows a wrong-size
frame (a main frame wrapped as 8192×6144, or UW as 8160×…). The unknown-ID fallback to 8192×6144 is unchanged.

## Next
1. Owner: install 311, shoot UW GR1 (flat ceiling + detail), then one main and one tele as controls. Compare
   `PREP_MS` (310 UW ~530 ms/frame) and shot time; look for any visible difference vs 310 (there should be none).
2. Still open from 310: AE guard 2.5 s timeout (needs a log where it fires), TC edge pixels in a RAW dump,
   the stress test in [X96_310_HANDOFF](X96_310_HANDOFF.md), then [CONSISTENCY_PLAN](CONSISTENCY_PLAN.md).
