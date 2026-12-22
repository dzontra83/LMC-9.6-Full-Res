# X9U_009 — OPPO Find X9 Ultra: X9U_008 + HDR+e night exposure fixes

Parent **X96_451**; everything in [X9U_008](../X9U_008/READMEX9U_008.md) plus:

| Change | Why (DB's foggy-night set, 22 Dec 23:22, x96 (8).txt) |
|---|---|
| HDR+e plan frames above 200 ms are shot at **200 ms with the ISO raised** to keep GCam's exposure (max ISO 12800), long and single plans. Log `X9U_009 HDR+e plan frame above 200 ms …`. | 10x: GCam planned short 100 ms ISO 1066 + long 330 ms ISO 8919. X96_149 rejects frames over 200 ms → `BRACKET fallback reason=product_order` → all 16 frames at 100 ms ISO 1066: 28x less light than the long frame, 6x less than the viewfinder. GCam then lifted them → the coarse 10x grain. |
| X96_159 tele long-frame ISO clamp 3200 off | vivo 50 MP tele HAL ceiling; the X9U viewfinder already runs ISO 16000. |
| X96_367 tele "ISO max 800" fallback off | vivo tele noise rule; on the X9U it underexposes. |
| X96_312 single-plan rule: ISO 1600 → 12800 | vivo HAL limit; on the X9U it sent night single plans back to the base frame. |

```sh
python3 build_x9u009.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_009_UNSIGNED.apk
```
classes5 `4792d5ce…6929`, classes8 = X9U_007, APK **`1d20d892…578d`**. Checkers: nothing new.

## Comparison with MSL 3.61 (same night, aligned crops)
- **10x:** ours brighter but coarse grain (frames 28x underexposed, see above). MSL: 170 ms ISO 25000, darker output, fine grain.
- **3x:** our frames got *more* light than MSL (120 ms ISO 5355 vs 100 ms ISO 2909) yet show purple / blue chroma
  blotches in the shadows and smeared wall texture. Exposure is not the cause: denoise / noise model or the CFA used
  for this lens. Tests for DB: same 3x scene in **GR1 vs GR3 vs ER**; LMC white level **1023** on the 3x lens (MSL's
  value, 10-bit RAW); `Download/x96_levels331_on.txt` to log the real RAW levels.
- **Main:** similar exposure (ours 100 ms ISO 6204 long frames vs MSL 130 ms ISO 4314).
