# X96_458 — X300 Ultra: 200 mm night shutter back to 1/15 s, 456 / 457 noise scaling dropped

> Its 200 mm shutter cap never runs on the phone (X96ID is 5 on the 200 mm). Fixed in [X96_459](../X96_459/READMEX96_459.md).

Parent **X96_455** (not 457). Use it with an XML where the 85 mm noise model **ISO max is 0**
(`pref_nm_iso_max_value_3`). On 457 that XML value would scale the 85 mm noise twice (S × 4, O × 16 at ISO 3200).

## Why 456 / 457 is dropped
They blamed a frozen vivo noise profile. LMC's code (classes4 `NoiseMODELer.getISONoiseModel` / `BuildNoisePairs`) does
not use vivo's profile with noise model 119: it computes S / O from its own table at
`eff ISO = 50 + (min(frame ISO, pref_nm_iso_max_value) − 50) × pref_nm_coeff`. `X96_266` logs that result, not vivo's.
Only the 85 mm had a limit (800). Computed from table 119 with the owner's XML (coefficient 0.5 / DCG 0.01):

| | Computed S / O | Logged |
|---|---|---|
| Main 50 MP, ISO 1600 | 5.80e-3 / 4.36e-5 | 5.8e-3 / 4.4e-5 |
| 85 mm 50 MP, ISO ≥ 800 (limit 800) | 2.94e-3 / 1.34e-5 | 2.9e-3 / 1.3e-5 |
| 85 mm 50 MP, ISO 3200, limit 0 | 1.15e-2 / 1.70e-4 | (457 gave 1.18e-2 / 2.15e-4) |
| **200 mm 50 MP, ISO 3200 with 457** | **4.60e-2 / 2.72e-3** | 4× / 16× the unlimited model |
| Main DCG, ISO 3200 | 4.87e-4 | 4.87e-4 |
| 85 mm DCG, ISO ≥ 800 | 3.16e-4 | 3.157e-4 |

## Change (`balET254` / `balISO254`, pc 41)
452 allowed 1/8 s on the 85 mm and the 200 mm; only an 85 mm scene justified it. Now X96ID 9 (200 mm) is capped at
1/15 s again, the 85 mm keeps 1/8 s. Off: `x96_tc458_off.txt`. `x96_tele452_off.txt` still puts both at 1/15 s.
`x96_telenoise456_off.txt` does nothing in 458.

Open: 455's DCG black offsets were measured at one ISO per lens (tele 6400, main 3200); dark frames at ISO 400 / 1600 and
of UW / 200 mm are still needed.

```sh
python3 build458.py XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_458_UNSIGNED.apk
unzip -p XENIUS_X96_458_UNSIGNED.apk classes5.dex > c5.dex && python3 verify458.py c5.dex
```
Reproducible; only `balET254`, `balISO254` and the version string in `run` differ. outsck / dexlayck / refck 0 problems, tyck = 455's
3 old crg212 notes. `verify458.py`: 15 cases + HDR+e pass. Not run on the phone yet.
