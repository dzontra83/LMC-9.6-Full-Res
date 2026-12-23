# X9U_015 — X9U_014 + OPPO session mode 32777 + MSL-like quad Sabre merge (test)

**DB on X9U_014 (23 Dec 13:10):** the log shows `GCam session parameters copied (keys: 138) + OPPO keys added` and
`OPPO SESSION parameters set` on every session, no freeze — but the 10x viewfinder is no steadier. So the two OPPO keys
alone are not what makes MSL steady. MSL's X9 profile also opens the session in **operating mode 32777** (0x8009).

| Change | Detail | Off |
|---|---|---|
| Session mode 32777 | camera open (real ids 2–5): property `acquire` = `32777`; classes2 `Lpmz;->d` uses it as the SessionConfiguration type when GCam asked for 0 (normal). The session hook's log line now ends with `, session type N` | `x9u_ses32777_015_off.txt` |
| Quad Sabre merge like MSL default | GR1 quad merge: physical 3×3 RBF with GCam's own kernel (mode bits 512), no colour plane fit (128), no edge stretch (64). Guide = GCam's own, as before | `x9u_quadmsl015_off.txt` |

If the camera does not open / no preview after the update: `x9u_ses32777_015_off.txt`, force-stop, send the log
(the HAL may refuse our stream set in that mode).

**Settings (no build):** `x9u0.74.24_msl-sharp.ark` = DB's XML with MSL's fx9u (r240) values for the 3x / 10x
slots (`_3` / `_4`): GCam sharpening L1/L2/L3 for every level (DB's L2 0.4 / L3 0 → MSL 1.75–2.1 / 0.9–1.8 on 3x;
L2 4 / L3 3 on 10x low), sharpness multiplier, Sabre sharp tuning multiplier ×1.5 (3x) / ×1.7 (10x) (MSL's full-res
lens sharpness), HDR+e frames 30 → 15. Noise model settings left as DB's. See `docs/MSL_X9_ANALYSIS.md`.

```sh
python3 build_x9u015.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_015_UNSIGNED.apk
```
classes2 `50cb114a…811c` (pmz.d: 012's call + session type), classes5 `9ad19452…6191`, classes8 = X9U_007,
APK **`c77e0810…23a0`**. Checkers: nothing new (classes2 tyck identical to the parent's).
