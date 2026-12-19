# X96_425 — main ZSL daylight EV offset 0 (was −0.2), night levels unchanged

Parent: X96_424 unsigned APK `8d7bf6bd…` (classes5 `aeeb7cd8…`). Output: APK `77677671…`, classes5 `45764d7c…`
(full hashes in `SHA256SUMS.txt`). Only `classes5.dex` changes: `Lacquire;->ev230` (the 230 / 234 main ZSL EV curve) and
the two Experimental menu handlers.

```sh
python3 build425.py XENIUS_X96_424_UNSIGNED.apk XENIUS_X96_425_UNSIGNED.apk
unzip -p XENIUS_X96_425_UNSIGNED.apk classes5.dex > c5.dex && python3 verify425.py c5.dex 424_classes5.dex
```

## Why

A/B on 2026-12-19, same overcast scene 29 s apart, main GR1: 230 off (0 EV) vs on (−0.17 EV): median 79 vs 72,
near-black 7.7 % vs 9.2 %, brightest 1 % 222 vs 212, nothing clipped in either. The −0.2 only darkened shadows and
midtones.

## What (viewfinder ET × ISO → EV)

| Viewfinder ET×ISO | 424 | 425 |
|---|---|---|
| ≤ 1e9 (daylight) | −0.2 | **0** |
| 1.5e9 / 2e9 (ramp) | −0.24 / −0.28 | −0.13 / −0.23 |
| 2.5e9 … 1e11 (indoor, dusk, lit night) | −0.3 | −0.3 |
| 2e11 → ≥ 3.5e11 (dark) | −0.16 → 0 | same |

Two blocks inserted in `ev230` (before the −0.2 return and the first ramp); with `x96_day425_off.txt` set the old code
runs. `x96_mainev230_off.txt` still turns the whole curve off. Tele (231), HDR+e, manual EV: unchanged.

## Off switch

Experimental menu, 6th checkbox **"Daylight ZSL -0.2 EV back (425 off)"** (checked = old −0.2; marker
`x96_day425_off.txt`, an empty Download file works too). The 424 switch stays 5th.

## Host checks (2026-12-19)

Reproducible. Every other method identical to 424. tyck / outsck / dexlayck / refck: 0 problems (249 methods).
`verify425.py` interprets `ev230` over 13 light levels on 425, 425 with the off switch, and 424: off = 424 everywhere,
daylight 0, night identical; and checks the 6-item menu.

## Test on the phone

Daylight main shot: EXIF has no EV bias (0.0), no `X96_230 … x100=-20` line. Dusk / indoor: still −0.3. Watch sunny
high-contrast scenes for clipped highlights.
