# X96_429 — DCG ZSL highlight AE (max −2 EV, default on); 428 becomes opt-in

Parent: X96_428 unsigned APK `dbde1f65…` (classes5 `bddb2ad7…`). Output: APK `b3e827af…`, classes5 `1dbfa363…`.
Only `classes5.dex` changes: `acquire.hp278`, `acquire.apply`, `acquire.pf`, both `LX96E;->onClick`.

## Why
428 kept the sky by switching P2 to HDR+ Enhanced, which removed zero shutter lag. HDR+ ZSL needs the viewfinder
frames themselves exposed for the highlights (Pixel: the HAL runs the viewfinder at HDR+'s short exposure). On the X300U
in 12 MP DCG the vivo AE exposes them for the mid-tones and GCam cannot steer it (`viewfinder_short_tet 0.000 ms`):
13:39:59 window shot, frames 10 ms ISO 406, sky 69 % clipped, GCam's plan 2.33 ms ISO 400.

## What
Revives X96_332 (RAW viewfinder clip servo + `aeExposureCompensation` on 12 MP requests; pinned off by 423):
- marker `x96_hlev332_on.txt` → `x96_dcgev429_off.txt`, both gates inverted: **on unless the off file exists**;
- only DCG viewfinder requests (`X96DCG339 == X96ID`) and bright scenes (last viewfinder ISO `X96VISO` ≤ 1600, i.e.
  not at the DCG night limit where 332 showed the driver only moves its post-RAW boost); otherwise the state is set to
  0 at once (GCam's own compensation stays);
- one decision every 8th 12 MP RAW frame (was 4th): clipped share (main / UW ≥ 8600, tele / 200 mm ≥ 16300) > 0.2 % →
  −2 AE steps (1/3 EV), < 0.02 % → +2, between: hold; **cap −12 steps = −2 EV** (AE step 1/6 EV, 368).
- Log: `X96_429 HL_EV id=… clipped x1e5=… -> AE comp … (1/6 EV steps, max -12)`.
- 428: marker → `x96_p2hdre428_on.txt`, branch inverted — P2 keeps ZSL unless that checkbox is ticked; a mode saved by
  428 is restored on the first `pf()` call.

Experimental menu: item 8 "P2 (DCG): HDR+ Enhanced instead of ZSL (428)" (checked = on), item 9 "DCG ZSL highlight AE,
max -2 EV (429 off)".

## Host checks (2026-12-19)
Reproducible. Every other method identical to 428. tyck / outsck / dexlayck / refck 0 (249). `verify429.py`: 10 pf
steps incl. the upgrade from 428 with a saved mode. Disassembly of the gate and servo read (first draft jumped back
into its own gate — caught and fixed before release).

## Test on the phone
P2, ZSL, the same window: expect `X96_429 HL_EV … -> AE comp -2 … -12` within ~2 s, `X96 zsl exposure` ET falling from
10 ms toward ~2.5 ms at ISO ~400, DNG ET to match, blue sky. Dim room / night: no HL_EV lines (or a reset to 0).
Watch for pumping (comp stepping up and down on a still scene) and for the darker preview in bright scenes.
Not shown here: whether the vivo DCG AE cuts ET for compensation in daylight (332 only proved it doesn't at night).
