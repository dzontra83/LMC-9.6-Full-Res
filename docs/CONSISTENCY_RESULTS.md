# Consistency results (step 1 measurements, build 311)

Raw logs and JPEGs are not in git. Tables from `tools/consistency/measure.py`.

**Summary (step 1 done, 2026-12-11):** GR1, GR3 and ER make the same exposure and white-balance decisions on main,
UW and tele, in ZSL and HDR+e, and render within tolerance wherever the scene was fixed. The only real
inconsistency was the HDR+e bracket fallback (`single_above_max`) adding exposure at random: fixed in X96_312.
The 290 GR3 cyan-green corner cast was not reproduced. Open choices: HDR+e vs ZSL brightness (~0.35 EV, the ZSL
−0.3 curve), and night HDR+e being darker than ZSL (sensor ISO 1600 / 200 ms limits → X96_314 long exposure).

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

## Main, daylight (2026-12-11 09:20–09:21, overcast, shaded wall with plants, tripod)

Verdict: ZSL modes match (≤0.05 EV, ΔE ≤ 1.6, same AWB). HDR+e GR1 and GR3 match; **ER HDR+e is +0.22 EV**, but
not because of ER: that shot hit `X96_157 BRACKET fallback reason=single_above_max`. GCam planned 20.1 ms / ISO 462;
the plan was rejected as "above max" (plan TET > 1.5× viewfinder TET) and the fallback (`cap158`, independent VF
policy) requested 20.0 ms / ISO 595, i.e. 1.28× **more** than the rejected plan. GR1/GR3 HDR+e used GCam's plan
(19.8 ms / ISO 456) directly.

Same mechanism in the earlier night HDR+e shots (stress test 2): main single_above_max, plan 87.9 ms/ISO 1752 →
fallback 126.7 ms/ISO 1600; tele invalid_single, plan 333 ms/ISO 5100 → 200 ms/ISO 3200 (FM_MATCH 1.45 / 1.57 vs
the original frame). So the HDR+e "more exposure than planned" cases are this fallback, it depends on the
viewfinder meter at that instant, and it can hit any mode. **Step 2 candidate:** when the single-group plan is
rejected as too bright, the fallback must not end up brighter than the plan (cap at the plan / 1.5× VF, or keep
GCam's plan); decide with the owner whether the extra night exposure is wanted.

GR3 corner cast (290, daylight): not present. Top corners on the daylit wall vs upper wall centre: every mode
da −0.2…−1.3, db +0.7…+2.4 (slightly warm, not cyan-green), identical pattern in GR1/GR3/ER.

### day · main · HDR+e  (ref: GR1 092119416)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 092119 | 19.8 | 456 | 9.12 |  | 1.00 | -2.12 (-2.08) | +0.00 | 136 | 0.00 | 1.6 | 0.0 | – |  |
| ER | 092015 | 20.0 | 595! | 11.86 |  | 1.28 | -1.91 (-1.88) | !+0.22 | 147 | 0.00 | 1.1 | 2.2 | – |  |
| GR3 | 092104 | 19.8 | 456 | 9.12 |  | 1.00 | -2.13 (-2.08) | -0.01 | 136 | 0.00 | 1.0 | 1.9 | – |  |

### day · main · ZSL  (ref: GR1 092137333)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 092137 | 33.3 | 223 | 4.46 | -0.30 |  | -2.47 (-2.42) | +0.00 | 122 | 0.00 | 1.7 | 0.0 | – | awb R2.23 B1.77 |
| ER | 092032 | 33.3 | 214 | 4.28 |  |  | -2.51 (-2.46) | -0.05 | 121 | 0.00 | 1.8 | 0.4 | – | awb R2.22 B1.77 |
| GR3 | 092055 | 33.3 | 217 | 4.34 | -0.30 |  | -2.46 (-2.40) | +0.01 | 123 | 0.00 | 1.5 | 1.6 | – | bento 8.0ms/ISO151; awb R2.23 B1.77 |

## Main, dim indoor (2026-12-11 09:28–09:30, low light, tripod)

Verdict: modes match (≤0.07 EV, ΔE ≤ 1.0). All three HDR+e shots took the bracket fallback (`product_order`): GCam
planned two groups, short 68 ms/ISO 667 and long ~113 ms/ISO 5100; the fallback gave 200 ms/ISO 1600 (requested
2730, main RAW50 caps at 1600): ~0.55× GCam's long frame, not more. ZSL: GCam plan `invalid_second`, VF policy
100 ms/ISO 1600. HDR+e comes out ~0.4 EV **darker** than ZSL here (opposite of indoor/day, where HDR+e is ~0.35 EV
brighter because ZSL has the −0.3 curve).

So the fallback is not "always brighter": in bright scenes it overrides a feasible GCam plan (day ER +0.22 EV); in
the dark it replaces a plan the RAW50 sensor can't do (ISO 5100) with the most it can do. Proposed step 2 rule:
use GCam's HDR+e plan whenever it is physically achievable on RAW50 (ISO ≤ cap, ET ≤ limit); fall back only when
it isn't, and then never above the plan's exposure.

### dim · main · HDR+e  (ref: GR1 092853665)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 092853 | 200.0 | 1600 | 28.13 |  | 0.88 | -3.71 (-3.91) | +0.00 | 66 | 0.02 | 9.5 | 0.0 | – | HDR+e fallback:product_order |
| ER | 093012 | 200.0 | 1600 | 28.13 |  | 0.88 | -3.64 (-3.83) | +0.07 | 69 | 0.02 | 8.5 | 0.2 | – | HDR+e fallback:product_order |
| GR3 | 092916 | 200.0 | 1600 | 28.13 |  | 0.88 | -3.69 (-3.90) | +0.02 | 66 | 0.02 | 9.0 | 0.7 | – | HDR+e fallback:product_order |

### dim · main · ZSL  (ref: GR1 092821555)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 092821 | 100.0 | 1600 | 32.00 |  |  | -3.27 (-3.48) | +0.00 | 79 | 0.02 | 6.0 | 0.0 | – | plan:invalid_second; awb R1.77 B2.52 |
| ER | 092950 | 100.0 | 1600 | 32.00 | -0.07 |  | -3.27 (-3.47) | +0.01 | 79 | 0.03 | 5.9 | 1.0 | – | plan:invalid_second; guard released 1305ms; awb R1.77 B2.50 |
| GR3 | 092930 | 100.0 | 1600 | 32.00 | -0.07 |  | -3.27 (-3.46) | +0.01 | 79 | 0.03 | 6.4 | 0.9 | – | plan:invalid_second; awb R1.76 B2.51 |

## UW, daylight (2026-12-11 14:18–14:20, tripod)

Verdict: HDR+e GR1/GR3/ER match (≤0.08 EV, ΔE ≤ 1.7). ZSL: ER +0.14 EV, GR3 +0.23 EV (just over 1/6), ΔE ≤ 2.5,
same AWB. The ZSL shots were taken in the order GR3 → GR1 → ER over 80 s; GR3 got the least total gain
(ISO 133 × dgain 1.85 vs GR1 145 × 2.01, −0.24 EV) yet came out +0.23 EV brighter, i.e. the daylight was brighter
then and AE only partly followed it. Read as light change, not a GR3 rendering difference; repeat the ZSL trio
quickly if it needs proof. No UW-specific problem found.

### uw · UW · HDR+e  (ref: GR1 141902603)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 141902 | 13.0 | 337 | 4.68 |  | 1.00 | -4.00 (-3.24) | +0.00 | 60 | 0.23 | 12.8 | 0.0 | – | awb R1.77 B2.09 |
| ER | 142000 | 14.1 | 304 | 4.22 |  | 1.00 | -3.94 (-3.22) | +0.06 | 60 | 0.20 | 12.9 | 1.7 | – |  |
| GR3 | 141850 | 13.6 | 335 | 4.65 |  | 1.00 | -3.92 (-3.22) | +0.08 | 62 | 0.11 | 12.7 | 0.4 | – |  |

### uw · UW · ZSL  (ref: GR1 141919885)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 141919 | 33.3 | 145 | 2.01 |  |  | -3.76 (-3.12) | +0.00 | 69 | 0.26 | 9.0 | 0.0 | – | bento 8.0ms/ISO92; awb R1.78 B1.99 |
| ER | 141940 | 33.3 | 138 | 1.92 |  | 1.00 | -3.62 (-3.03) | +0.14 | 73 | 0.23 | 7.7 | 1.8 | – | bento 8.0ms/ISO95; awb R1.74 B2.03 |
| GR3 | 141838 | 33.3 | 133 | 1.85 |  |  | -3.53 (-3.00) | !+0.23 | 79 | 0.13 | 6.5 | 2.5 | – | bento 8.0ms/ISO95; awb R1.73 B2.02 |

## Tele, indoor lamp light (2026-12-11 14:41–14:42)

Verdict: exposure decisions match (ZSL ET 29.6–31.1 ms / ISO 600–630 / gain 12.0–12.6; HDR+e 32.6–33.9 ms /
ISO 541–550 / gain 10.8–11.0; AWB gains identical, R1.46 B2.29–2.33). The framing moved between shots (gnome
position/crop differs, ER clearly shifted), so the centre patch hits different parts of the red gnome and the
table's ΔE (up to 7.3) and the −0.14…−0.28 EV are content, not rendering. Whole-frame colour is close in all six
(a* +4.5…+6.7, b* +16.8…+17.5). No tele-specific mode difference shown; a re-shoot with fixed framing would be
needed to prove the remaining ~0.2 EV.

### tele · tele · HDR+e  (ref: GR1 144137430)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 144137 | 32.6 | 550 | 11.00 |  | 1.00 | -3.48 (-2.52) | +0.00 | 36 | 0.10 | 27.6 | 0.0 | – |  |
| ER | 144230 | 33.9 | 541 | 10.82 |  | 1.00 | -3.62 (-2.67) | -0.14 | 34 | 0.10 | 29.7 | !7.3 | – |  |
| GR3 | 144123 | 33.1 | 548 | 10.96 |  | 1.00 | -3.76 (-2.82) | !-0.28 | 33 | 0.02 | 27.8 | !3.5 | – |  |

### tele · tele · ZSL  (ref: GR1 144152336)

| mode | time | ET ms | ISO | dgain | EV230 | FM | bright EV | ΔEV | p50 | clip % | shadow % | ΔE | corner | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GR1 | 144152 | 31.1 | 600 | 12.00 |  |  | -3.46 (-2.54) | +0.00 | 42 | 0.10 | 25.7 | 0.0 | – | bento 11.8ms/ISO385; awb R1.46 B2.32 |
| ER | 144211 | 29.7 | 630 | 12.60 | +0.00 |  | -3.61 (-2.69) | -0.15 | 39 | 0.02 | 26.4 | 2.5 | – | bento 11.3ms/ISO365; awb R1.46 B2.33 |
| GR3 | 144111 | 29.6 | 611 | 12.22 | +0.00 |  | -3.52 (-2.62) | -0.06 | 44 | 0.04 | 23.1 | !3.3 | – | bento 11.2ms/ISO363; awb R1.46 B2.29 |
