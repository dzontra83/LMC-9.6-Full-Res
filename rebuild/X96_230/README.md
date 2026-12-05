# X96_230 — main camera ZSL: darker by scene light

Owner: "I feel main ZSL is too bright, tele is spot on". After a slider test on the main camera (EV 0 / −0.33 / −0.83,
log e62199c9): "Maybe -0.7 would be ok, and in daylight -0.2, but just where there is light, when there is no light, to
start the same". Base is X96_229 (`../history/X96_229.md`: stock GCam AF on the tele in the dark). Native lib identical
to 219.

## Change (helper_gen.py, the AeShotParams.g(F) site in `apply`)

GCam's own exposure-slider value gets an offset — the same path as moving the slider, so viewfinder and shot follow it.
Main camera (X96ID 3) only, 50 MP mode, ZSL only. Tele, UW, front and HDR+e are unchanged. The old X96_076 −1.0 EV at
this site stays off.

The offset comes from the viewfinder meter T = exposure time (ns) × ISO (`X96VET` × `X96VISO`), on a log scale:

| Viewfinder T (ns × ISO) | Scene | EV offset |
|---|---|---|
| ≤ 1e9 (10 ms at ISO 100) | daylight | −0.2 |
| 1e9 … 1e10 | dusk / indoor | −0.2 → −0.7 |
| 1e10 … 1.2e11 | lit night (slider test 2.0e10, lit street 23:01 9.8e10) | −0.7 |
| 1.2e11 … 3.5e11 | darker | −0.7 → 0 (2e11: −0.35) |
| ≥ 3.5e11 | no light (darkest main shots in the logs 2.4e11–6.4e11) | 0, as in 229 |

The mapping is continuous, so the viewfinder exposure following the offset cannot flip it back and forth. The slider
still adds on top. Log: `X96_230 main ZSL EV offset x100=… viewfinder TET=… shot EV=…` when the offset changes.
Off: `x96_mainev230_off.txt`.

## Tests

- `tyck.py` / `refck.py classes5_230.dex`: 206 methods, 0 problems. (A first draft used v11, which `apply`'s exception
  handler uses as its StringBuilder; tyck caught it.)
- `test_230.py`: 21 checks — `ev230` at each band edge and in both ramps, continuity; the `apply` site from its first
  instruction: lit night −0.7 and logged, slider adds, daylight −0.2, no light 0, tele / UW / HDR+e / 12 MP / off
  marker / no meter / zero meter unchanged.
- test_229 (14), test_225 (9), test_225_219 (115), test_224 (21), test_223 (31), test_222 (14), test_200 (12),
  test_201 (21), test_bento191 (31), test_pace199 (11), test_zsl186 (44) pass.

## Build

```
python3 patch230.py helper_gen.py      # from the 225 helper_gen.py (b713f579…) -> 2425177d…; vf_gen.py = 229 (965b2886…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_230.dex
python3 sysz_run.py build_x96_230.py rebuilt_174.apk XENIUS_X96_230_UNSIGNED.apk
```

classes5_230.dex 6e410bc6…, APK 4f01cf1b3358d632e98271a684b48c1a165c265c7f8105d8b4f38ac59a666e21 (unsigned).

Marker audit: `MARKERS.md`.

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
