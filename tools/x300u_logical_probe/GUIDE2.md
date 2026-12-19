# X300U logical camera probe 2 (`mklogical2.py`)

Probe 1 (x96logical1, 2026-12-19): logical 0 gives 12 MP RAW per lens (setPhysicalCameraId 3 / 5 / 4: correct
activePhysicalId, physical results, normal levels) and DCG 17 on 3 (black 1021.75, max 8696, as physical). 50 MP on
logical: frame of zeros (-> 3, -> 4) or none (-> 5). Camera 7 (colour): CAMERA_ERROR on the still, provider restart.

Probe 2:
- Z1: ONE logical-0 session, YUV 320x240 + RAW16 bound to 3 / 5 / 4, repeating request to all four, zoom steps
  1.0 / 2.5 / 0.6 / 1.0 / 3.0 / 1.0 (1.5 s each; logical zoom range 0.6-10). Per step: frames and first-frame ms per
  stream (previous frames flushed), result count, active physical id, zoom, exposure, ISO, black level.
- Z2: same with DCG (forceSensorMode 17 as session parameter and on every request): do all lenses stay DCG?
- Z3 / Z4: camera 7, YUV preview only, then YUV + RAW16 1440x900 repeating (no still).
- T1-T3: physical 50 MP control, logical -> 3 50 MP without the decision frame, logical 50 MP unbound.
Output Download/x96logical2.txt.
