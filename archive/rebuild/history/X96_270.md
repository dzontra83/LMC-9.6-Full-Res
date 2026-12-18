# X96_270 — 50 MP frames get the camera's colour matrix; ER black estimate off

Base: X96_269 (`../history/X96_269.md`).

## Findings (owner's set 2026-12-08 06:49, logged by 269)

- **The 50 MP frame's `COLOR_CORRECTION_TRANSFORM` is the identity.** The 12 MP frame of the same moment carries the
  real camera matrix `[163 -29 -5; -24 147 5; -5 -91 224] / 128`; the gains are equal (R 1.456, B 2.886). Since
  X96_153 the wrapper handed GCam the 50 MP result's transform, i.e. no colour matrix.
- **The black is exactly 64.** The covered-lens GR1 dump at ISO 2399 / 67 ms gives R 64.45, Gr 64.48, Gb 64.48,
  B 64.22 (medians 64). The ER black estimate (X96_052/053) read scene light as black on this set
  (`+1.91 / +2.31 / +2.31 / +0.58 fixed`). It took more green than blue out of the ER shadows, which is why ER's
  shadows looked different from GR's.
- **The vivo stock shot of the lamp is olive-beige too.** In linear light the wall measures R/G 1.42 and B/G 0.51 in
  mid-tones, against GR3 1.46 / 0.58, ER 1.32 / 0.74 and GR1 1.33 / 0.69. The lamp itself is green-yellow; GR1 and
  ER were a little less warm and less red than stock.

## Changes

1. `patch270.py`: the wrapper returns `COLOR_CORRECTION_TRANSFORM` from the original 12 MP frame (the same moment
   and the same AWB). `Download/x96_ccm270_off.txt` brings back the 50 MP frame's own (identity) matrix.
2. `tbin/finish.h` `bl_decide`: the ER black estimate is still measured and logged, but no longer applied
   (`bl … off(270)`). `Download/x96_blfix270_on.txt` brings it back.

Unchanged: 213 shadow fix (`x96_tint213_off.txt`), 268 green-tint removal (opt-in `x96_tint268_on.txt`), and 267.

## Build

```
python3 patch268.py helper_gen.py; python3 patch269.py helper_gen.py   # from the X96_267 helper_gen.py
python3 patch270.py helper_gen.py      # 1d11876b033e -> bef17d8d86ac
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_270.dex    # 37deba19144b
clang … -o libtbin.so tbin/tbin.c      # (as X96_251) 4701b0a1831e
python3 sysz_run.py build_x96_270.py rebuilt_174.apk XENIUS_X96_270_UNSIGNED.apk   # beded0938196…
```
