# X96_233 — tele ZSL offset: indoor stays 0

Owner 23:57: "Still -0.2 left" (log 1eeacab6, tele indoors). The room metered 2.3e10–3.6e10 (ns × ISO), inside 232's
indoor → lit-night ramp (2.5e10–4e10), so it got −0.1 … −0.2. Base is X96_232 (`../history/X96_232.md`). Native lib
identical to 219. Only the tele curve (`evt231`) changes; site, markers and the main camera as in 231 / 230.

| Tele viewfinder T (ns × ISO) | Scene | EV offset |
|---|---|---|
| ≤ 2e9 | bright light / daylight | −0.1 |
| 2e9 … 1e10 | | −0.1 → 0 |
| 1e10 … 4e10 | indoor (rooms in the logs 2.3e10 … 3.6e10) | 0 |
| 4e10 … 6e10 | | 0 → −0.3 |
| 6e10 … 2.5e11 | lit outdoor night (23:25 street 7.5e10, 1.6e11) | −0.3 |
| 2.5e11 … 7e11 | darker | −0.3 → 0 |
| ≥ 7e11 | no light | 0 |

Trade-off: on the tele, indoor rooms and the darkest lit streets meter almost the same (streets at 3.9e10–4.2e10 in
the logs), so those streets now get about 0 instead of −0.3. Brightness alone cannot tell them apart. Ramp 0 → −0.3:
1.7 EV per decade × the viewfinder's response (about 0.22 decade per EV) = loop gain 0.37, no flip-flop.

## Tests

- `tyck.py` / `refck.py classes5_233.dex`: 207 methods, 0 problems.
- `test_233.py`: 45 checks — 232's, with the tele indoor points now 0 up to 4e10 (incl. this log's brightest indoor
  reading 3.6e10 and its indoor shot 3.5e10), the new ramp and −0.3 from 6e10.
- test_229 (14), test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200 (12),
  test_201 (21), test_bento191 (31), test_pace199 (11), test_zsl186 (44) pass.

## Build

```
python3 patch230.py helper_gen.py      # from the 225 helper_gen.py (b713f579…) -> 2425177d…
python3 patch231.py helper_gen.py      # -> 96c63366…
python3 patch232.py helper_gen.py      # -> 6d00070d… (needs gen231.py)
python3 patch233.py helper_gen.py      # -> 887f2e10…; vf_gen.py = 229 (965b2886…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_233.dex
python3 sysz_run.py build_x96_233.py rebuilt_174.apk XENIUS_X96_233_UNSIGNED.apk
```

classes5_233.dex cd81b108…, APK e4d99fa57c49aa99ced679b6ce0fc2f6b161f97bb5e34dc6325c342b0061b47d (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
