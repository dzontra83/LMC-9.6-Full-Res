# X9U_008 — OPPO Find X9 Ultra: X9U_007 + EIS on 70 / 230 mm + no vivo column fix

Parent **X96_451**; everything in [X9U_007](../X9U_007/READMEX9U_007.md) plus:

| Change | Why (DB's x96_7.txt, 22 Dec) |
|---|---|
| Viewfinder **EIS on by default for the 70 mm and 230 mm** (`CONTROL_VIDEO_STABILIZATION_MODE` = PREVIEW_STABILIZATION on preview / ZSL repeating requests). Off: `x9u_vfeis008_off.txt`. Log `X9U_008 viewfinder EIS … camera N`. | 007's opt-in made the 230 mm viewfinder "much stable". Viewfinder OIS on (007) stays. |
| **X96_283 column-stripe fix opt-in** on the OPPO (`x9u_stripe283_on.txt`). | A vivo sensor fix. On the OPPO UW it took ~245 ms per 50 MP frame (`X96_394 RAW … columnNs`; main 10 ms, 70 mm 34 ms, 230 mm 46 ms). Frames arrive every 66 ms, so GCam waited on it: UW toast 7.5–8.4 s after the burst started, 4–5 s after capture. |

```sh
python3 build_x9u008.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_008_UNSIGNED.apk
```
classes5 `043895fb…6265`, classes8 = X9U_007, APK **`fba65a1b…b6fb`**. Checkers: nothing new.

From the 007 log: 448d LMC slots found for all four rear lenses (2 '', 3 '_2', 4 '_3', 5 '_4'); burst mode keys
13 / 5 / 8 / 25 as intended; no capture errors from the EIS or OIS requests.
