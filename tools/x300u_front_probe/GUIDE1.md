# X300 Ultra front camera 50 MP probe 1

Question: does the front camera (camera 1, Samsung JN5) give a 50 MP RAW16 frame (8192x6144) to a third-party app?
The stock dump lists 8192x6144 RAW for it, and sensor mode 0 is 8192x6144 at 15 fps. Xenius never asks for it: all
50 MP paths only accept cameras 3/4/5/9.

Recipe = Xenius' X300U 50 MP keys: key40=1, session + still keys `ai_highresolution 1, ultra_highresolution 0,
is_ProRaw_on 2, echo.mode 2, session.uiSwitch_state 0, is_pro_mode 1, current_ui_module 74`, `forceSensorMode` as session
parameter + on the still. RAW16-only session, GPU_DATA_BUFFER reader, one manual still (30 ms, ISO 800).

| Test | Camera | Setup |
|---|---|---|
| T1 | 4 (UW) | control, forceSensorMode 4 (Xenius UW value) - should give 50 MP |
| T2 | 1 | Xenius keys, no forceSensorMode |
| T3-T8 | 1 | Xenius keys, forceSensorMode 0, 1, 2, 3, 4, 5 |
| T9 | 1 | key40 only (no vivo keys, no forceSensorMode) |
| T10 | 1 | normal 12 MP RAW16 4096x3072 (binned baseline) |

Each test logs configure result, still arrival, result ET/ISO, buffer size, whole-frame stats, the 2x2 quad test
(QUAD = not remosaiced) and saves a 512x512 crop + 1/8 preview to Download.

Run: sign, install, close Xenius, open "X300U Front Probe", allow camera, point the front camera at something lit and
detailed, wait for DONE (1-2 min). Send `Download/x96front1.txt` and the `x96front1_T*.raw` files. A logcat helps if
any test reports a configure failure or no frame. No root needed. key40 is restored at the end of each test.

Build: `python3 mkfront1.py` (uses ../x200u_probe/mkprobe.py and ../x200u_probe/native, clang) ->
/tmp/X96_FRONTPROBE1_UNSIGNED.apk.
