# X96_232 — tele ZSL offset: −0.1 bright light, 0 indoor, −0.3 lit outdoor night

Owner 23:51: "Clear the -0.2 indoor, reset to 0....., just -0.3 on outdoor light, and -0.1 in bright light".
Base is X96_231 (`../history/X96_231.md`: tele ZSL EV offset; 230 main camera). Native lib identical to 219.
Only the tele curve (`evt231`) changes; site, markers and the main camera stay as in 231 / 230.

| Tele viewfinder T (ns × ISO) | Scene | EV offset |
|---|---|---|
| ≤ 2e9 | bright light / daylight | −0.1 |
| 2e9 … 1e10 | | −0.1 → 0 |
| 1e10 … 2.5e10 | indoor (lamp-lit plant 18:35: 2.3e10) | 0 |
| 2.5e10 … 4e10 | | 0 → −0.3 |
| 4e10 … 2.5e11 | lit outdoor night (streets 3.9e10 … 1.6e11; 23:25 pair 7.5e10) | −0.3 |
| 2.5e11 … 7e11 | darker | −0.3 → 0 |
| ≥ 7e11 | no light (dark room 1.0e12) | 0 |

The indoor → lit-night ramp is short (0.2 decade), because the indoor and lit-street meters sit close together. It
is still stable: 1.47 EV per decade × the viewfinder's response to the offset (about 0.22 decade per EV, from the
slider test) = loop gain 0.32. An indoor room brighter than about 2.5e10 can still get part of the −0.3.

`patch232.py` regenerates the tele curve with `gen231.py` (the generator from `patch231.py`).

## Tests

- `tyck.py` / `refck.py classes5_232.dex`: 207 methods, 0 problems.
- `test_232.py`: 40 checks — the main curve and site (230), the new tele curve at every point and in each ramp,
  continuity, and the site on the tele: indoor 0, lit night −0.3 and logged, daylight −0.1, no light 0, markers.
- test_229 (14), test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200 (12),
  test_201 (21), test_bento191 (31), test_pace199 (11), test_zsl186 (44) pass.

## Build

```
python3 patch230.py helper_gen.py      # from the 225 helper_gen.py (b713f579…) -> 2425177d…
python3 patch231.py helper_gen.py      # -> 96c63366…
python3 patch232.py helper_gen.py      # -> 6d00070d…; vf_gen.py = 229 (965b2886…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_232.dex
python3 sysz_run.py build_x96_232.py rebuilt_174.apk XENIUS_X96_232_UNSIGNED.apk
```

classes5_232.dex e6421ecd…, APK 4122408ae726ecb44f278432c1685fcd3b8736971a0f4971c9ebe0d311f84e85 (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
