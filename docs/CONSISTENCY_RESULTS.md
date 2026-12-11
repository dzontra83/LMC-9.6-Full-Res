# Consistency results (step 1 measurements, build 311)

Raw logs and JPEGs are not in git. Tables from `tools/consistency/measure.py`.

## Main, indoor (2026-12-11 08:23–08:25, lamp-lit room, tripod)

Verdict: GR1, GR3 and ER match within measurement noise in both ZSL and HDR+e: same ET/ISO/gain (±1 ISO), brightness within 0.01 EV, colour ΔE ≤ 0.8, same AWB gains. HDR+e is ~0.35 EV brighter than ZSL, which is the −0.3 EV ZSL curve (230/231) — a ZSL vs HDR+e choice, not a mode inconsistency.

### indoor · main · HDR+e  (ref: GR1 082408598)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 082408 | 22.4 | 511 | 10.22 |  | 1.00 | -2.11 (-2.38) | +0.00 | 134 | 0.05 | 0.6 | 0.0 | – |  |
| ER | 082426 | 22.4 | 510 | 10.20 |  | 1.00 | -2.11 (-2.40) | +0.00 | 135 | 0.04 | 0.6 | 0.8 | – |  |
| GR3 | 082351 | 22.4 | 510 | 10.20 |  | 1.00 | -2.11 (-2.39) | +0.00 | 133 | 0.05 | 0.4 | 0.3 | – |  |

### indoor · main · ZSL  (ref: GR1 082539505)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 082539 | 33.3 | 277 | 5.54 | -0.30 |  | -2.46 (-2.76) | +0.00 | 121 | 0.01 | 0.9 | 0.0 | – | bento 8.0ms/ISO192; awb R2.32 B1.97 |
| ER | 082449 | 33.3 | 276 | 5.52 | -0.30 |  | -2.45 (-2.73) | +0.01 | 121 | 0.02 | 0.9 | 0.4 | – | bento 8.0ms/ISO192; awb R2.32 B1.96 |
| GR3 | 082524 | 33.3 | 278 | 5.56 |  |  | -2.45 (-2.73) | +0.01 | 120 | 0.00 | 0.8 | 0.3 | – | bento 8.0ms/ISO193; awb R2.32 B1.96 |
