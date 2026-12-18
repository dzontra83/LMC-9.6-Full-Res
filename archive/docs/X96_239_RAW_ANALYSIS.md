# X96_239 — offline analysis of the owner's RAW dumps (2026-12-06, 14:05–14:06 set)

Inputs (not committed): 4 GR1 shots on X96_239, main camera, each with a `x96_rawdump214_on.txt` RAW (first 50 MP
ZSL frame, after our hot-pixel / edge-fill prep) + the JPEG + the log (`58e865fc`). Scripts: `tools/analysis/raw239/`
(`X96RAW_DIR` = RAW folder, JPEGs in the sibling `z2/`).

| Shot | Scene | RAW frame | GR1 time (shutter → EXIF) |
|---|---|---|---|
| 1 14:05:51 | lit living room, portrait | 12.6 ms ISO 258 (+ Bento 8 ms ISO 86) | 9.7 s |
| 2 14:06:02 | dim room (gnome), landscape | 17.1 ms ISO 174 | 9.3 s |
| 3 14:06:17 | overcast outdoor, fine detail, landscape | 8.0 ms ISO 181 | 10.1 s |
| 4 14:06:32 | dark hallway, portrait | 100 ms ISO 1600 (×3.2 digital, EXIF 5100) | 12.4 s |

Log facts: `X96_239 SPLIT` rc 1027 (DrawArrays, DrawElements, DrawElementsInstanced, DispatchCompute hooked);
70 large draws per GR1 shot, all split, ~10.9 strips each; `dispatch=218` did not grow after the first shot, so
GCam's per-shot work is draws only. GR1 time is unchanged from the 9–10 s before 239 (12.4 s for the dark shot).

## RAW format (confirmed)

8192 × 6144 buffer, 16-bit LE, 10-bit, black 64, white 1023, real area 8160 × 6128. Quad Bayer **RGGB**: the red
2×2 cell is top-left of each 4×4 tile (cell means × the log's WB gains match in all four shots). The JPEG
registers to the RAW at scale 1.000 (SIFT, 160–1240 inliers); portrait JPEGs = `np.rot90(RAW, -1)`, i.e.
`np.rot90(JPEG, 1)` is sensor orientation.

## 1. Dark-scene streaks: made in processing, along sensor rows

**RAW (single frame):** white noise.
- Row and column means of the high-pass residual are 1.3–1.8× above pure white noise in all planes (shot 4:
  1.5–1.8× both ways, no direction stands out).
- Noise inside a quad cell is uncorrelated: shot 4 r = 0.006–0.015 between the 4 photosites of a green cell (0.007
  to the neighbouring cell). No in-cell or row / column correlation in the RAW that could make streaks.

**JPEG (sensor orientation, flat areas):** strongly anisotropic in every shot, always along sensor rows.

| Shot | streak index (rms d/dy ÷ d/dx) | noise autocorr along rows, lag 1 / 2 | across rows, lag 1 |
|---|---|---|---|
| 1 | 1.63 | +0.51 / +0.27 | −0.24 |
| 2 | 1.66 | +0.53 / +0.27 | −0.22 |
| 3 | 1.54 | +0.43 / +0.21 | −0.14 |
| 4 (dark) | **2.01** | **+0.71 / +0.41** | −0.11 |

- Noise power spectrum (shot 3): along-row frequencies flat (~300), across-row frequencies rising to 8–10× at
  0.44–0.5 cyc/px. The grain is smoothed along rows and left (or sharpened) across them: short dashes 3–5 px
  long along the sensor's long side = the vertical streaks the owner sees in portrait shots.
- Not a fixed pattern: mean residual by row % 4 is ±0.05–0.08 DN.
- Our GR1 code is symmetric in x and y: the merge kernel (`x217_merge.glsl`, mapping p → p + ((p & 3) + 1) / 2 on
  both axes) and the guide's green plane fit (gradient-noise covariance 0.1 / 0.1 / 0 for every cell parity). With
  isotropic input they cannot produce a row bias, **unless GCam's guide → kernel-covariance step or its extraction /
  alignment / finish is row-biased**. That can't be run offline (GCam's GLSL is not in the repo).
- Next: phone A/B (below). The meter for it is `tools/analysis/raw239/streak.py` (JPEGs only).

## 2. Detail: GR1 holds RAW detail up to ~0.17 cyc/px, little beyond the 12.5 MP limit

Shot 3, 96 px tiles on detailed areas, two-pass sub-pixel registration, kept only tiles with coherence > 0.9 at
0.04–0.10 cyc/px (47 tiles). Coherence of the JPEG luma with the single RAW frame (WB'd quad photosites as
pseudo-luma):

| band (cyc/px, 50 MP grid) | coherence median (p75) | JPEG / RAW amplitude |
|---|---|---|
| 0.04–0.10 | 0.94 (0.96) | 1.32 |
| 0.10–0.17 | 0.77 (0.86) | 2.23 |
| 0.17–0.25 | 0.33 (0.50) | 1.56 |
| 0.25–0.33 | 0.11 (0.19) | 0.94 |
| 0.33–0.42 | 0.04 (0.06) | 1.21 |

- 0.25 cyc/px is the limit of a 12.5 MP (binned) image.
- The RAW has real signal there: detailed tiles carry 2.9× / 3.0× the flat-tile power at 0.17–0.25 / 0.25–0.33
  (1.5× at 0.33–0.42). A JPEG that kept it would reach coherence ≈ 0.8; it reaches 0.33 / 0.11.
- The JPEG boosts 0.10–0.17 cyc/px 2.2× (sharpening) but does not carry the RAW's finer structure.
- Caveats: one noisy frame as reference; handheld burst with rolling-shutter wobble (local shifts vary 2–3 px between
  tiles) and wind in the trees; the pseudo-luma has some quad colour-cell energy at 0.25 on coloured surfaces.
- Meaning: in this handheld daylight shot GR1's 50 MP output resolves about what a well-sharpened 12.5–20 MP image
  would. Where the fine detail is lost (merge kernel support, residual misalignment in the 50 MP merge, GCam's finish)
  needs the same A/B set as §1 plus a tripod shot.

## 3. Highlights: no action

- RAW clipping: shot 1 0.16 % of photosites (lamps), shots 2–4 ≈ 0. JPEG ≥ 250 roughly where the RAW clips.
- Shot 2: the JPEG clips the red channel on the gnome (mean RGB 254 / 230 / 213) where the RAW is at 19–65 %
  of white (median 46 %): GCam's colour / tone mapping, not the sensor.
- Highlight recovery from the Bento short frame (shot 1: 4.7× less exposure, 2.2 EV) would only touch light sources
  in this set; not worth doing first.

## Next

1. **Phone A/B for the streaks and detail** (no build needed), same scene, phone resting on something, RAW dump
   on: dark scene (like shot 4) and a daylight detail scene (like shot 3), each in
   - GR1 (default),
   - GR1 with `x96_sabrequad217_off.txt` (restart the app: GCam's own quad Sabre, our kernel off),
   - GR3,
   - ER.
   Then `streak.py` on all JPEGs and `detail2.py` per RAW / JPEG pair.
   - Streaks only in GR1-ours → our kernel / guide (fix there).
   - In GR1 with the marker off too, not in GR3 / ER → GCam's Sabre quad path (fix in our rewrite of its guide /
     kernel covariance, or in the merge main()).
   - In all modes → GCam's finish (fix on the final RGB: an across-row noise filter in flat areas, GPU).
2. Then the dark-scene denoise and detail work from the 238 / 239 plan, aimed at whichever stage the A/B points to.

## 4. Phone A/B (14:32–14:36 set, log `a68c0296`): the streaks are ours, GR3 is the best mode today

Same two scenes, each in four modes, RAW dump on (GR1 ours 14:33:27 / 14:35:11; GR1 with
`x96_sabrequad217_off.txt` 14:36:07 / 14:35:49 (log: SABRE_QUAD hook=0); GR3 14:33:39 / 14:34:59; ER 14:33:56 /
14:34:33). Bright = overcast outdoor, 8 ms ISO ~190; dark = hallway, 100 ms ISO 1600 ×3.2.

| | GR1 ours | GR1 stock quad | GR3 | ER |
|---|---|---|---|---|
| streak index bright / dark (`streak.py`) | **1.52 / 2.00** | 1.00 / 0.99 | 1.02 / 1.00 | 1.01 / 0.99 |
| grain sd bright / dark (JPEG luma) | 1.31 / 3.18 | 2.38 / 5.77 | 1.64 / 4.17 | 2.23 / 4.82 |
| coherence with own RAW, 0.10–0.17 / 0.17–0.25 / 0.25–0.33 cyc/px (bright, `detail_any.py`) | 0.80 / 0.23 / 0.09 | 0.77 / 0.21 / 0.07 | **0.96 / 0.77 / 0.35** | 0.80 / 0.36 / 0.09 |
| tiles registered (of 700) | 148 | 105 | **696** | 150 |
| look at 2× (window, bright) | soft, smeared along rows | blue / orange fringes on every edge | **sharp, clean** | clean, a bit softer |

- **Streaks come only from our GR1 quad rewrite** (217 guide + 218/219/236 merge). With it off, GR1 grain is
  isotropic again, but GCam's own quad Sabre gives colour fringes (why 217 exists).
- The fault is a uniform extra smoothing along sensor rows (row-lag-1 correlation the same at every column phase,
  `colphase.py`; no row-phase position error on edges, `zigzag.py`). It also takes away fine detail: the
  owner's streaks and GR1's softness are the same fault.
- The shader maths is x / y symmetric; the asymmetry must come from what GCam feeds it on the phone (texture layout,
  `tex_size`, covariance order / frame under LMC's Sabre MTK fix), which the square Mesa tests in `tools/x217` could
  not show.
- **GR3** keeps by far the most RAW detail (caveat: its merge may sit on the dumped frame, which helps registration;
  the 2× crops agree with the numbers) and has isotropic grain.

**Next (owner's choice):**
1. Use **GR3** as the 50 MP mode now.
2. GR1 rework: 240 = diagnostic build with separate markers for the guide rewrite and the merge rewrite (and a
   transposed-covariance variant), one dark shot each with `streak.py` to find the half that smears rows; then fix
   or retire GR1.

## 5. MSL 2.70 (Hiyo-chan R200) vs ours, and a full-chain emulation (14:59 request)

MSL's `libmslsabrequad.so` carries each stock GCam block (fingerprint) and its replacement; read locally, not copied.

| | MSL "Quad-corrected Sabre" | ours (217–236) |
|---|---|---|
| virtual ↔ physical map | `v = p + ((p&3)+1)/2 − crop`; inverse from the packed10 form | `v = p + ((p&3)+1)/2` (same at crop 0, checked) |
| extraction crop | **`msl_quad_crop` uniform, from observed draws**; zero-crop fast path | assumed (0,0) |
| guide | default: Sobel on cell-mean greens (noise term 3/64); trial: 18-green plane fit (same positions as ours) | 4 × 8-green plane fits (same positions at crop 0) |
| merge target | `uv·2·tex − 0.5 + crop` (photosite index) | `uv·2·tex − 1` (one photosite up-left; whole-image shift only) |
| merge kernel | GCam's Gaussian on the physical 3×3 (adaptive 5×5 trial), covariance unchanged | 5×5, edge-following stretch (`X96_ALONG 0.5`), green-guided plane fit for R/G/B |
| colour fit | trial only: per-channel bounded affine, condition trace² < 100 det, needs weight ≥ 0.95 | always (219), gated by weight ≥ 0.95 (236) |
| half-cell map reads | yes | yes (236, idea from MSL) |

GCam conventions checked against its own GLSL: the guide's diagonal derivatives (`dx = gx + gy`, `dy = gx − gy`, then
`RotateStructureTensor`) and the `(xx, yy, xy)` covariance order in `GetKernelWeight` match ours; the extracted
texture layout `x y / z w` matches our `texelFetch(v >> 1)[slot]`; everything is `highp`.

**Phone fault signature (`acf2d.py`):** GR1-ours luma noise is correlated only within the same row (+0.70 / +0.41 at
1 / 2 px) and ≈ −0.08 to every other row: the kernel has almost no height. Stock quad: +0.09 / +0.11, isotropic.

**Emulation (`tools/x217sim`):** our guide tensor on noise is isotropic (xx / yy 1.00, noise term 0.2 = its true
variance) for crops (0,0) (2,0) (0,2) (1,0); our merge is isotropic for 1 / 8 frames and 4 kernel widths; the full
chain on the real dark RAW (real gains, non-square texture, GCam's guide entry point and packed covariance, 4 parameter
sets) is isotropic for native / ours guide × native / ours merge. A crop offset only permutes positions (hurts
detail, not noise isotropy).

**So the row smearing comes from something only the phone has:** the exact shader text after LMC's Sabre MTK fix,
the real uniforms (crop_offset, tex_size, covariance parameters / ranges), the real flow / rejection, or the driver.

**Next: 240 = capture build.** Our GL hooks already see every Sabre program; at the first large Sabre draw, log
the active program's `#define`s and uniforms (`crop_offset`, `tex_size`, `covariance_parameters1/2`,
`cov_range_*`, `flow_scale_offset`, `frame_info`) and optionally save the three Sabre sources to a file for local
emulation; plus markers that switch off the guide rewrite, the merge rewrite, the edge stretch and the plane fit
one at a time. One dark GR1 shot per marker then names the culprit, and the emulation can be rerun with the
phone's exact inputs.

## 6. 240 marker set (15:42–15:47, log `ea15f0e2`): our guide is the fault

Seven GR1 shots, dim indoor (23 ms, ISO ~230), RAW dumps, GCam's Sabre sources dumped.

| shot | variant | streak index | grain sd |
|---|---|---|---|
| 15:42 / 15:43 | 240 default (+ source dump) | 1.67 / 1.69 | 1.5 |
| 15:44 | **our guide off** | **1.00** | 2.83 |
| 15:45:12 | our merge off | 1.55 | 1.89 |
| 15:45:54 | edge stretch off | 1.62 | 1.60 |
| 15:46 | plane fit off | 2.01 | 1.48 |
| 15:47 | 3×3 merge | 1.15 | 2.10 |

2× crops of the lace pot: our-guide-off is clearly the sharpest; every variant with our guide is smeared.

**Capture (`X96_240 SABRE_CAPTURE`):** crop_offset 0,0; extraction 16-bit quad path (`def` 0xb3); guide and merge
programs carry `SQRT_COLOR_SPACE`; guide `covariance_parameters1 = (4.545, 1.010, −31, 3.030)`,
`covariance_parameters2 = (0.7215, 44.47)` → `ComputeGradientBlurring` is 0 everywhere, so GCam's round flat-area
kernel is never used and each kernel follows the guide's tensor; covariance texture RGB10_A2 with
`cov_range_rg = (0.367, 24.45, 0.367, 25.68)`, `cov_range_b = (−6.98, 14.0)`; extracted Bayer RGBA16F.
Dumped sources = the GCam 9.6 blocks from MSL's lib, unchanged, plus `kDefSqrtColorSpace`.

**Emulation with the phone's exact blocks and uniforms** (`tools/x217sim/t_real.py`, flat window of the 15:42 RAW):
native and our guide both pick x / y kernel orientations 50 / 50 and the merge output is isotropic. The fault does
not reproduce on Mesa → phone-side (Mali). Our guide is the only Sabre shader with dynamically indexed local arrays
(`vec2 P[8]; float Z[8]`).

**241:** GR1 = GCam's guide + our quad merge (marker brings ours back).

## 7. 241 on the phone: GR1 vs GR3 (15:58, log `e0dadcb3`, JPEGs only)

Same indoor scene, ISO 210 / 213, 18.5 ms. Owner: "ok, just a little noisier than GR3".
Capture confirms 241 runs GCam's guide (`SABRE_CAPTURE flags=1`, `mode=17`).

| | GR1 (241) | GR3 |
|---|---|---|
| streak index | 1.00 | 0.99 |
| luma grain, fine (σ 1 residual, flat areas) | 2.45 | 1.02 |
| luma grain, σ 2.5 / σ 6 | 2.67 / 2.71 | 1.39 / 1.61 |
| chroma Cb / Cr, fine | 0.83 / 0.24 | 0.40 / 0.18 |
| edge high-frequency energy (σ 1) | 2.12 | 0.87 |

GR1 carries about 2× GR3's fine luma grain and about 2.4× its edge detail: one Sabre merge and ×1.15 Sabre
sharpness (217, per-ISO since 219) against GR3's merge 3. First test: `x96_sabresharp217_off.txt` (no build).

## 8. Offline merge comparison on four owner RAW dumps (`tools/x217sim/t_scenes.py`, `m_scenes.py`)

Scenes: bright (ceiling lamp, z1 12.6 ms ISO 258, 0.16 % clipped), dim (z4 lace room, 23 ms ISO 216),
detail (z3 street, 8 ms ISO 193), night (z3 marble shelf, 100 ms ISO 1600). One detailed and one flat 1024×768 crop
each. GCam extraction + GCam guide (the 241 GR1 path) with the phone's captured uniforms, noise model fitted per
crop, then merge variants. **Single frame only** (the phone merges ~17), so absolute noise is far above the JPEG's.

| variant | grain vs 241 | chroma noise vs 241 | quad-period artefacts | edge contrast vs 241 |
|---|---|---|---|---|
| GCam merge | +2…+4 % | −14…−22 % | **2–5× higher** (detail 635 vs 137) | +0…+5 % |
| 241 (ours) | — | — | low | — |
| 3×3 | +4…+8 % | −1…−3 % | 1.3–2.6× higher | +1…+4 % |
| kernel ×1.25 | −3…−4 % | −6…−8 % | about equal | −1…−2 % |
| **kernel ×1.5** | **−10…−15 %** | **−17…−19 %** (≈ GCam) | about equal | −2…−6 % |
| R/B kernel 0.5 | −5…−9 % | −4…−7 % | slightly higher | −1…−4 % |

Visual 2× crops: differences are small at single-frame level; GCam's merge shows the quad checker texture in the
street scene. Kernel ×1.5 is the only clean noise lever (luma and chroma both down, artefacts unchanged), at a few %
edge contrast. GR1's 2× grain vs GR3 on the phone (§7) is mostly the merge itself (one Sabre pass vs merge 3), which
single frames can't model; kernel ×1.5 would take off roughly a sixth.
