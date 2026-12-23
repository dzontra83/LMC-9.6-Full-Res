# X96 noise model calibration — plan (started 2026-12-18)

**Goal:** give GCam a noise model (S, O per frame) that follows the X300 Ultra's real sensor gain on each lens, so the
merge and denoise behave the same at every ISO, instead of the hand-set multipliers stacked up over builds 211–367.
The finished build must work **without root**: root is only used now, to measure.

Update (2026-12-23): 50 MP dark frames: main model fine, tele profile frozen at ~16× → **X96_456** scales it (S × k, O × k², k = ISO/800 max 4). See rebuild/X96_456.

Status (2026-12-19): **parked.** Owner: 50 MP low-light shots and DCG shots show very little / no visible noise, so calibration is not worth the risk now. Revisit only if blotchy shadows or waxy (over-smoothed) texture show up in real photos.

Earlier status: step 1 tooling done, baseline read from the 418c test shots. Next: data collection (step 2).

## What we already know

**Sensor gain (measured 2026-12-18 with `research/probes/X96_Gain_Probe.sh`, stock Pro mode, 1/30 s)**

| Lens | Sensor | Real analog gain | Cap |
|---|---|---|---|
| Main | IMX09E (sensor0) | ISO ÷ 100; register r → 16384 / (16384 − r) | 91.02× (reg 16204, about ISO 9100); above it ISP digital gain (~1.41× at ISO 12800) |
| Tele 3.7× | S5KHPE (sensor3) | ISO ÷ 100; reg / 32 | 128× at ISO 12800 in Pro, ≥ 256× in auto |
| 200 mm | S5KHPE external (sensor4) | not measured | — |
| UW | IMX06C (sensor2) | not measured | — |

- ISO 50 is the same 1× analog as ISO 100 (no lower gain), so ISO 50 only changes the metadata.
- camx `maxIspGainList=imx09e,2.8120`.
- DCG (12 MP, 14-bit): measured 2026-12-18, see `docs/X96_DCG_FINDINGS.md`.

**Baseline: what GCam received in the 418c test (8 main GR1 shots, ISO 136–398, `noise_vs_gain.py`)**

- S follows the gain: about 2.3e-4 × gain + 1.2e-4 (S/gain 2.6–3.2e-4).
- O looked flat at low ISO, but the 420 night set (below) shows it is a normal floor + gain² curve.
- One frame in `IMG_20261218_141358888` (frame 16, same gain) carries a **4.3× higher S and O** than the other 16
  frames — find out which frame that is (Bento ultra pair? stand-in?) and whether that is intended.

**Xenius code that changes the noise model today (all in the X96 parent chain)**

| Build | What | Switch |
|---|---|---|
| 211 | ZSL noise model | `x96_zslnoise211_off.txt` |
| 243 | HDR+e daylight ×0.5 — off by default since 357 | `x96_hdrenoise243_on.txt` |
| 267 | ZSL profile follows frame ISO — off by default since 357 | `x96_noiseiso267_on.txt` |
| 345/346 | GR1 higher noise estimate (main) | `x96_gr1noise346_off.txt` |
| 367 | Tele GR1 HDR+e noise ×0.75 like main | `x96_telenoise367_off.txt` |
| — | Owner's LMC XML: Grain Intensity / Shadow Cleanliness / Dynamic ISO noise model | in LMC |

Before changing anything, find in classes5 (410/418c) exactly where each of these writes S / O and in which order, so
the final table replaces them instead of being multiplied on top.

**420 night set (14 main GR1 shots, 2026-12-18, ISO 100–3200, `noise_vs_gain.py`)**

- GCam's model is physically consistent: S ≈ 0.8e-4 + 1.85e-4 × g, O ≈ 2.4e-6 + 4e-8 × g² (g = analog × digital).
  S/g is about 30 % lower than in the 418c set (GR1 noise multiplier now 1.0).
- Manual ISO 3200 (analog 32×): GCam received S 5.8e-3, which follows the gain. The handoff's "requestedISO=null →
  low-ISO profile" lead does **not** show up in the merged model.
- **Lead:** in auto, GCam caps analog at **16× (ISO 1600)** and adds digital gain (1.46–1.95× seen at 1/15 s), but S
  and O stay at the 16× values (S 2.35e-3, O 2.01e-5 in all three shots). EXIF ISO (vivo base 50) shows the full total
  gain. If the HAL applied the full gain to the RAW, GCam underestimates noise by the digital factor (S ×1.5–2,
  O ×2–4) in exactly the darkest scenes; a stretched dark sky (`IMG_20261218_200959744`) shows low-frequency colour
  mottling. Confirm with `x96.txt` (`X96_157` EXIF_INPUT / delivered sensitivity) or a gain trace for one such shot.
  Two possible fixes: scale S by dgain and O by dgain², or let GCam use analog up to the sensor's 91× instead of
  digital gain (lower read noise).

**50 MP ISO ceiling of the vivo HAL (421 test, 2026-12-18 21:35):** on the 50 MP RAW stream the HAL delivers at most
ISO 1600 (main) / 3200 (tele), whatever is requested (asked 4551 / 9084 / 12800); the 12 MP viewfinder runs higher.
Xenius makes up the gap with its post-RAW boost (`postRawBoost`), i.e. digital gain. The stock Pro gain measurements
above may therefore not apply to 50 MP.

## Steps

1. **Tooling (done).** `tools/analysis/noise/noise_vs_gain.py` — per-frame gain and the S / O GCam merged with, from the
   JPEGs (via `tools/gcam_shotlog`), plus S/gain and O/gain² and an optional comparison with measured fits.
   `tools/analysis/noise/iso_series_fit.py` — measured S / O per CFA channel from 50 MP RAW dumps (`X96RAW_*.raw16`).

2. **Data collection (owner, phone; root optional).**
   - Target: a plain, evenly lit, out-of-focus surface (white wall or paper), no texture; phone on a support.
   - Turn on RAW dumps: empty `Download/x96_rawdump214_on.txt`, force-stop Xenius.
   - Sweep the ISO by changing the light only (lamp distance, curtains, a hand cupped over the lamp), same scene:
     main and tele, 50 MP GR1, about 8 levels from bright daylight down to the darkest the room allows (target ISO
     roughly 100, 200, 400, 800, 1600, 3200, 6400, 9100+).
   - With root: run `X96_Gain_Probe.sh 600` at the same time, so every frame has its real analog / digital / ISP gain.
   - Optional, same session: `X96_DCG_Probe.sh` with the 12 MP DCG mode for Alex's question.
   - Send: the JPEGs, the `X96RAW_*` files with `x96.txt`, and the probe folder. Turn the RAW dump off afterwards
     (delete the marker): dumps are 100 MB each.

3. **Analysis (here).**
   - `iso_series_fit.py <dump dir>` → measured S / O per ISO per channel.
   - Check the scale conversion between dump DN (10-bit, black 64) and GCam's normalised S / O on the brightest shot.
   - Fit per lens: S = a·g, O = b·g² + c (g = analog × digital × ISP), and mark where g passes the analog cap.
   - Compare with what GCam received (`noise_vs_gain.py --measured`): table of received ÷ measured per lens and ISO.

4. **Build 419 (rootless).** Replace the stacked multipliers with a per-lens table (a, b, c) computed from the frame's
   own gain, and treat ISP digital gain above the analog cap correctly. Off switch restores 418c behaviour.
   Parent: 418c (`rebuild/X96_413_418`, classes5 `9539a0bf…`). One change per build, as usual.

5. **Owner A/B:** same night and daylight scenes, 418c vs 419, main and tele, judged at 100 %. The owner's LMC XML noise
   sliders stay as they are; if 419 is right, they should need less extreme values.

## Rules carried over

No speculative builds, no firmware changes, SELinux stays enforcing. Keep 404 AF temperature, GPU priority, GR1 / GR3,
Bento and full-res configuration. Off switches are read once per app start (force-stop after changing them).
