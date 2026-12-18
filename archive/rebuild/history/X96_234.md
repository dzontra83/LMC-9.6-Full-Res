# X96_234 — main camera ZSL offset: −0.5 indoor

Owner 00:08, main GR1 00:05:27 in a lamp-lit living room: "This picture has to be -0.5". It had 230's lit-night −0.7
(EXIF −0.67). Base is X96_233 (`../history/X96_233.md`: tele indoor 0). Native lib identical to 219. Only the main
curve (`ev230`) changes; tele, site and markers as in 233 / 231.

The shot ran 13.6 ms × ISO 264 = 3.6e9; the viewfinder meter runs about 1.5–2× the ZSL plan (slider test: plan 1.1e10,
viewfinder 2.0e10), so the room metered about 5e9–7e9. The LMC log sent with it (merge.txt) has no X96 lines.

| Main viewfinder T (ns × ISO) | Scene | EV offset |
|---|---|---|
| ≤ 1e9 | daylight | −0.2 |
| 1e9 … 2.5e9 | | −0.2 → −0.5 |
| 2.5e9 … 9e9 | indoor (this room ~5e9–7e9) | −0.5 |
| 9e9 … 1.2e10 | | −0.5 → −0.7 |
| 1.2e10 … 1.2e11 | lit outdoor night (slider test 1.3e10–2.0e10, lit street 9.8e10) | −0.7 |
| 1.2e11 … 3.5e11 | darker | −0.7 → 0 |
| ≥ 3.5e11 | no light | 0 |

Steepest ramp 1.6 EV per decade × the viewfinder's response (about 0.22 decade per EV) = loop gain 0.35, no flip-flop.
Rooms brighter than about 9e9 move toward −0.7; GCam stores the offset in 1/6 EV steps (−0.5 stays −0.5).

## Tests

- `tyck.py` / `refck.py classes5_234.dex`: 207 methods, 0 problems.
- `test_234.py`: 52 checks — 233's, with the main curve's new points (daylight, ramp, indoor −0.5 incl. this room,
  ramp to −0.7, slider-test scenes −0.7) and a main indoor site check (−0.5, logged).
- test_229 (14), test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200 (12),
  test_201 (21), test_bento191 (31), test_pace199 (11), test_zsl186 (44) pass.

## Build

```
python3 patch230.py helper_gen.py      # from the 225 helper_gen.py (b713f579…) -> 2425177d…
python3 patch231.py helper_gen.py      # -> 96c63366…
python3 patch232.py helper_gen.py      # -> 6d00070d… (needs gen231.py)
python3 patch233.py helper_gen.py      # -> 887f2e10…
python3 patch234.py helper_gen.py      # -> d0bcb840…; vf_gen.py = 229 (965b2886…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_234.dex
python3 sysz_run.py build_x96_234.py rebuilt_174.apk XENIUS_X96_234_UNSIGNED.apk
```

classes5_234.dex e196bb0b…, APK 636f5a70ffdd3e2178a927a9ca48fd959b3c4dce5544477bdc1113656718f96a (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
