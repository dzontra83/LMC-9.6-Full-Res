# X96_240 — GR1 diagnosis build (capture what GCam really runs + component switches)

Base is X96_239 (`../history/X96_239.md`). Owner 14:36 A/B (`docs/X96_239_RAW_ANALYSIS.md` §4): GR1's row streaks and
softness come only from our quad rewrite; GR1 with GCam's stock quad shader, GR3 and ER are isotropic. §5: the same
code is isotropic on Mesa with GCam's own GLSL and the real RAW, so the phone's inputs are needed. No change to the
picture with no markers set.

## Change

**Capture (default on; off: `x96_sabrecap240_off.txt`).** At GCam's large draws (hooked since 239) the current program
is classified by its uniforms (extraction / guide / merge). For the latest draw of each kind we keep the viewport,
target FBO, `crop_offset`, the uniforms (`tex_size`, `full_packed_bayer_input_size`, `covariance_parameters1/2`,
`cov_range_*`, `noise_texture_scale_bias`, `frame_border_padded`, `gains`, `black_levels_times_gains`,
`green_clipping_point`, `force_reference_color_rgb`, `frame_info`, `flow_scale_offset`) and the texture behind each
sampler (size, internal format, min / mag filter, sampler object). Every Sabre source GCam compiles is recorded
before our rewrite: kind, `#define` mask, length, FNV-1a hash.
After each GR1 shot: `X96_240 SABRE_CAPTURE flags=… | EXT … | GUIDE … | MERGE …`.
- `#define` mask bits: 1 QUAD_BAYER, 2 COPY_16BIT_EXTRACTED_BAYER_TEX, 4 ZEROCOPY_TEXTURE, 8 PACKED_RAW12,
  16 SQRT_COLOR_SPACE, 32 ANDROID, 64 SABRE_RGB, 128 BAYER_RGGB, 256 BGGR, 512 GRBG, 1024 GBRG, 2048 DEBUG_VERSION,
  4096 REJECTION_ONLY, 8192 COMPUTE_GUIDE_COLOR.

**Markers (GR1; restart the app after changing — shaders compile once per start):**

| Marker | Effect |
|---|---|
| `x96_gr1guide240_off.txt` | GCam's own guide tensor (our merge stays) |
| `x96_gr1merge240_off.txt` | GCam's own merge kernel (our guide stays) |
| `x96_gr1stretch240_off.txt` | no edge-following stretch (`X96_ALONG 1.0`) |
| `x96_gr1fit240_off.txt` | no green / colour plane fit (`X96_GLIN`, `X96_CLIN` 0) |
| `x96_gr1r1240_on.txt` | merge support 3×3 (`X96_R 1`, MSL's default) instead of 5×5 |
| `x96_sabredump240_on.txt` | save GCam's Sabre sources to `Download/x96_sabre240_{extract,guide,merge}.glsl` (once per kind per start; GCam's code — share them only with me, never publish) |
| `x96_sabrecap240_off.txt` | no draw capture |

## Test on the phone

Dark scene (like 14:35), phone resting on something, GR1, one shot each, restart the app between:
1. no marker + `x96_sabredump240_on.txt` (then send the three `.glsl` files and the log),
2. `x96_gr1guide240_off.txt`,
3. `x96_gr1merge240_off.txt`,
4. `x96_gr1stretch240_off.txt`,
5. `x96_gr1fit240_off.txt`,
6. `x96_gr1r1240_on.txt`.
Then `tools/analysis/raw239/streak.py` on the JPEGs and the emulation (`tools/x217sim`) with the captured inputs.

## Build

- `python3 patch240.py` on the X96_239 helper_gen.py (f07c5852…) → c687aee22f94…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_240.dex`; tyck / refck 208 methods, 0 problems;
  `test_237.py` 56 checks; `test_240.py` 15 checks (marker → modes, capture line). `test_239.py` is superseded
  (it asserts 239's w modes).
- Native: as 239 → `libx96cfa187.so` SHA-256 starts `20d29ca2`, no imports. `test_c240.c` 11 checks (formatting,
  source records, capture with a fake GL, active-texture restore); `test_c239.c`, `test_c235.c` pass;
  `test_x217gl.py` 39 and `test_x240gl.py` 22 checks on Mesa with GCam's GLSL (every switch compiles, expected
  defines / rewritten parts).
- `python3 sysz_run.py build_x96_240.py rebuilt_174.apk XENIUS_X96_240_UNSIGNED.apk`
  → SHA-256 89016ab43b0951cd3072080d18180ad4b51a9175f045295821264e061bfa30ad (unsigned).
