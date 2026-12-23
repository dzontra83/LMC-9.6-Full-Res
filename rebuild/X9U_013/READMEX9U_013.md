# X9U_013 — OPPO Find X9 Ultra: OPPO keys merged into GCam's session parameters + 3x noise model (test) — **BROKEN (crash at start), use [X9U_014](../X9U_014/READMEX9U_014.md)**

**DB on X9U_012 (23 Dec 07:52):** no freeze, but every session logged `GCam already set session parameters, OPPO keys
not added`, so 012 ran without the keys; 10x viewfinder still "a clear notch" less steady than MSL.

| Change | Detail |
|---|---|
| OPPO keys in GCam's session parameters | session hook (classes2 `Lpmz;->d` → apply): `createCaptureRequest(TEMPLATE_PREVIEW)`, every key of GCam's session request copied (`getKeys` by reflection, `CaptureRequest.get`, `Builder.set`), + `com.oplus.is.sdk.camera.package = 1` + `com.oplus.is.from.extension = [1]` → `setSessionParameters`. Still none on requests. Off: `x9u_oplusis012_off.txt` |
| 3x noise model (real camera 4) | S × 8, O × 40 in the 'noise' hook. Dark frames 11:37: OPPO's 3x profile is ~16× (S) / 40–200× (O) too low per unit of gain vs the 10x; the merged 3x dark frame was 7× noisier than the single-frame model → red / magenta blotches. Off: `x9u_3xnoise013_off.txt` |

Log, one per session: `X9U_013 GCam session parameters copied (keys: N) + OPPO keys added, camera C`, then
`X9U_013 OPPO SESSION parameters set …`. A failure logs `X9U_013 session hook:  EX …` and the session opens without
the keys. 3x: `X9U_013 3x (camera 4) noise model S x8 O x40 …` once.
If the viewfinder freezes again (as 011): `x9u_oplusis012_off.txt` + force-stop.

Note from DB's samples: our 10x night frames were 1/5 s (ISO 7229), MSL's 1/8 s (ISO 25000) — more handshake risk in
ours; not changed here.

```sh
python3 build_x9u013.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_013_UNSIGNED.apk
```
classes2 = X9U_012 (`21aadc5b…ad59`), classes5 `e5ccaf3b…6785`, classes8 = X9U_007, APK **`e605364f…6e22`**.
Checkers: nothing new.
