# X96_339 — DCG night ZSL: 6 fresh frames at GCam's plan (default on); 338 fps change off

Parent: exact X96_338 (`2f2b0efe…12eafe`). Only `classes5.dex` changes (`X96V.pv`, `acquire.apply` + marker).

| | SHA256 |
|---|---|
| APK (unsigned) | `a409be12bfc5b7c0939c0bb5fe3726c45279348d49b0b0de04910edb015d6000` |
| classes5.dex | `76ce30576b4988d1469f749cd24bc625c3b2d86e90fc154f4c9cd8738f835f66` |

## 338 result (owner 00:51, "same" as 337)
GCam already requests `aeTargetFpsRange [5, 30]`, so 338 never acted (no `X96_338` line). Tele DCG viewfinder:
50 ms @ ISO 6400 with `refBoost` 546–583 — the driver's ~5.6× digital boost is not in the RAW, so ZSL's RAW frames
are ~2.5 stops darker than the preview. GCam adds only 2 fresh frames at its plan (`max payload frames = 2`).

## What
- `X96V.pv`: 338's fps code is skipped (goto). Rear 12 MP preview/ZSL requests set System property `X96DCG339` =
  X96ID when the request carries `vivo.control.forceSensorMode`, else `-`.
- `acquire.apply` at GCam's `max_hdr_plus_burst_frame_count` read: 12 MP, `X96DCG339 == X96ID`, last viewfinder ISO
  `X96VISO ≥ 3200`, GCam's value < 6 → **6**. 50 MP unchanged. The fresh frames go through 335–337 as usual.
- Log: `X96_076 GCam HDR+ max payload frames = 2 -> X96_339 DCG night ZSL: 6`, then `PLAN_VECTOR frames=6`.

## Watch
Brightness/noise of tele/main night ZSL; capture time (+~0.5 s); stalls (12 MP RAW reader) — the 5 s watchdog applies.
Checks: build asserts, tyck / refck / outsck / dexlayck 0 problems, disassembly read by hand.
