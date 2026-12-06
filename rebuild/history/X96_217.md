# X96_217 — 216 + GR1 (GR3 + quad-corrected Sabre + Sabre sharpness ×1.15), stuck-pair hot pixels, mode list

Owner (08:44), after testing 216 on SR, GR and ER: hot pixels remain on SR and GR. Build 217 with both steps of the
MSL-style Sabre plan, rename GR to GR3, add a new GR1, and use a drop-down list instead of the toggle.

## What the 216 test showed

- All three shots logged `X96_216 EDGE_FILL 32 columns, 16 rows`. The black strips are gone.
- The "hot pixel" is a blue dot in ER and SR at sensor position (3307, 4370/4371), on the main camera:
  - It is a stuck **pair**: two adjacent photosites in one column of a quad cell, both bright.
  - The owner's main ER dump (from 07:57) has three more pairs at the same kind of position: (1999, 1294/1295), (5677, 2336/2337) and (6176, 3288/3289).
  - `hotq210` only repaired single photosites. For each pixel of a pair, the other one counts as a bright cell-mate, so the pair was never repaired.
  - SR comes out of vivo's remosaic as Bayer, which spreads the pair into a small blob.
  - GR had no hot-pixel pass at all.

## Changes

1. **Stuck pairs** (native `hotq210`, plus a new native `k()`):
   - **Quad frames (ER before Ed's remosaic, and now GR too):** a pair candidate is a column whose two photosites are both hot against the same-colour cells 4 px away, while the cell's other column is not. It is repaired only at a known defect:
     - the four pairs from the dump are seeded;
     - any other location is learned once it shows up in 3 separate shots. A defect sits at the same photosite in every shot, a small light does not.
     - The fix copies the other column's photosites (same colour, same cell).
   - On the owner's three main RAW dumps the seeded pair is repaired: 142/143 → 64/65.
   - **SR:** `srdef217` → `k()` repairs the known defects on vivo's Bayer frame. In an 8×8 window around each defect, a photosite more than 2× above its same-colour ring + 16 is set to the ring level. Log: `X96_217 SR_DEFECT fixed=N`.
   - Main camera only. `x96_hotpix209_off.txt` still turns the hot-pixel passes off.
2. **GR1** (mode 3) is GR3 with Sabre. The owner asked (09:20) that everything GR3 has stays in GR1, plus the 1.15 Sabre sharpness and the Sabre fix. ER, SR and GR3 are unchanged.
   - **Same as GR3:**
     - quad RAW and quad CFA;
     - hot photosites and stuck pairs;
     - pace, GR meter, TCR, dark-plan accept, and skipping the 202 exposure change;
     - GR noise model (S ×0.5, O ×0.5).
   - **Different from GR3:**
     - **Bento force:** off in GR1 unless `x96_gr1_bento217_on.txt` is present. The rev 2 test (09:31, same scene) came out blown-out white with a yellow cast in GR1: final RGB p99.9 255 against 173 in GR3. GR1 was the only Sabre (merge 1) shot with the Bento force on; ER and SR never had it, and it was built for GR's merge 3.
     - **Merge:** merge 1 (Sabre). `merge217` sets `merge_method_override 1` on the shot, after LMC's `merge_method_set`, in the same way GR3 forces 3.
     - **Frame format:** RAW16, because merge 1 cannot take RAW10.
     - **Sabre MTK fix:** left as LMC sets it, because merge 1 needs it (X96_116).
   - **Sabre sharpness ×1.15, GR1 only:**
     - This works like LMC's "Sabre Sharp Tuning → Use multiplier": all 54 values of the L / Radius / Details table for levels 1–18 are scaled. In the LMC build the table is at 0xbc680c (the RamPatcher$1 `adr_*` addresses); stock L1 is 2.5 / 0.006 / 0.02.
     - The table is found by its shape, not a fixed address: 18 (L, Radius, Details) triples, all Details 0.02. With the fixed address, rev 2 logged −10 because the loaded lib (the owner's custom lib on main) is a different build. The search was checked on the LMC and MSL builds: one match each.
     - Levels ≤ 0 (switched off, as in MSL's lib) are kept as they are.
     - It is applied in memory by native `t()` at every GR1 (50 MP) open and fire. A value LMC patched in since then (a per-lens setting) is scaled from its new value.
     - Outside GR1, our values are put back. `x96_sabresharp217_off.txt` turns it off.
     - Log: `X96_217 SABRE_SHARP x1.15 (GR1) written to N` / `restored (not GR1): N`.
   - **Sabre quad fix:** GCam's Sabre already has a quad path (`#define QUAD_BAYER`). Its extraction shader builds each 2×2 cell from four neighbouring quads, so virtual pixel v sits at physical v − {0,2,1,1}[v & 3]. This mapping was confirmed by running GCam's own extraction GLSL on Mesa. The guide and merge shaders then treat that grid as a regular Bayer, which is where the maze comes from.
     - Native `s()` (`native/x217gl.c`) hooks GCam's `glShaderSource` / `glCompileShader` imports: it patches libgcastartup.so's GOT, which is RELRO, using `mprotect`.
     - When a Sabre merge or guide shader defines `QUAD_BAYER`, its function is renamed and our quad-aware version is inserted before `main()`:
       - **merge** (`x217_merge.glsl`): RBF over the physical 3×3, each photosite at its true position;
       - **guide** (`x217_guide.glsl`): least-squares plane through each group of 8 greens at their true positions, with a calibrated noise term.
     - Bayer programs (ER, SR, other lenses, GR3) never define `QUAD_BAYER` and pass through unchanged.
     - If a rewritten shader fails to compile, the original source is put back and compiled again; the failure and its compile log are recorded.
     - Markers:
       - `x96_sabrequad217_off.txt` turns the hook off;
       - `x96_sabreforcequad217_on.txt` forces `#define QUAD_BAYER` into Sabre programs if GCam built them without it.
     - Log at camera open: `X96_217 SABRE_QUAD hook rc=` (1 = installed).
     - Log after each GR1 shot: `X96_217 SABRE_QUAD … sabreMerge= quadBayer= mergeQuadFixed= guideQuadFixed= compiledOK= compileFailedPutBack=`.
     - Idea credit: MSL (Bunsaku 2.55). The code is our own; nothing was taken from MSL's libraries.
3. **GR → GR3** (label and file suffix `_9.6-GR3`); GR1 uses `_9.6-GR1`.
   - Merge-3-only paths stay GR3-only: `equals` (merge 3 + Sabre MTK fix off) and `m3` (RAW10 pack).
4. **Panel button:** a list (ER / SR / GR3 / GR1) replaces the cycling toggle.
   - classes4 `OptionsButton.onClick` tag 10 is patched in place (`patch_dex217.py`, existing ids only): it calls `acquire.equals(Activity)`, which shows the `mode217` dialog.
   - The choice is saved with commit, the camera restarts, and `X96_217 50 MP mode -> N` is logged.

## Shader tests (Mesa llvmpipe, GCam's own GLSL)

GCam's blocks are extracted locally with `tools/x217/extract_gcam_glsl.py`; they are not committed.

| Test | Native quad Sabre | X96_217 |
|---|---|---|
| 10-frame merge, random sub-pixel shifts: green RMSE, fine lines | 0.134 | 0.089 |
| zone plate | 0.162 | 0.102 |
| text-like blocks | 0.197 | 0.155 |
| guide: edge direction error at 20°, 70°, 110°, 160° | 3.6–4.0° | 1.3° |
| guide: edge coherence | 0.70–0.91 | 1.00 |
| flat noise: tensor trace vs. noise term | matches (75 / 75) | matches (20 / 20) |

- The C rewrite compiles for RGGB, BGGR, GRBG and GBRG, and for the forced-QUAD variants.
- Bayer and SABRE_RGB programs pass unchanged.
- A compile failure puts the original back: `native/test_x217gl.py`, 34 checks.

## Hashes

| | SHA-256 |
|---|---|
| Output `XENIUS_X96_217_UNSIGNED.apk` (293,562,501 B) | `5dd1f35b2aceea33376aa7f92ed39fac5c6b500234e5d5ca6f5afe12c187b3ce` |
| `classes_205.dex` (unchanged) | `1c4c077186fd7ffc37b22c18501ac112c050af1d413531063ed25e2ee29f1e19` |
| `classes4_217.dex` (`patch_dex217.py` on the 174 classes4) | `d34a34eb14bbf6d34ef31f18344227ff4be0f0670c5969e6cd14e77a6d4b5dd5` |
| `classes5_217.dex` | `1e6a78f1db2c5a203ac754d74c85a15c94446aa11f5e2d79b53354c578addbea` |
| `libx96cfa187.so` (`cfa187.c` + `x217gl.c`) | `3c2072983964f2ba710fef146be3893e26ae1a65497b76c9ae77a935e61574fc` |
| `helper_gen.py` (216 + `patch217.py`) | `032f30494dff88b18f0839dddf26e75509460d07fe8668b9ea8a57e4a52a8c34` |

To build the lib, run `python3 native/gen_x217_glsl.py`, then the usual clang command with `cfa187.c x217gl.c` (still no imports, no relocations).

## Tests

- `test_217.py`: 99 checks (it replaces `test_216.py`). It covers:
  - mode labels, CFA, `m3` and `equals` for modes 0–3;
  - the mode list dialog and choice;
  - `sq217` / `sqlog217`;
  - `srdef217`;
  - the GR1 sharpness on/restore;
  - `merge217`;
  - GR1 TCR and noise model as GR3, and the Bento force (off by default in GR1, marker on, GR3 unchanged).
- All other interpreter tests pass.
- `tyck.py`: 196 methods, 0 problems.
- Native host tests:
  - `test_c217hot.c`: the seeded pair is repaired, a new pair is learned at shot 3, a light is kept, the SR blob is repaired;
  - `test_c217sharp.c`: ×1.15 once, a re-patched value is rescaled, exact restore, a non-table value is refused, a level set to −1 is kept;
  - `test_c217tab.c`: one table match in the LMC lib and one in the MSL lib;
  - all earlier host tests pass.

Credit: Ed (RawR). Idea credit: Ray, MSL.
