# X96_276 — highlight colour rebuild (opt-in)

Base: X96_275 (`../history/X96_275.md`).

## Why (owner 11:02–13:43)

The aim is to match Ray on lamps. In the 11:22 RAW dump (main, 50 MP quad):

- The filament core is clipped in all four CFA cells (260 4x4 blocks), and about 270 more blocks are partly clipped.
- The glow around it is a clean warm colour: cells about 620 / 700 / 710 / 243 raw.
- GCam renders the clipped core, and about twice its area, white. Ray paints it gold.

## Change

- **`tbin/hl276.h`, `N.hl`:**
  1. Finds the clipped 4x4 blocks: any pixel ≥ 1000, white 1023, black 64.
  2. Takes the colour ratio of the unclipped bright blocks around them (max cell > 30 % of range, within 24 blocks)
     and carries it into the clipped area block by block.
  3. Rebuilds each clipped block: clipped cells get that ratio; unclipped cells keep their value or scale with the
     block. The block stays below 94 % of white, so GCam sees a bright gold block instead of a clipped one.
  - Blocks that aren't clipped are untouched.
  - An area bigger than 640×640 blocks (a blown sky) is skipped.
  - Work buffers are static (about 7 MB) and guarded by a lock.
- **Helper `hl276`:**
  - Runs on GR frames (GR3 / GR1) and on ER's quad input, after the hot-pixel pass. Normal shots without the switch
    don't run it.
  - Switch: Download/`x96_hl276_on.txt` or "Highlight colour rebuild (276)" in the app's Experimental list.
  - Log: `X96_276 highlight rebuild blocks=N`.
- **Host test** (`native/test_hl276.c` on the dump): 548 blocks rebuilt. In the core, B/G went from 0.75 to 0.31 and
  R/G from 0.98 to 0.87; the surrounding glow has B/G 0.28.

## Limits

- Clipped detail is gone. The filament's shape inside the core can't come back, only its colour.
- GCam's merge and tone curve still decide how bright the core ends up.
- With Bento, the short frame isn't clipped, so it isn't touched.

## Build

```
python3 patch276.py helper_gen.py      # 64a32decee56 -> 0e30959886bf
clang … -o libtbin.so tbin/tbin.c      # ea5592bf4bbe
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_276.dex    # 9c5e5016c763
python3 sysz_run.py build_x96_276.py rebuilt_174.apk XENIUS_X96_276_UNSIGNED.apk   # 460d7f54c292…
```
