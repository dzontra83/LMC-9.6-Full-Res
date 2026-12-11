# Next project: consistent output across GR1, GR3 and ER (from 2026-12-11)

Goal (owner): the same scene shot in GR1, GR3 and ER should come out with the same exposure, shutter, ISO, brightness
and colour, in ZSL and HDR+e, day and night. "Know what I get when I press the shutter."
The image may still differ in detail/noise (that is what the modes are for), but NOT in exposure, tone or colour.

## Known sources of difference today (check each in the current build, 290)

- EV curves (230/231, applied in the AESP hook) and highlight priority 278 (-1 EV, HDR+e -1.3 EV): which modes and
  paths get them.
- Bento: forced in GR3 ZSL only (short frame); `x96_bento16_on197.txt` opt-in; GR1/ER/HDR+e off.
- UW exposure trade (283: up to 33.3 ms, ISO floor 50) is ZSL only.
- Frame counts and merge differ: GR1 Sabre merge 1, GR3 merge 3, ER = remosaic + merge 1.
- RAW format: GR3 quad RAW10, GR1 quad RAW16, ER remosaiced Bayer -> black/white levels and noise models differ.
- Colour: GR3 shows a cyan-green corner cast and a bluer sky vs GR1/ER (2026-12-10 10:27 roof shots, ISO 50,
  ~1/700 s: corner RGB GR3 133/148/155 vs GR1 142/146/156) -> lens shading map or AWB differs in the GR3 path.
- Sharpness: GR1 1.10/1.05/1.00 by ISO (UW 1.00), ER none of ours; noise: GR3 sky noise ~0.5x GR1.

## Plan

1. **Measure first, change nothing.** (Built 2026-12-11: [checklist](CONSISTENCY_TESTSET.md), [results](CONSISTENCY_RESULTS.md), [`tools/consistency/measure.py`](../tools/consistency/measure.py).) Fixed test set: tripod, same scene, each of GR1/GR3/ER x ZSL/HDR+e x
   day/indoor/night, main + UW + tele. Script (host, Python) that reads each JPEG's EXIF (ISO, exposure, frame count
   if logged) + the matching x96.txt lines (AE spec, curve, ev278, Bento, frames) and measures mean luminance of
   matched regions, highlight clipping %, shadow level, grey-patch RGB / white balance, corner-vs-centre colour.
   Output one table per scene. Tolerances to aim for: brightness within 1/6 EV, same ET and ISO (+-10%) when no
   mode-specific reason exists, WB difference < 3 delta E, no corner tint.
2. **One exposure policy for all three modes.** (First fix: X96_312, HDR+e keeps GCam's feasible plan; next: X96_313 still-phone long exposure, experimental.) A single table keyed by scene brightness (viewfinder ET x ISO), with
   the same EV curve, highlight priority and Bento rule for every 50 MP mode; per-mode code only for real technical
   needs (RAW10 vs RAW16 range, frame count), documented.
3. **One colour pipeline.** Same AWB source, CCM and lens-shading map for all three; fix the GR3 corner cast.
4. **Then tone/noise.** Match tone curve and black level handling; keep detail/noise differences intentional.
5. Re-run the step-1 test set after every build; never ship a change that moves one mode without the others.

Rules unchanged: see `docs/X96_290_HANDOFF.md` (no binaries in git, colour corrections off by default, don't change
tele exposure unless asked, no blind builds).

## Evidence collected 2026-12-10 (owner's X300U, X96_290)

### GR1 vs GR3 vs ER, same scene (roof shots 10:26-10:27, all 8192x6144, ISO 50, ~1/700 s)

| | GR1 | GR3 | ER |
|---|---|---|---|
| Fine detail (tile texture, moss) | most | close to GR1, slightly softer | smoothest |
| Flat-sky noise (mean abs neighbour diff, 8-bit) | 1.87 | 0.96 | 1.38 |
| Even/odd column stripe (8-bit) | 0.07 | 0.09 | 0.09 (stripe fix works in all three) |
| Colour | neutral | cyan-green corners (corner RGB 133/148/155 vs GR1 142/146/156), bluer sky (173/179/197 vs 179/181/193) | neutral, matches GR1 |

Verdict: GR1 = detail, GR3 = clean but has a colour cast (lens shading / AWB in the GR3 path), ER = middle; ER did not
win on this scene. First fix candidate: GR3 corner cast.

### GR1 -0.3 EV "too bright?" vs RawR (10:15, overcast, same scene)

| | GR1 (-0.3 EV, UHDR on) | RawR MF11 |
|---|---|---|
| Exposure | 1/30 s, ISO 62 (ET x ISO 2.07) | 1/46 s, ISO 50 (1.08) -> GR1 captured ~0.9 EV more |
| SDR base image mean / p99 | 107 / 216 | 85 / 167 |

- GR1 is brighter in the SDR base image itself: longer exposure chosen by GCam AE plus HDR+ shadow lift; the -0.3 EV
  only partly offsets it.
- Both files carry an Ultra HDR gain map (MPF + hdrgm): on an HDR display the gallery brightens highlights (sky)
  further, so on the phone it looks brighter than the numbers.
- Test to separate them: same scene with UHDR off, and view the file on a non-HDR screen. Include UHDR on/off in the
  step-1 test set.

### Other notes from this session

- Owner wants colour corrections off by default; "know what I get when I press the shutter" is the priority.
- ChatGPT's X96_290 handoff reviewed (2026-12-10): good and honest. Gaps: 282-290 source bundles (their own scripts,
  guard290.c, tramp290.S, tests) are not in git -> commit the source parts (no APKs/.so); 290 binary-patches
  libx96cfa187.so although its source exists -> move the guard into source once 290 is device-confirmed; the
  nonblocking guard can skip ER GPU / NR GPU work with rc -290 -> check ER shots for -290 in x96.txt; the local
  row/column stripe fix (285/289) is UW GR1 only, main/tele use only 283's global column match.
- X200U: probe v11 solved the 50 MP burst (RAW16-only photo session), see `docs/X200U_HANDOFF.md`.

### Owner 11:20: "scenes with a lot of sky need lower EV"

Overcast shot (half the frame bright grey sky) came out with a near-white, washed sky. The daylight offset is a fixed
-0.2 (main) / -0.1 (tele) whatever the frame holds; 278 only reacts to clipped point lights (share >= 1000 x1e5 of
pixels at clip). Proposal: a "bright-area" term next to the T-based curve, computed from the same sampled RAW frames as
hp278 (every 8th): share of pixels above ~60-70% of white (not clipped). Daylight only (T <= 2e9): share 0-20% -> 0,
20-50% -> ramp to -0.5 EV, >50% -> -0.5 (tune on shots). Same hold/hysteresis as 281 to avoid flapping; apply the
same way in ZSL and HDR+e and on all lenses (consistency rule); log it; Experimental switch, off by default until
tested.

### X96_292 device results and decision (2026-12-10)

291 implemented the proposal but failed ART verification; 292 fixes the wide-register collision. Switch is opt-in, 65% usable RAW white threshold, daylight T <= 2e9, 20–50% share ramp to -0.5 EV. Log confirms sampling (34 measurements, max 5.353%, no activation). Two ISO50 50 MP overcast samples were acceptable at original -0.2 EV: ER p99 191, no clipped RGB channels; GR1 p99 225, 0.011% pixels with any clipped channel. Do not lower threshold on this evidence. Test bright white clouds / truly washed sky with switch off/on; only then consider multi-threshold diagnostics. See [X96_292_HANDOFF.md](X96_292_HANDOFF.md) for source and exact build hashes. The broader mode consistency plan is still open.
