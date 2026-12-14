# X96_364 — GR1 Sabre sharpness equal on all lenses (x1.05)

Exact parent: **X96_363** (`5f8cc7cd…0b50`, classes5 `962c3cab…`). Only `classes5.dex` changes (`sh219`, `sq217`).

| GR1 Sabre sharpness | ISO < 800 | 800–1599 | ≥ 1600 |
|---|---|---|---|
| before: main | x1.05 | x1.025 | x1.00 |
| before: teles | x1.10 | x1.05 | x1.00 |
| before: UW | x1.00 | x1.00 | x1.00 |
| **364: every lens** | **x1.05** | **x1.025** | **x1.00** |

Why: tele ZSL (17 frames, 1/30 s ISO 97) still had ~3.4x RawR MF11's fine grain in a flat sky; the single-pixel specks
are residual grain made crisp by the x1.10. UW goes from x1.00 to x1.05 (its row / column pattern is handled by 289's
correction; check UW GR1 shots for the stripe).

Code: `sh219` pc 52 (UW → x1.00) and pc 92 (only main steps down) become nop; `sq217` pc 54 (only main x1.05 from open)
nop, pc 76 (UW → x1.00) `goto 80`. Switches: `x96_gr1sharp346_off.txt` = x1.10 / x1.05 / x1.00 on every lens;
`x96_sabresharp217_off.txt` = no boost (x1.00) as before. LMC's XML Sabre values still apply on top.

`python3 build364.py XENIUS_X96_363_UNSIGNED.apk XENIUS_X96_364_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); only sh219, sq217 and the startup marker differ; read.
- classes5 SHA256 `950cfb2b9c9de312a3b3692b3a4dfe092289dba88cf3b8b82944b894280cbeee`
- APK SHA256 `2a4ba64421a2c8b02c40e74965fa0b1622f4546cee7e25d145edb844050d0a7a`
- Sign with `apksigner … --alignment-preserved true`.
