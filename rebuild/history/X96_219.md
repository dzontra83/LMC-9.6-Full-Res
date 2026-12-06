# X96_219 — 218 + GR1 colour detail, warm-shadow diagnostics, per-ISO GR1 sharpness

**Rev 2 (owner 13:29: "put option 3 as default"):** per-ISO GR1 sharpness is now on by default;
`x96_gr1_sharpiso219_off.txt` brings back ×1.15 at every ISO. Lib unchanged from rev 1.

Owner (13:12), after the 218 tele test (GR1 vs GR3, ISO ~1250): "Do all 3" — (1) cleaner colour on fine detail,
(2) the warm shadow tint in GR1, (3) less sharpening boost at high ISO as an option.

ER, SR and GR3 are unchanged. Everything below is GR1 only.

## 1. Colour detail in the GR1 merge (`native/x217_merge.glsl`)

On a quad sensor each colour arrives in 2×2 clumps, so inside the 5×5 window the red, blue (and partly green)
samples sit off to one side of the target. 218 averaged them where they were, which leaves false colour on fine
detail and steps on edges.

219 fits a weighted plane through the greens of the window (local gradient) and moves every colour's weighted mean
back to the target along that gradient (`mean − grad · centroid`). Red and blue therefore follow green's detail and
only their difference to green is averaged.

- **Fit quality gate (`X96_R2`):** the correction is scaled by the share of the green variance the plane explains,
  so thin lines and noise (where a plane does not fit) keep 218's behaviour.
- **Clamp (`X96_CM 0`):** red and blue never leave the range of their own samples, so saturated coloured edges
  (orange on black) get no halo.
- **Kernel width:** red / blue use the same edge-following kernel as green (`X96_CW 1.0`); wider chroma kernels
  were tested and gave more false colour.
- No extra texture reads (still 25 per output pixel per frame); a little more arithmetic.

### Test (Mesa llvmpipe, GCam's own Sabre merge GLSL, `tools/x217/t219.py`)

The raw carries the owner's white-balance gains (R 2.04, B 1.58) and a black level of 64. Kernel covariance per pixel
from the scene structure (along edges, isotropic in flat areas). 4 frames with sub-pixel motion:

| | true Bayer | quad 217 | quad 218 | **quad 219** |
|---|---|---|---|---|
| false colour on grey detail (RMS) | 0.030 | 0.104 | 0.072 | **0.033** |
| line pattern error (RMSE) | 0.038 | 0.099 | 0.066 | **0.045** |
| zone plate error (RMSE) | 0.047 | 0.112 | 0.080 | **0.053** |
| grey edge stair-steps (px) | 0.037 | 0.143 | 0.089 | **0.062** |
| thin wire stair-steps (px) | 0.013 | 0.046 | 0.023 | **0.024** |
| red stair-steps, orange/black edge (px) | 0.155 | 0.443 | 0.297 | **0.248** |
| blue max error at the orange/black edge | 0.011 | 0.021 | 0.016 | 0.021 |
| noise std R / G / B (×1000) | 5.3 / 1.8 / 4.1 | 5.7 / 1.8 / 4.4 | 4.3 / 1.6 / 3.3 | **4.3 / 1.5 / 3.3** |
| colour bias on flat grey (×1000) | < 0.1 | < 0.1 | < 0.1 | **< 0.1** |

False colour drops by about 55 % against 218 and is now at the level of a true Bayer sensor; noise is unchanged.
One frame: false colour 0.104 → 0.053 (Bayer 0.050). Full output: `tools/x217/t219_results.txt`; picture of
wire / coloured edge / zone plate / lines (Bayer, 218, 219) sent to the owner as `merge219.png`.

`native/test_x217gl.py`: 34 checks PASS (all four CFA orders compile, Bayer programs untouched, C rewrite = Python
reference, a failing rewrite puts the original back).

## 2. Warm shadows in GR1

On the 218 test pair (tele, ISO 1250) the neutral countertop is R 58 / G 57 / B 54 in GR1 against 59 / 59 / 59 in
GR3; the white marble is slightly bluer in GR1. Findings:

- **Not the merge.** The Mesa test above runs the owner's WB gains and black level through the GR1 merge: the colour
  bias on flat grey is below 0.1/1000 on every channel (same as GCam's own Bayer merge).
- **Not a black level.** The same comparison on the earlier pairs (`tools/x217/tintcmp219.py`, 09:48–09:50):
  the two tele pairs show no colour shift; the main pair at **ISO 50** is warmer in GR1 (R−B about +8 to +10 at
  mid-tones, blue −6 → −13 as it gets brighter). A black-level error would be largest in the shadows at
  high ISO and nothing at ISO 50. The pattern is GCam's own white balance landing differently from shot to shot.
- No fixed correction is applied: it would be wrong for half of the shots measured.
- Likely contributor: GCam computes its white balance from the merged image; GR1's false colour (point 1) feeds it
  coloured detail that is not in the scene. 219 removes most of that.
- **Diagnostics for the next test:**
  - The X96_213 TINT line (night shots) now ends with the white point of the bright near-neutral pixels:
    `(B-Y)/Y (R-Y)/Y x1000`. Shoot a GR1 / GR3 pair of the same scene: a GR1 white balance shift shows as a different
    pair of numbers.
  - Every GR1 shot logs `X96_219 GR1 shot iso=… Sabre MTK fix=…` (LMC `lib_merge3_sabre_fix_key`, left as set for
    GR1 since X96_116; GR3 forces it off). If the shift follows the MTK fix setting, that is the next thing to change.

## 3. Per-ISO GR1 sharpness (default since rev 2; off: `x96_gr1_sharpiso219_off.txt`)

Each GR1 shot sets LMC's Sabre Sharp Tuning (all 54 values) from the shot's requested ISO. With
`x96_gr1_sharpiso219_off.txt` GR1 keeps ×1.15 at every ISO (as in 217 / 218).

| requested ISO | factor |
|---|---|
| < 800 | ×1.15 |
| 800 – 1599 | ×1.075 |
| ≥ 1600 | ×1.0 (LMC's own values) |

- Set at the X96_076 per-ISO sharpening site (after the burst is submitted, before GCam processes it), helper
  `sh219`. The open / per-shot ×1.15 write (sq217) still runs first, so at ISO 800 and above the SABRE_SHARP line
  shows up every shot.
- Native `t()` now rescales from the original values when the factor changes while GR1 is on (217 kept the first
  factor). Restore outside GR1 is unchanged and exact.
- `x96_sabresharp217_off.txt` still turns all GR1 sharpening changes off and wins (log: `| GR1 sharpness off`).
- Log: `X96_219 GR1 shot iso=1250 Sabre MTK fix=1 | per-ISO sharpness x1075/1000, values changed: 54`
  (with the off marker: `… | sharpness x1.15 from open (per-ISO off: x96_gr1_sharpiso219_off.txt)`).

## Tests

- `test_219.py` (Dalvik interpreter on `classes5_219.dex`): 115 checks PASS, including `sh219` (7 ISO levels, default on,
  per-ISO off marker, sharpness off marker wins, MTK fix logged, modes 0–2 and 12 MP do nothing, call site) and the 9-value TINT line.
- Native: `test_c217sharp.c` (factor changes 1.15 → 1.0 → 1.075 → 1.15, exact restore, a level at −1 kept),
  `test_c213.c` (white point −203 / 124 for the test wall, expected −204 / 125), `test_c212`, `test_c215`,
  `test_c216`, `test_c217hot` PASS. Lib: 0 imports, 0 relocations, 11 JNI exports.
- `tyck.py`: 197 methods, 0 problems.

## Build

```
python3 patch219.py helper_gen.py        # from the 217 rev 3 helper_gen.py (SHA 032f3049…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_219.dex
cd native && python3 gen_x217_glsl.py && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o ../libx96cfa187.so cfa187.c x217gl.c
python3 sysz_run.py build_x96_219.py rebuilt_174.apk XENIUS_X96_219_UNSIGNED.apk   # with classes_205 / classes4_217 dex
```

| Item | SHA-256 |
|---|---|
| APK rev 2 (293,566,220 B, unsigned) | c703b35c82ef3a750795b990ec77a73dc1d83a0ab416f04b959b7bc4b9dfb7b1 |
| APK rev 1 (293,566,249 B) | b6c65c2a5e1d7177bdd8f1fd71f5b8be024e2c7d420fff2dfdd73827734a9e27 |
| libx96cfa187.so | f6a4dbfbb359aeced735cabfb3481a2bb9d42d95b88780c73157f024fb9a4102 |
| classes5_219.dex rev 2 | aa41f97650d318c5be61d03501e9837ae79c6682e45b4bb16be789ec0bf62429 |
| helper_gen.py (patched, rev 2) | 5406eb1c1e29accf206f534e9b22fb0f3c2d9e4e46a947467e709b16b4d698bf |
| classes4 | unchanged from 217 (d34a34eb…) |

## Credits

Original code. Idea credit for the quad-corrected Sabre pieces: MSL GCam (Cocco-san / Bunsaku) and juhana (who
agreed on 2026-12-05 to the idea being used with credit). No MSL code used. RAW pipeline credit: Ed (RawR).
