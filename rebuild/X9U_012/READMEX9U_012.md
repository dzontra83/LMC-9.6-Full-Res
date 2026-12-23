# X9U_012 — OPPO Find X9 Ultra: X9U_011 with the OPPO keys as session parameters only (test)

X9U_011 froze the viewfinder after about 1 s (DB `x96_1.txt`, 23 Dec). The camera HAL accepted both OPPO keys (they
come back in the result metadata), but about 1.5 s after the preview started it raised a fatal error
(`CAMERA_ERROR (3)`, `Camera device 4 error 4`). 011 sent the keys on **every** preview / ZSL request; MSL 3.61 sends
them **only as session parameters**.

| Change | Detail |
|---|---|
| No OPPO keys on requests | 011's per-request block removed |
| OPPO session parameters | classes2 `Lpmz;->d` (GCam's `createCaptureSession(SessionConfiguration)`) now also calls `acquire.apply(sessionConfiguration, cameraDevice)` after GCam's own `setSessionParameters`. If GCam set none: `createCaptureRequest(TEMPLATE_PREVIEW)` + `com.oplus.is.sdk.camera.package = 1` (Byte) + `com.oplus.is.from.extension = [1]` (int[]) → `setSessionParameters`. Off: `x9u_oplusis012_off.txt` |
| Unchanged from 011 | no viewfinder EIS, viewfinder OIS on (`x9u_vfois007_off.txt`) |

The session code runs inside apply's catch-all: if it fails, the log shows `X9U_012 session hook:  EX …` and the
session opens normally (= 011 without the keys).

Log lines, one per session:
- `X9U_012 OPPO SESSION parameters set (…), camera N`: the keys went in.
- `X9U_012 GCam already set session parameters, OPPO keys not added, camera N`: GCam had its own (nothing added).
- `X9U_012 session hook:  EX …`: the reflection failed (please send the log).

If the viewfinder still freezes with the keys as session parameters: `x9u_oplusis012_off.txt` + force-stop, and the
next step is MSL's other difference (the 50 MP stream outside the preview session).

```sh
python3 build_x9u012.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_012_UNSIGNED.apk
```
classes2 `21aadc5b…ad59` (one method changed: `Lpmz;->d`, 18 words at pc 77, `mkc2_x9u012.py`), classes5
`2dae7a1d…353d`, classes8 = X9U_007, APK **`3e2bec26…1e10`**. Checkers: nothing new (classes5 tyck / outsck /
dexlayck / refck; classes2 outsck / dexlayck 0 problems, tyck same 1529 notes as X96_451's classes2).
