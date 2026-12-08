# X96_269 — colour diagnosis: colour matrices logged, green-tint removal opt-in

Base: X96_267 (`../history/X96_267.md`); 268 was never released (`../history/X96_268.md`).

## What the owner's diagnostic set showed (2026-12-08 06:39)

The set was GR3, GR1, ER and GR1, with RAW dumps, and with 247 (dark white balance) and 242 (GPU night NR) off.

- **The RAW data is warm, not green.** With the camera's own WB gains (R ×1.45, B ×2.88), the scene is R/G 1.09–1.16
  and B/G 0.82–0.86 in shadows, mid-tones and highlights alike, in all four dumps.
- **The JPEGs are off the warm-light colour line.** In linear light they keep more warmth (B/G 0.45–0.70) but only
  R/G 1.2–1.4. Light that warm should be about R/G 1.4–1.6, so red is about 10–15 % short, which reads as olive or
  green-yellow. This is the same in GR1, GR3 and ER in mid-tones, so the stage is GCam's colour processing (white
  balance and/or colour matrix), not the quad or remosaic path.
- **Deep shadows differ by mode** (ER redder, GR greener). The ER black estimate said `kept` here: the darkest tiles
  held scene light, so they aren't a black measurement. The true per-channel black still needs a covered-lens dump.
- The 213 shadow tint fix only removes magenta drift. Here it moved shadows by about 1 level (`X96_213 TINT … -17
  20`). `x96_tint213_off.txt` turns it off.

## Changes

1. `patch269.py`: the `X96_153 JOIN` line also logs:
   - the 50 MP frame's `COLOR_CORRECTION_TRANSFORM`;
   - the original 12 MP frame's `origCOLOR_CORRECTION_GAINS` and `origCOLOR_CORRECTION_TRANSFORM`.

   These are the white balance and colour matrix GCam's frame metadata receives. With them, the RAW dumps can be
   rendered offline exactly as GCam is told, to see whether the colour matrix produces the green.
2. 268's green-tint removal (`tbin/tint268.h`) is included but **opt-in**: `x96_tint268_on.txt`. It measures
   near-neutral areas, removes only the green part (warmth kept), and fades in shadows and highlights. Log:
   `X96_123 … | X96_268 tint x1000=` (0 = not applied).

## Build

```
python3 patch268.py helper_gen.py      # X96_267 helper_gen.py (886f934d8f82) -> f5e62599c709
python3 patch269.py helper_gen.py      # -> 1d11876b033e
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_269.dex    # fa4db09bcbfe
clang … -o libtbin.so tbin/tbin.c      # (as X96_251) 9154363ff166
python3 sysz_run.py build_x96_269.py rebuilt_174.apk XENIUS_X96_269_UNSIGNED.apk   # 1fc6e05b578f…
```
