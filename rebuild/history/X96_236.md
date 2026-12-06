# X96_236 — GR1 sawtooth: quad-corrected map reads + colour fit only for trusted frames

Base is X96_235 (`../history/X96_235.md`: GCam GL contexts at low GPU priority). Ideas credit MSL (GCam 2.55 / 2.70
notes and behaviour); all code is our own.

## Problem

A user's GR1 shot (manual 1/8 s, wind) and the owner's repeat (08:57:40, manual 1/8 s) show a sawtooth on horizontal
edges: in every 4th output column the edge sits one row off. Measured per 1024-px tile in lit areas (strength of the
4-column pattern in the vertical gradient):

| Shot | Settings | Pattern |
|---|---|---|
| user 08:14:07 GR1 | manual 1/8 s ISO 211, wind | 10–33 % |
| owner 08:57:40 GR1 | manual 1/8 s ISO 306 | 6–14 % |
| owner 08:57:59 GR1 | auto 1/24 s ISO 894 | 2–5 % (as earlier clean GR1 shots) |
| user 08:14:43 ER | manual 1/8 s | ~5 % |

The hook counters were normal in all shots. Long frames (125 ms, 135 ms apart) mean motion and partial rejection.

## Change (native, `x217gl.c` / `x217_merge.glsl`)

When GCam's quad Sabre merge program is rewritten (as since 217), its `main()` also gets four edits:

1. **Half-cell read (marker `x96_gr1halfcell236_off.txt`).** GCam's rejection, flow and kernel-covariance maps are
   built per extracted 2×2 cell. With the quad extraction a cell's true centre is one photosite (half a cell) before its
   nominal centre, in both axes, so the three maps are read at `+0.5 × tex_size.zw`. The merge target itself is
   unchanged.
2. **Colour fit only for trusted frames (marker `x96_gr1fitgate236_off.txt`).** The frame's rejection weight is
   passed to our merge kernel. The 219 green-plane colour fit runs only when GCam trusts the frame
   (weight ≥ 0.95; the reference frame always). A partly rejected frame adds the plain weighted mean at the true
   photosite positions.

Both markers are read at camera open and go to the native lib as mode bits 4 / 8. **GCam compiles its shaders once
per app start, so restart the app after adding or removing a marker.** Log: the hook line shows `mode=`
(1 on, +4 gate off, +8 half-cell off); the GR1 `X96_217 SABRE_QUAD` line ends with
`| X96_236 mainEdits236=15 flags236=0` (15 = all four edits applied).

## Test plan (owner)

Same scene, manual 1/8 s GR1, braced, restart the app between sets:
no marker / `x96_gr1fitgate236_off.txt` only / `x96_gr1halfcell236_off.txt` only. Plus one auto GR1 to check
nothing got worse. The sawtooth is measured per tile on each.

## Build

- `python3 patch236.py` on the X96_235 helper_gen.py (f4e4449f…) → 2dab32fc…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_236.dex`; tyck / refck: 208 methods, 0 problems.
- Native: `cd native && python3 gen_x217_glsl.py && clang …` (command as in 235); no imports.
- Tests: `test_x217gl.py` 39 checks (new: four main() edits for all flag combinations and compile on Mesa, guide
  program untouched, C rewrite = Python reference `tools/x217/rewrite.py`); `test_c235.c`.
- `python3 sysz_run.py build_x96_236.py rebuilt_174.apk XENIUS_X96_236_UNSIGNED.apk`
  → SHA-256 b2c87ee5899c22921c55d05063c1f9e2d9db9defff7e42608401c1a2d7a002dd (unsigned).
