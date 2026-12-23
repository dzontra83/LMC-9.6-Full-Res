# X9U_011 — OPPO Find X9 Ultra: X9U_010 + no viewfinder EIS + MSL's OPPO session parameters (test)

DB (23 Dec 06:28): MSL's 3x / 10x viewfinder is steady in full-res without a crop; ours needed EIS (008–010), which crops it.

| Change | Detail |
|---|---|
| Viewfinder EIS removed completely | no `CONTROL_VIDEO_STABILIZATION_MODE` anywhere; OIS on the viewfinder unchanged (`x9u_vfois007_off.txt`) |
| MSL 3.61 OPPO session parameters | `com.oplus.is.sdk.camera.package = 1` (Byte, via `Byte.decode("1")` by reflection) and `com.oplus.is.from.extension = [1]` (int[]), set on every request of the apply session hook, after `fire150`. Off: `x9u_oplusis011_off.txt` |

Log: `X9U_011 OPPO session params … set …, camera N` once per camera. If the HAL refuses a key, apply's catch-all logs
` EX …` for that request (fire150 has already run, so capture is not affected).
If the viewfinder is still shaky: the next step is MSL's other difference, the 50 MP stream kept out of the preview session.

```sh
python3 build_x9u011.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_011_UNSIGNED.apk
```
classes5 `18391986…475e`, classes8 = X9U_007, APK **`6b2d6f8e…6292`**. Checkers: nothing new.
