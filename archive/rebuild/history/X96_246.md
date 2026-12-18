# X96_246 — neutral dark whites: smooth gate (no orange / grey patches)

Base: X96_245 (`../history/X96_245.md`; highlight shoulder, untested). Native only (`native/x242_nr.glsl`); helper =
245 (57d43cde…).

Owner 19:24 / 19:26 (244, `x96_neutral244_on` / `_strong`, tele ISO 5100): darkest areas less pink (R−G / B−G
+3.3 / −5.4 at luma 30–60 vs +5.8…8.2 / −6.9…11.6 before), but "now orange and pink": a hue map of both shots shows
the per-pixel gate turned some patches of the gently graded marble wall grey and left their neighbours orange.

246: the gate (hue near the 213 white point, luma fade 30 → 90) reads the denoised low-res planes (`lden`, smooth over
~100 px) instead of the pixel, with a tighter tolerance (2 + 0.1·Y, falloff 1·tol) since that chroma is noise-free.
The pull per pixel is still a chroma scale (luma kept), so the result follows the wall's gradients without patches.
Offline on 17:16:20 ER (no pull in the JPEG): per-pixel gate vs smooth gate hue maps, smooth one uniform. Markers as
244 (`x96_neutral244_on.txt` 0.5, `_strong` 0.75).

## Build / tests

- `native/test_x242gl.py` 13 checks (warm grey pulled, red object untouched, off = no GPU run); lib `a58f87e2…`,
  0 imports. Helper / dex unchanged from 245 (tests as 245).
- `python3 sysz_run.py build_x96_246.py rebuilt_174.apk XENIUS_X96_246_UNSIGNED.apk`
  → SHA-256 baa4c893e0dcb769f3505a333a99562b3ce8a3ca64c2d9b99a233f52a6e6e836 (unsigned).
