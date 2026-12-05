# X96_231 — tele ZSL: darker by scene light too

Owner (23:29 tele GR1 pair at EV 0 / −0.33, lit street): "-0.3 in lit night scenes, maybe, -0.2 in indoor light, and
-0.1 in daylight". Base is X96_230 (`../history/X96_230.md`: the same for the main camera). Native lib identical to 219.

## Change (helper_gen.py, the AeShotParams.g(F) site in `apply`)

Same mechanism as 230: GCam's own slider value gets an offset from the viewfinder meter T = exposure time (ns) × ISO,
50 MP mode, ZSL only, so viewfinder and shot follow it and the slider still adds on top. Now for the tele (camera 5)
too. The tele lets in less light than the main camera, so its points come from the tele meters in the logs:

| Tele viewfinder T (ns × ISO) | Scene | EV offset |
|---|---|---|
| ≤ 2e9 | daylight / overcast | −0.1 |
| 2e9 … 1e10 | | −0.1 → −0.2 |
| 1e10 … 2.5e10 | indoor (lamp-lit plant 18:35: 2.3e10) | −0.2 |
| 2.5e10 … 4e10 | | −0.2 → −0.3 |
| 4e10 … 2.5e11 | lit night (streets 3.9e10 … 1.6e11; 23:25 pair 7.5e10) | −0.3 |
| 2.5e11 … 7e11 | darker | −0.3 → 0 |
| ≥ 7e11 | no light (dark room 1.0e12) | 0, as before |

Main camera: unchanged from 230 (−0.2 daylight, −0.7 lit night, 0 no light). Both curves now come from one generator
(piecewise linear in log10 T, clamped). UW, teleconverter (9), front and HDR+e unchanged. Log:
`X96_230/231 ZSL EV offset (main 3 / tele 5) x100=…` when the offset changes. Off: `x96_teleev231_off.txt` (tele),
`x96_mainev230_off.txt` (main).

## Tests

- `tyck.py` / `refck.py classes5_231.dex`: 207 methods, 0 problems.
- `test_231.py`: 39 checks — all of 230's (main curve and site), the tele curve at every point and in each ramp plus
  continuity, and the site on the tele: indoor −0.2 and logged, lit night −0.3, daylight −0.1, no light 0, each
  marker only turns off its own camera, teleconverter unchanged.
- test_229 (14), test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200 (12),
  test_201 (21), test_bento191 (31), test_pace199 (11), test_zsl186 (44) pass.

## Build

```
python3 patch230.py helper_gen.py      # from the 225 helper_gen.py (b713f579…) -> 2425177d…
python3 patch231.py helper_gen.py      # -> 96c63366…; vf_gen.py = 229 (965b2886…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_231.dex
python3 sysz_run.py build_x96_231.py rebuilt_174.apk XENIUS_X96_231_UNSIGNED.apk
```

classes5_231.dex 30b14af8…, APK 8d395537a84959b2a262654346f8165e6c088d985eb0ece9a5f70695f802d8f4 (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
