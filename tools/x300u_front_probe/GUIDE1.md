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

## Result (2026-12-19 08:13)
- T1 (UW control) failed: configure OK, no frame in 8 s. So the probe-1 recipe (forceSensorMode as a session parameter,
  RAW16-only session, manual still with no warm-up) is not how the X300U gives 50 MP - T2-T8 prove nothing.
- T9 (key40 only): a frame arrived, but only the top quarter of the 8192x6144 buffer holds data: exactly 25,165,824
  bytes = one 4096x3072 RAW16 frame, laid out at an 8192 stride (corr 0.95 with T10). The HAL ignored the size and sent
  the binned 12 MP frame. Not 50 MP.
- Probe 2 (`mkfront2.py`): Xenius-style session (RAW16 8192x6144 + YUV, vivo keys as session parameters and on every
  request, 1.5 s AE warm-up, forceSensorMode as int[] on the still only), UW and main controls, front modes none / 0..6.

## Probe 2 result (08:17)
- UW (T1, T11) and main (T2) controls: no frame in 8 s again.
- Front with vivo keys (T3-T10): a frame arrives, but the whole buffer is zero (all previews 0) and the metadata is
  garbage (exposure 25 s, ISO 800/8000).
- T12 (front + 1920x1440 viewfinder): CAMERA_ERROR; key33 went to -1 and key1 to 0 afterwards.
- Missed: the 418c / RawR rule. The HAL keeps its last full-size/binned choice until a **decision frame** (preview
  template, YUV companion only, `current_ui_module 74`). And `ui_module 74` on the session blocks shots (417);
  probe 2 put it there.

## Probe 3 (`mkfront3.py`)
Xenius 423 / RawR sequence: session keys (ai 1, ultra 0, ProRaw 2, echo 2, uiSwitch 0), YUV 320x240 + RAW16 8192x6144,
1.5 s AE warm-up on the YUV (no vivo keys), decision frame waited for (3 s), then the still with the warm282 key set
(ai 1, ultra 0, ProRaw 2, echo 2, scenery 5, uiSwitch 2, pro_mode 1, ui_module 74) + forceSensorMode int[] + manual
30 ms ISO 800. Controls UW 4 / main 3 / tele 1, front none / 4 / 0 / 1 / 2 / 3 / 5, UW without the decision frame.

## Probe 3 result (08:26) - rear recipe confirmed, front fails
- UW (T1, T11), main (T2), tele (T3): full 8192x6144 frames, every row filled, 2x2 QUAD data, 0.4-0.6 s. T11 (UW without
  the decision frame) also worked. The tele decision frame got no result in 3 s, but its still came anyway.
- Front, every variant (no forceSensorMode, 0-5): decision frame gets no result in 3 s, then CAMERA_ERROR; the camera is
  unlisted for 2-3.5 s after each test (camera provider restart). The vivo full-size path (key40 + ai_highresolution +
  ui_module 74) kills the front pipeline.

## Probe 4 (`mkfront4.py`)
Standard Android maximum-resolution path (the front lists 8192x6144 in the MaximumResolution maps): RAW16 output with
sensorPixelMode MAXIMUM_RESOLUTION and SENSOR_PIXEL_MODE 1 on the still, no vivo keys, no key40. Tests: UW vivo control,
UW standard path, front standard, front standard + key40, front standard + vivo session/still keys, front 12 MP baseline.
X200U-era key33 / key1 handling and logging removed; only key40 is touched.

## Probe 4 result (08:33) - standard path not available
- UW vivo control (T1): full 50 MP quad frame again.
- Standard max-res path (sensorPixelMode MAXIMUM_RESOLUTION): configure FAILED in 1-3 ms on the UW (T2) and the front
  (T3-T5), with or without key40 / vivo keys. Rejected before the HAL is involved (no ULTRA_HIGH_RESOLUTION_SENSOR
  capability on any camera). Front 12 MP baseline (T6) fine.

## Verdict
Front camera 50 MP is not reachable from a third-party app on this firmware: the vivo full-size path crashes the front
pipeline (probe 3), the standard Android path is refused for every camera (probe 4), and key40 alone gives the binned
frame (probe 1). Only open lead: if the stock vivo camera takes 50 MP selfies, its front module keys (VivoCamera.apk).

## Stock app does take 50 MP selfies -> capture its path
- Camera 6 (FRONT, 12288x4096, MONO, fixed focus, ISO 67-1070) is not the selfie camera (face-unlock / 3D sensor).
- `research/probes/X96_FrontStock_Capture.sh`: background capture while the stock camera shoots front 12 MP then 50 MP.
  Android tag monitor (`dumpsys media.camera -m`) on 174 front request/session tags + every vivo/qti sensor-mode,
  remosaic and full-size key from the vendor tag table (incl. vivo.control.sensorMode, vivo.preview.sensorMode,
  originalSensorModeIndex, niceCaptureSensorMode, sensor_meta_data.sensor_mode_index, com.qti.sensorbps.mode_index),
  a filtered camera-service dump every 1.5 s (streams, last request), logcat -b all. Read-only.

## Stock capture result (x96fs_083739)
- Stock front = camera 1 (camera-service events), not camera 6.
- 12 MP front session: 1440x1080 preview (splitter) + YUV 1920x1440 + 2 x YUV 4096x3072 (+ 480x360 YUV in one).
- 50 MP front session: 1440x1080 PRIVATE preview + **2 x YUV_420_888 8192x6144** ImageReaders. No RAW stream.
  The front 50 MP stock photo is HAL-remosaiced, ISP-processed YUV.
- Tag monitor (-m) stayed disabled on this build; preview requests carry no vivo keys; vivo camera logging is off.

## Probe 5 (`mkfront5.py`)
Stock-style YUV_420_888 8192x6144 still reader (CPU read) on camera 1 with key40; with / without vivo keys, with the
YUV warm-up stream or the stock 1440x1080 PRIVATE preview, a no-key40 control, a 12 MP YUV baseline and the decision
frame last. Saves a 1/16-grid Y preview and a 512x512 full-res Y crop per frame.
