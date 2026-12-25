# X96_462 — 14 mm: −0.5 EV indoors, 0 in daylight (50 MP and DCG)

Parent **X96_461**. Owner: "-0.5 use only indoor". Goes with `Test_10_for_462.xml` (14 mm EV patch removed).

## Evidence (owner, X96_461 + `Test_9_uw_minus05.xml`, 2026-12-24 11:36, overcast, 14 mm 50 MP)
| Photo | GCam lux | Ideal → final TET | Median / 99 % / clipped |
|---|---|---|---|
| 11:36:04 | 14 376 | 1.79 → 1.29 ms | 77 / 198 / 0 % |
| 11:36:15 | 16 523 | 1.73 → 1.24 ms | 96 / 173 / 0 % |

The fixed ×0.72 of the XML (HEX slots 4 + 5) made them darker than GCam wanted with highlights to spare: simulated at 0 EV, 0.07 % and 0 % clip.
Indoors (2026-12-23, viewfinder T 4.6e10–8.1e10) the owner wants the −0.5.

## Change (classes5, `acquire.apply`, AeShotParams.g(F) site)
T = viewfinder exposure time (ns) × ISO, in DCG ÷ 8 (the driver's DCG ISO is 8× too high):

| T | About | 14 mm EV |
|---|---|---|
| ≤ 1e9 | daylight, over 2000 lux | 0 |
| 1.5e9 / 2e9 | | −0.22 / −0.38 |
| ≥ 2.5e9 | under 800 lux: rooms, dusk, night | −0.5 (no return to 0 in the dark, unlike the 35 mm) |

- The curve is `ev230` × 5/3 with T capped at 1e11. It works in 50 MP, DCG, 12 MP and HDR+ Enhanced, as the XML patch did. The slider adds on top.
- 35 mm (−0.3), 85 mm, 200 mm and front unchanged. The 35 mm DCG keeps its fixed −0.3 of the XML.
- No offset with a manual shutter, before the first viewfinder reading, or with `x96_uwev462_off.txt`. `x96_day425_off.txt` gives −0.33 in daylight.
- Log: `X96_230/231/462 EV offset (main 3 / UW 4 / tele 5) x100=… viewfinder TET=… (DCG already ÷ 8)`.
- **The XML must have `0008281E` at slot 5 (`04E15160`) of the 14 mm in both profiles**, otherwise it is darkened twice.
- In DCG, 429 can lower the viewfinder exposure (up to −2 EV) when a bright window clips; a bright room may then count as daylight. Not seen in the logs.

```sh
python3 build462.py XENIUS_X96_461_UNSIGNED.apk XENIUS_X96_462_UNSIGNED.apk
unzip -p XENIUS_X96_462_UNSIGNED.apk classes5.dex > c5.dex && python3 verify462.py c5.dex c5_461.dex
```
Reproducible. Only `apply` and the marker text in `run` change; only classes5.dex differs. `verify462.py`: owner's readings, 12 light levels in both
modes, slider, HDR+E, markers, missing readings; 224 cases of the other lenses equal the parent. outsck / dexlayck / refck 0, tyck = 455's
3 old notes. Not run on the phone yet.
