# X9U_010 — OPPO Find X9 Ultra: X9U_009 + long frames really used, tele gain trick off

Parent **X96_451**; everything in [X9U_009](../X9U_009/READMEX9U_009.md) plus (DB's x96.txt, 23 Dec 00:21):

| Change | Why |
|---|---|
| X96_149 long-frame limit **2× → 8× the viewfinder** exposure | 009 turned GCam's 330 ms long frame into 200 ms ISO 12800, but it was 4× the viewfinder (40 ms ISO 16000) → `BRACKET fallback reason=long_above_max` → the 10x burst again ran on 100 ms ISO 1066. MSL's 10x frame was 6.6× the viewfinder. |
| X96_379 tele "frame gain ×0.55" **off** | vivo 50 MP tele brightening limit: GCam was told every 3x / 10x frame was 0.55× as bright as it is, so it lifted it more and assumed more noise → the strong denoise / smear DB sees on the 3x and 10x (main never had it). On again: n/a on OPPO. |

10x viewfinder looks zoomed in with EIS on: preview stabilisation crops a margin of the preview; photos keep the full
frame. That is how EIS works on the preview stream; `x9u_vfeis008_off.txt` = full framing, OIS only.

```sh
python3 build_x9u010.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_010_UNSIGNED.apk
```
classes5 `83ab3db3…3873`, classes8 = X9U_007, APK **`2e83e37e…6135`**. Checkers: nothing new.
