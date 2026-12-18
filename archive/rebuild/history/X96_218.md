# X96_218 — 217 + GR1 merge with wider quad support and an edge-following kernel

Owner (10:58), with a GR3/GR1 crop of a railing at 1200 %: "it's still choppy at max crop". The GR1 diagonals
step in ~2 px stairs where GR3 is smooth. Owner (11:21): "Do it" (build our own version of the two missing pieces).

Only the native lib changes. classes.dex, classes4.dex and classes5.dex are byte-identical to 217 rev 3,
so ER, SR and GR3 are unchanged.

## Why GR1 was choppy

On a quad sensor each colour arrives in 2×2 clumps. The 217 merge put every photosite at its true quad position,
but it only looked at a 3×3 physical window around each output pixel. In that window red, blue and green are often
all on one side, so the rebuilt edge follows the clump grid and a diagonal turns into 2 px steps. GR3 avoids this
because vivo's remosaic delivers normal Bayer before GCam sees the frame.

## Change (`native/x217_merge.glsl`, GR1 Sabre merge only)

1. **Wider support:** the merge kernel runs over the physical 5×5 around the target (`X96_R 2`), so every colour
   has samples on both sides.
2. **Edge-following kernel:** the guide's kernel (inverse covariance) is split into its across-edge and along-edge
   axes. The along-edge precision is scaled by 0.5 (`X96_ALONG`, ~1.4× longer kernel along the edge); across-edge is
   kept (`X96_ACROSS 1.0`), so edges are not softened. The stretch is scaled by the local anisotropy, so flat or
   isotropic areas keep GCam's own kernel.

Everything else in the 217 rewrite is the same: hook, guide, fallback to GCam's kernel if a colour has no support,
original source put back if the rewrite fails to compile.

Cost: 25 texel fetches per output pixel per frame instead of 9 in the GR1 merge. GR1 processing will take a little
longer.

## Test (Mesa llvmpipe, GCam's own Sabre merge GLSL, `tools/x217/t_edge218.py`)

Slanted edge and 1.6 px dark wire at slope 0.37, merged from 1 frame and from 4 frames with sub-pixel motion,
kernel aligned to the edge (as GCam's guide gives it). "Jag" = RMS of the edge/wire position around a straight
line, in pixels; `bayer-ref` is a true Bayer sensor with GCam's unmodified merge.

| frames | | bayer-ref | quad 217 | quad 218 |
|---|---|---|---|---|
| 1 | edge jag | 0.065 | 0.258 | 0.184 |
| 1 | wire jag | 0.052 | 0.081 | 0.064 |
| 4 | edge jag | 0.037 | 0.143 | 0.088 |
| 4 | wire jag | 0.051 | 0.074 | 0.058 |
| 4 | edge 10–90 % width | 1.4 px | 1.4 px | 1.4 px |
| 4 | line-pattern RMSE | 0.0315 | 0.0483 | 0.0402 |

Stair-stepping drops by ~30–40 % on edges and the wire is close to a true Bayer sensor, with no loss of edge
sharpness. With an isotropic kernel (no edge found) a zone plate is ~10 % softer than 217; that is the cost of the
wider window in flat-direction areas. `native/test_x217gl.py`: 34 checks PASS (all four CFA orders compile, Bayer
programs untouched, C rewrite == Python reference, compile failure puts the original back).

The test needs GCam's extracted GLSL blocks (not committed) plus `x218_merge.glsl` (= `native/x217_merge.glsl`)
and the 217 merge as `x217_merge_217.glsl` in the working directory.

## Build

```
cd native && python3 gen_x217_glsl.py && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o ../libx96cfa187.so cfa187.c x217gl.c
python3 sysz_run.py build_x96_218.py rebuilt_174.apk XENIUS_X96_218_UNSIGNED.apk   # with 217's classes*_217.dex
```

| Item | SHA-256 |
|---|---|
| APK (293,563,469 B, unsigned) | 075736eaca7e850603b8a2adfe5165df7d3f504cfbbe589a194d59c10ff897d7 |
| libx96cfa187.so | 51b182198dd9da89ad514d62119c2077a412d13eac1e9703ef64fc4f17083da8 |
| classes5 / classes4 | unchanged from 217 rev 3 (1e6a78f1…, d34a34eb…) |

## Credits

Original code. Idea credit: MSL GCam (Cocco-san / Bunsaku) and juhana, whose quad-corrected Sabre lists green-guide,
edge-kernel and sampling-support pieces; juhana agreed (2026-12-05) to the idea being used with credit. No MSL code
was used. RAW pipeline credit: Ed (RawR).
