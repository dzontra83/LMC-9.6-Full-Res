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

## Main, flat white wall (2026-12-11 08:47–08:48, room light)

Verdict: modes match. Brightness within 0.09 EV, colour ΔE ≤ 1.2, AWB gains identical; GR3 ZSL ISO 112 vs 101 (+11%, metering noise, +0.09 EV). Corner values 3.3–4.3 are the same in every mode and follow one pattern: left corners warmer (b* +2…+4), right cooler (b* −1…−3), bottom 1.1–1.6 EV darker than centre. That is the lighting on the wall (uneven, mixed sources), not a mode-specific cast; no GR3 cyan-green corners here (the 290 cast was in daylight). Re-check corners on a daylight-lit wall.

### flat · main · HDR+e  (ref: GR1 084754749)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 084754 | 13.5 | 323 | 6.46 |  | 1.00 | -1.60 (-1.44) | +0.00 | 158 | 0.00 | 0.0 | 0.0 | !3.5 |  |
| ER | 084847 | 13.6 | 324 | 6.48 |  | 1.00 | -1.65 (-1.49) | -0.05 | 155 | 0.00 | 0.0 | 0.8 | !3.8 |  |
| GR3 | 084809 | 13.6 | 325 | 6.50 |  | 1.00 | -1.64 (-1.47) | -0.04 | 156 | 0.00 | 0.0 | 1.2 | !4.2 |  |

### flat · main · ZSL  (ref: GR1 084742614)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 084742 | 33.3 | 101 | 2.02 |  |  | -2.01 (-1.86) | +0.00 | 139 | 0.00 | 0.0 | 0.0 | !3.3 | awb R2.07 B2.09 |
| ER | 084828 | 33.3 | 106 | 2.12 | -0.30 |  | -1.99 (-1.82) | +0.02 | 140 | 0.00 | 0.0 | 0.1 | !4.3 | awb R2.07 B2.09 |
| GR3 | 084817 | 33.3 | 112! | 2.24 | -0.30 |  | -1.92 (-1.75) | +0.09 | 143 | 0.00 | 0.0 | 1.1 | !3.9 | bento 8.0ms/ISO77; awb R2.06 B2.10 |
