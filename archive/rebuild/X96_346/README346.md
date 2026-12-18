# X96_346 — GR1 345 fixes ON by default, main camera only

Exact parent: X96_345 (`74487ccd…c599`). Only `classes5.dex` changes.

Owner tests 2026-12-13 10:25–10:38: main camera GR1 better with both 345 fixes (HDR+e clearly: −17 % grain;
ZSL ISO ~190: same grain, ~9 % more fine detail); tele GR1 worse (~10 % more grain, less detail).

- Main camera (X96ID 3) GR1, by default: sharpening ×1.05 (ISO < 800; 800–1599 ×1.025) and the higher noise estimate
  (ZSL S 0.65 / O 0.60, HDR+e 0.75).
- Tele, TC and UW GR1: exactly as before 345.
- Experimental items 5 / 6 are now OFF switches for the main camera:
  `x96_gr1sharp346_off.txt` "GR1 main camera: OFF = sharpening back to x1.10 (346)",
  `x96_gr1noise346_off.txt` "GR1 main camera: OFF = old noise estimate (346)". 345's `_on` names are gone.
- Code: sq217 / sh219 / apply("noise") flag branch inverted + `X96ID == "3"` check before the change.
- Logs unchanged: `per-ISO sharpness x1050/1000`, `GR1 noise 0.65 O x0.6` / `GR1 noise 0.75 O x0.75` on main;
  tele shows `x1100/1000` and `X96_154 ZSL noise S x0.38 O x0.22` / `X96_131 …` as before.

`python3 build346.py XENIUS_X96_345_UNSIGNED.apk XENIUS_X96_346_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal after string remap.
- classes5 SHA256 `279b45be37241558fbdf3fbb62f3539786e8278d87b22bf8efcbb14daf14e85d`
- APK SHA256 `e0ed8567a08b48d6fd150031c395f0e3aac4045080c835802d6fc88dc9e83f59`
Unsigned; the owner signs.
