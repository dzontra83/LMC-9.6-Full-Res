# X96_277 — Experimental list trimmed to two switches

Base: X96_276 (`../history/X96_276.md`, highlight colour rebuild, opt-in).

## Change (owner 14:06, screenshot of the list)

- The app's Experimental list now holds only:
  - Auto white balance in dark scenes (250): `x96_wb250_auto.txt`;
  - RAW dump to Download (214): `x96_rawdump214_on.txt`.
- The other switches left the list. Their Download txt files still turn them on:

  | Switch | File |
  |---|---|
  | White balance shift 0.7 / 1.0 | `x96_wb247_on.txt` / `x96_wb247_strong.txt` |
  | Shadow tint fix | `x96_tint213_on.txt` |
  | Neutral dark whites | `x96_neutral244_on.txt` |
  | Green tint fix | `x96_tint268_on.txt` |
  | Highlight colour rebuild | `x96_hl276_on.txt` |

- Ticks made in 275/276 for removed switches are ignored. `marker153` reads the app pref only for the two listed
  switches.

## Build

```
python3 patch277.py helper_gen.py      # 0e30959886bf -> da7a81ba4a7d
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_277.dex    # 8e92469bf4d6
python3 sysz_run.py build_x96_277.py rebuilt_174.apk XENIUS_X96_277_UNSIGNED.apk   # c0171dfd8229…
```
