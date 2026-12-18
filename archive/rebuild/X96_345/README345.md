# X96_345 — Experimental: GR1 sharpening ×1.05, GR1 higher noise estimate

Exact parent: X96_344 (`f9ef1530…95fc`). Only `classes5.dex` changes. Both switches default OFF.

Why: user's daylight series (2026-12-13 09:41, same scene, all 17 merged frames per makernote): at 50 MP the GR1 sky
had ~75 % more fine grain than GR3 (high-pass std 2.42 vs 1.37). Both used the same frames, so the difference is GR1's
Sabre setup: sharpening boost (×1.10 below ISO 800, from 217 / 219) and the lowered noise estimate (ZSL ×0.38 / ×0.22,
HDR+e ×0.5) that makes Sabre denoise less.

| Experimental item | File in Download | What |
|---|---|---|
| 5 GR1 sharpening x1.05 instead of x1.10 (345) | `x96_gr1sharp345_on.txt` | sq217 1100 → 1050; sh219 ISO < 800 1100 → 1050, 800–1599 1050 → 1025, ≥ 1600 1000 |
| 6 GR1 higher noise estimate (345) | `x96_gr1noise345_on.txt` | GR1 on every camera uses the UW GR1 values: ZSL S ×0.65 O ×0.60, HDR+e ×0.75 |

- Ticking writes `x96x_<file>` (marker153 whitelist extended); Done restarts the camera.
- Logs: `X96_219 GR1 shot iso=… | per-ISO sharpness x1050/1000`, `X96_217 SABRE_SHARP 1050`, `GR1 noise 0.65 O x0.6`
  (ZSL) / `GR1 noise 0.75 O x0.75` (HDR+e). ZSL at requested ISO ≥ 800 keeps the stock model (211) as before.
- UW GR1 unchanged (it already had these noise values and ×1.0 sharpening).

`python3 build345.py XENIUS_X96_344_UNSIGNED.apk XENIUS_X96_345_UNSIGNED.apk`
- Changed: X96E.onClick ×2, marker153, sq217, sh219, apply (+ startup marker). tyck/outsck/dexlayck/refck 0.
- classes5 SHA256 `04809dcdf9b601b0a4c84a028f37df15429e241a27a15f6aa3527909f223338b`
- APK SHA256 `74487ccd8d3d5664de73d463bb0b8847551083cc9cdf503efc31fac06230c599`
Unsigned; the owner signs.
