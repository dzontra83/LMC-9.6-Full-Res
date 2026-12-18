# X96_243 — daylight noise model for HDR+ Enhanced

Base: X96_242 (`../history/X96_242.md`, GPU night denoise, device-confirmed 17:01–17:25: GPU path on all 14 night shots,
0.93–1.33 s, LOW priority, no fallback). Helper only; native lib = 242 (`27be498b…`).

## Change

HDR+ Enhanced kept GCam's noise model at S ×0.5 O ×0.5 in every light; 50 MP ZSL uses S ×0.40 O ×0.25 (X96_137). Now
HDR+e with a requested ISO < 200 (`X96RISO`, frozen at fire) gets the ZSL values → GCam smooths less in good light.
Log: `X96_243 HDR+e daylight noise model S x0.40 O x0.25 …` instead of the X96_131 line. Dark HDR+e unchanged.

| marker | effect |
|---|---|
| `x96_hdrenoise243_off.txt` | HDR+e always S ×0.5 O ×0.5 (as 242) |

Evidence (owner's friend, 12:38–13:22, ISO 50, bark 600×600 crops, fine band σ 0.6–1.5): HDR+e GR3 1.33, HDR+e ER
1.50, 50 MP ZSL GR1 2.11 (+40–60 %). Confounded: the ZSL shots are GR1 (our quad merge), the HDR+e ones ER / GR3, so
part of the gain is GR1's merge. Owner test: same mode, same scene, ZSL vs HDR+e, with and without the marker.

Not built: wider chroma NR (2 more à-trous passes for the pink haze on dark white tiles). Offline on the 17:15 GR1
JPEG the large-scale chroma variation fell only 1.77 → 1.69: the luma-edge test stops the wide passes (gradients
across 128+ px exceed the threshold), and the haze is mostly the warm white balance (R−Y +4, B−Y −6 at all dark
levels), not blotches. `tools/x242/nr.py` keeps a `passes` option for that test.

## Build / tests

- `python3 patch243.py` on the 242 helper (f86fdc85…) → dee07c93b26d…; `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3
  helper_gen.py classes5_243.dex`; tyck / refck 209 methods, 0 problems; `test_237` 56, `test_241` 15, `test_242` 19,
  `test_243` 8 (structure of the new branch in `apply`).
- `python3 sysz_run.py build_x96_243.py rebuilt_174.apk XENIUS_X96_243_UNSIGNED.apk`
  → SHA-256 e333ea3ae1f5be3a5ecd3eeba91d3e5ea88fa132fbeba1a52cdbd39e2fb2e982 (unsigned).
