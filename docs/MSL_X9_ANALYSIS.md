# MSL 3.61 on the OPPO Find X9 Ultra — what it does differently (2026-12-23)

Sources: MSL APK (classes12 `mod/custom/msl`, `lib/arm64-v8a/libmsl*.so`, `assets/bundled-defaults-r240/fx9u.ark`).

## Capture / session (X9 profile, `DeviceRawProfiles`)
- `capture_path oppo_x9_dual_raw10`, RAW10, full 8160×6128 (main) / 8192×6144, binned preview RAW 4080×3064 / 4096×3072.
- **`session 32777`** (operating mode 0x8009) + session parameters `com.oplus.is.sdk.camera.package = 1` (Byte),
  `com.oplus.is.from.extension = [1]` — session only, never on requests. Mode selector (13 / 25, IntegerArray)
  only on full-size photo requests (`selector_scope photo`).
- Our X9U_014 had the keys but session type 0 → no VF gain. X9U_015 adds 32777.

## Quad-corrected Sabre (`libmslsabrequad.so`)
Embeds GCam's original Sabre GLSL blocks and its replacements (private GL programs, original restored after each draw):
- **merge** (`SampleNeighborhoodRBF`): default variant 0 = `MslQuadRegularGridRBF` — gathers the true physical 3×3
  around the target (virtual→physical quad permutation with crop phase), GCam's own Gaussian kernel, black level / gain
  per calibration channel. Variant 4 (test) = bounded affine "colour detail" fit over 5×5.
- **guide** (`ComputeStructureTensorFromGreen`): variant 0 = Sobel on the mean of the two greens per extracted cell
  (`MslQuadGreenTensor`, noise term 3/64); variant 1 = plane fit through 18 greens at physical positions.
- **entry point**: flow / rejection / covariance sampled +0.5 texel (cell centre) when quad is on.
Ours (X96_217/219/240) is the same family (credited to MSL) but by default 5×5 + colour plane fit + edge stretch, and
GCam's native guide (our plane-fit guide is off since X96_241: Mali issue). X9U_015 sets ours to 3×3 / no fit / no
stretch = MSL variant 0's merge.

## Sharpness
- `libmslsabresharp.so` / `msl_lens_sharpness`: full-res Sabre sharpening ×1.5 (3x), ×1.6–1.8 (10x), ×1.7–1.8 main/UW
  (18-level Sabre sharp table, same table as LMC "Sabre Sharp Tuning" and our X96_364).
- fx9u.ark GCam sharpening for slot `_3` (70 mm): L1 3.2–5.2, L2 0.8–2.1, L3 0.9–1.8; slot `_4` (230 mm): L1 4.5–10,
  L2 0.6–4, L3 0–3. DB's x9u0.74.24: L1 3.6–4.2, **L2 0.4–0.6, L3 0** → far less mid/fine detail.
- `lib_Sabre_RGB_Active_key = 08008052` (Sabre RGB off for merge 1).

## Other defaults (fx9u.ark)
- noise model 10 on all lenses (DB: 31 / 76), nm_coeff 0.8–1.6.
- HDR+e frames 15 (3x / 10x), 25 main (DB 30); ZSL frames 35–40.
- `libgcastartup.so` differs from ours in ~95 places (tuning tables + code patches, J0qZ build); not ported.
