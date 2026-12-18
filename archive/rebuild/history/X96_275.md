# X96_275 — colour corrections off by default + Experimental switches in the app

Base: X96_274 (`../history/X96_274.md`).

## Why (owner 12:45–12:51)

- An ER portrait in front of an orange-beige curtain came out grey. Its whole-image average was 75 / 75 / 74; GR3 of
  the same scene was 77 / 66 / 57.
- 250's automatic local white balance (dark, no light source) took the curtain and the skin for a colour cast.
- Owner: "Let's all be off as default", plus switches in the app instead of txt files.

## Defaults now

| Switch | Default | On with |
|---|---|---|
| 250 automatic white balance in dark scenes | **off** (was on) | `x96_wb250_auto.txt` / app |
| 247 white balance shift 0.7 / 1.0 | off | `x96_wb247_on.txt` / `x96_wb247_strong.txt` / app |
| 213 shadow tint fix | **off** (was on) | `x96_tint213_on.txt` / app |
| 244 neutral dark whites | off | `x96_neutral244_on.txt` / app |
| 268 green tint fix | off | `x96_tint268_on.txt` / app |
| 214 RAW dump | off | `x96_rawdump214_on.txt` / app |

Still on:

- **270: colour matrix from the 12 MP frame.** Off with `x96_ccm270_off.txt`.
- **271: black level 64.** Off with `x96_black271_off.txt`.

These two correct wrong metadata rather than shift colours. 270's black-level decision stays off (native,
`x96_blfix270_on.txt`).

`x96_tint213_off.txt` and `x96_wb247_off.txt` no longer do anything.

## In the app

- The panel's 50 MP mode dialog (ER / SR / GR3 / GR1, Log button) has a new **Experimental** button.
- It opens a checklist of the switches above. Each tick:
  - stores the LMC pref `x96x_<file name>`;
  - updates the cached switch state;
  - logs `X96_275 experimental switch <name> = 1/0`.
- A switch counts as on when its txt file is in Download **or** its box is ticked. Unticking can't override a txt file
  that is still there.
- A change applies from the next shot, with no restart.

## Build

```
python3 patch275.py helper_gen.py      # 9a5e9f232969 -> 64a32decee56
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_275.dex    # b84eabe3f24d
python3 sysz_run.py build_x96_275.py rebuilt_174.apk XENIUS_X96_275_UNSIGNED.apk   # c580d559868f…
```

Not device-tested: the checklist dialog and LMC `MenuValue` on a missing pref, which should read as 0 or throw;
either way the switch counts as off.
