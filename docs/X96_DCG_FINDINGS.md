# X96 DCG findings — 2026-12-18 (root gain trace + Xenius log + 18 GCam JPEGs)

Session 22:04–22:07, 12 MP DCG, X96_421b. Main ZSL + HDR+e (traced), tele, UW. Data: `x96dcg_31496` (uprobes, 600 s,
main events 22:04:01–22:05:00 only), `x96.txt` with `x96_levels331_on.txt`, JPEG maker notes via `tools/gcam_shotlog`
(`tools/analysis/noise/noise_vs_gain.py`).

## What the sensor really does (main IMX09E, mode 17)

- **Real dual conversion gain.** Every frame has two analog gains, `analogRealGain` (HCG) and `shortAnalogRealGain`
  (LCG), and their ratio is **exactly 8** in all 1225 traced frames (e.g. 64 / 8, 48.9 / 6.11). Registers: HCG
  areg 16128 = 64×, LCG sareg 14336 = 8×.
- **Reported ISO = 50 × HCG gain** (ISO 3200 ↔ 64×, ISO 536 ↔ 10.72×). The request is read on the LCG scale, so the
  driver reports 8 × the requested ISO. Xenius 335 (÷8) is therefore right: below the top, the delivered ISO equals
  GCam's plan in every HDR+e frame (536 → 67 → 536, 736 → 92 → 736; tele 820 → 816, 1700 → 1695; UW 1122 → 1119).
- **HCG analog tops out at 64× (ISO 3200).** Xenius 337 (top 3200) matches the hardware. Above it the driver only adds
  ISP gain after the RAW (`ISPDigitalGain`, reported as post-RAW boost): 2.0 normally, 2.35–8 on night stills, and
  **236×** on the night viewfinder (boost 23626). The RAW itself stays at 64×.
- **Post-RAW boost 2× on every DCG frame** (ISP gain 2.0). Handled by 348 / the LMC "Disable Digital ISO Gain" option.
- RAW: black ~1021–1026 (per frame, 375), main clip 8696 (13-bit range 7672 DN). Night viewfinder at 64× / 1/12.5 s:
  max 1100–1250, i.e. only ~100–200 DN of signal: at the analog top only a longer shutter adds real light.

## What GCam does with it

GCam treats DCG frames as an ordinary single-gain sensor:

- **Its own analog ceiling:** analog = min(ISO/50, cap), the rest "digital". Caps seen: main **32**, tele **16**,
  UW **44.4**. Main ISO 3200 frames → analog 32 × digital 2.0, but the sensor ran 64× analog. Tele ISO 6400 → 16 × 8.
  The old "max analog ISO main 1600 / tele 800" figures are these caps (ISO 1600 / 800 at base 50), not the sensor.
- **Noise model barely follows the gain.** Main: S 2.94e-4 at 10.7× → 4.87e-4 at 64× (×1.65 for ×6 gain). Tele:
  **S 3.157e-4 frozen** from 16× to 128×. UW 3.0e-4 → 7.2e-4. libgcam warns: *"Min iso in noise model is expected to
  be 50, but found 22.03"*. No `X96_266` in DCG: this model is LMC's / GCam's, not the driver's profile.
  Shot noise grows with gain, so at high ISO GCam very likely underestimates DCG noise several times → under-denoised,
  blotchy night shadows. The 350 / 379 "Sabre brightness" boosts treat the symptom.
- Single-gain model across the HCG→LCG switch: the DCG combine changes noise at the transition (shadows HCG, highlights
  LCG with ~8× the read noise in DN). A single S·x + O curve cannot describe that knee; how much it matters is unknown.

## Tele and UW

- Tele (mode 19): the 0x44d0 gain probe never fired in DCG (different code path). The DCG gate at 0x4ebc fired 2734
  times with `mode=4 ratio=1` (**DCGHDRRatio 1**) and its `val` is the analog register: gain = val / 32 and it matches
  reported ISO = 50 × gain (522 → 16.3× ↔ ISO 816, 1085 → 33.9× ↔ ISO 1695, 4096 → **128×** ↔ ISO 6400 on the night
  viewfinder). So the tele ran **real analog up to 128×** while GCam books it as 16× + digital 8×. Ratio 1 suggests
  no HCG/LCG combine on the tele; the v3 probe reads Again / S_Again at the SHDR/DCG block (0x59f8) to settle it.
- UW (mode 23, first measurement): the ×8 also holds (1122 → 1119, 1571 → 1566). Sensor side not traced.

## Verdict per Xenius rule

| Rule | Verdict |
|---|---|
| 335 ISO ÷8 | right (request is LCG-scale) |
| 336 floor 400 / top 3200 | top right on main (HCG 64×); floor plausible (LCG 1×); tele / UW sensor side unverified |
| 337 / 374 keep shutter above ISO 3200 | right direction: above 64× only shutter adds RAW signal |
| 348 boost 100 | right (boost is post-RAW ISP gain) |
| 375 driver black per frame | right |
| 350 / 379 Sabre brightness | symptom fix; cause is likely the noise model / GCam's analog split |
| (none) noise model | **wrong / unmeasured**: flat in gain, frozen on tele |
| (none) GCam analog ceiling | **wrong for DCG**: 32 / 16 / 44 vs 64 real (main) |

## Next

1. Measure DCG noise per ISO (flat field, main + tele + UW, ISO 400–3200 + night), RAW dumps in 12 MP DCG.
2. Fit S / O per lens for DCG (expect S ∝ gain, small O); check the HCG/LCG knee.
3. Build: inject a DCG noise model per lens from the frame's real gain, and give GCam the real analog ceiling for DCG
   (64× main) so its analog / digital bookkeeping matches the sensor.
4. `research/X96_DCG_20261218/X96_DCG_Probe_v3.sh`: adds tele / 200 mm SHDR-DCG block (0x59f8, Again + S_Again),
   200 mm (same offsets as tele, instruction-matched) and UW (imx06c 0x4a00, long / short gain). Run it during step 1.
