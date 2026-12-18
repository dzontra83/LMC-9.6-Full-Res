# X96_241 — GR1 uses GCam's own guide (fixes GR1 row streaks and softness)

Base is X96_240 (`../history/X96_240.md`, diagnosis build). Owner marker set 15:42–15:47 (log `ea15f0e2`, 7 GR1 shots,
dim indoor 23 ms ISO ~230; `docs/X96_239_RAW_ANALYSIS.md` §6):

| GR1 variant | streak index | look |
|---|---|---|
| 240 default (our guide + our merge) | 1.67 / 1.69 | soft, smeared along rows |
| **our guide off (GCam guide + our merge)** | **1.00** | **sharp lace, even grain** |
| our merge off (our guide + GCam merge) | 1.55 | soft |
| edge stretch off | 1.62 | |
| plane fit off | 2.01 | |
| 3×3 merge | 1.15 | between |

## Change (helper only; native lib = 240)

- GR1 now runs GCam's own Sabre guide tensor with our quad merge (s mode bit 16 by default).
- `x96_gr1guide241_on.txt` brings our quad plane-fit guide back (tests only; restart the app).
- All other 240 markers and the `X96_240 SABRE_CAPTURE` line are unchanged. `x96_gr1guide240_off.txt` no longer
  does anything.

Why our guide fails on the phone only: with the phone's exact shader blocks (incl. `SQRT_COLOR_SPACE`) and captured
uniforms (`covariance_parameters1.z = −31` → GCam never uses its round kernel; every kernel follows the guide), our
guide is isotropic on Mesa. It is the only Sabre shader with dynamically indexed local arrays (`P[8]`, `Z[8]`); a Mali
compiler fault there is the leading suspect. An array-free rewrite can be tested later behind the `_on` marker.

## Build

- `python3 patch241.py` on the X96_240 helper_gen.py (c687aee2…) → be894a5e1cb1…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_241.dex`; tyck / refck 208 methods, 0 problems;
  `test_237.py` 56, `test_241.py` 15 checks (`test_240.py` kept for 240).
- Native lib unchanged from 240 (`20d29ca2…`).
- `python3 sysz_run.py build_x96_241.py rebuilt_174.apk XENIUS_X96_241_UNSIGNED.apk`
  → SHA-256 77f4eb2ae63b6de97a5ee9c7274a845fb12ab88bb39a51fdc1c2cfbc6d575a4e (unsigned).
