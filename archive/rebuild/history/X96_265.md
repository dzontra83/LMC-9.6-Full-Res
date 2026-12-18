# X96_265 — fix: 264 failed verification at start

Base: X96_264 (`../history/X96_264.md`). Owner 19:21: crash report `VerifyError: Verifier rejected class acquire:
void acquire.probe161(): bad exception entry: startAddr=0 endAddr=0`.

## Cause

264 retired the clamp-probe marker and emptied `probe161`, but kept its try range, which was then 0 instructions
long. ART rejects the whole helper class for that, so nothing of ours loaded and the app crashed at start.
`tyck.py` / `refck.py` check registers and references, not try ranges.

## Change (`patch265.py`)

- `probe161` is a bare `return-void` without a try.
- `test_265.py`: every try range in the helper DEX is non-empty and inside its method, every handler address inside
  the method (fails on the 264 DEX, passes on 265); then runs `test_264.py`. The build script now runs it next to
  `tyck.py` / `refck.py`, so a DEX with a broken try range is refused.

Everything else is 264 (spare frames released early, obsolete code and markers removed).

## Build

```
python3 patch265.py helper_gen.py      # expects the X96_264 helper_gen.py (a0f6f53cfb79) -> fb34c86009f3
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_265.dex    # 3eee2decf864
python3 sysz_run.py build_x96_265.py rebuilt_174.apk XENIUS_X96_265_UNSIGNED.apk
```
