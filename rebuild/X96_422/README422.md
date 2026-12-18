# X96_422 — DCG ISO rules from the measured sensor gains

Parent: X96_421b unsigned APK `c356c209…` (classes5 `3399aece…`). Output: APK `a0d7ec61…`, classes5 `380ec9ae…`
(full hashes in `SHA256SUMS.txt`). Only `classes5.dex` changes, one method: `LX96V;->pv` (the DCG still-request rewrite).

```sh
python3 build422.py XENIUS_X96_421b_UNSIGNED.apk XENIUS_X96_422_UNSIGNED.apk
unzip -p XENIUS_X96_422_UNSIGNED.apk classes5.dex > c5.dex && python3 verify422.py c5.dex
```

## Why (docs/X96_DCG_FINDINGS.md, root traces 2026-12-18)

| Lens | DCG? | Driver ISO vs request | High-gain top |
|---|---|---|---|
| Main | yes, ratio 8 | ×8 | 64× = driver ISO 3200 (request 400) |
| Tele | yes, ratio 8 up to 64× | ×8 | 128× = driver ISO 6400 (request 800) |
| UW | yes, ratio 8 | ×8 | 128× = driver ISO 6400 (request 800) |
| 200 mm | **no, single gain** | **×1** | 128× |

Up to 421b every DCG HDR+e still used request = plan ÷ 8 (335) with a driver-ISO top of 3200 (337) for all lenses:
the 200 mm came out 3 stops dark (plan 400 → driver 50, night plan 5100 → 400), and tele / UW were held 1 stop
below their analog top at night.

## What

| Change | Where | Off switch |
|---|---|---|
| 200 mm (camera 9): request = plan ISO, no ÷8, no floor / top; log `X96_422 200 mm DCG: single gain…` | `pv` @624 | `x96_dcg200_422_off.txt` |
| DCG top: tele (5) and UW (4) driver ISO 6400 (request 800); main stays 3200; log `X96_422 DCG top…` | `pv` @648 / @650 | `x96_dcgtop422_off.txt` |

Unchanged: the ÷8 rule and the 400 floor on main / tele / UW, 374 stretch (opt-in, still computes with 3200), ZSL,
the 50 MP paths. The existing 336 log line still prints `-> 3200`; the `X96_422` line after it gives the real top.

## Host checks (2026-12-18)

Reproducible (two runs, identical APK). Every other method identical to 421b. tyck / outsck / dexlayck / refck:
0 problems (249 methods). `verify422.py` interprets the patched block for 12 cases (main / tele / UW / 200 mm, low,
mid, top, both off switches): all pass.

## Test on the phone

12 MP DCG HDR+e, dark scene: 200 mm (`X96_162 refISO` should now equal the plan, JPEG no longer 3 stops dark), tele and
UW (`HDRE_ISO … -> 800`, refISO 6400), main unchanged (`-> 400`, refISO 3200).
