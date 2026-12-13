# X96_343 — XML load keeps the shooting state; 235 / 239 off by default

Exact parent: X96_342 (`f5750175…a580`). Changed APK entries: `classes4.dex` and `classes5.dex`. No native, noise,
merge or shutter-plan change.

## 1. Viewfinder XML switcher keeps stream + HDR mode (classes4, default on, no txt)
Owner 2026-12-13: loading an XML restored the stream (ER / GR1 / GR3) and HDR+ / HDR+e saved in that XML.

`ModeButton.applyConfigFromPath` copies the chosen XML over the default shared_prefs file and restarts the app.
- Before the copy: the current `quick_save` (0 ER, 2 GR3, 3 GR1) and `pref_camera_hdr_plus_key` (auto = HDR+,
  on = HDR+e) are read. The HDR key string is not in classes4, so it is built from existing strings.
- After the copy: `getSharedPreferences(<default name>, MODE_MULTI_PROCESS)` reloads the copied file, the two values
  are put back and committed. Every other preference comes from the XML. Then the stock restart.
- Only keys that had a value are written. No log line (classes4 has no x96.txt logger).
- Not covered: the settings-menu config restore (`Lcreate;`), only the viewfinder switcher.
- Risk: if Android did not reload the file (a pending prefs write at the same moment), the commit would write the old
  settings back and the XML would not apply. Load the XML again in that case.

## 2. 235 (GCam GL contexts LOW priority) and 239 (GPU draw split) off by default (classes5 `acquire.gpu235`)
Owner tele GR1 timings: without them last frame -> JPEG 8.2–10.0 s vs 10.6–10.9 s with them.
- `x96_gpulow235_off.txt` -> `x96_gpulow235_on.txt`, `x96_gpusplit239_off.txt` -> `x96_gpusplit239_on.txt`,
  branches inverted. The old *_off.txt files are ignored. 240 (Sabre cap) unchanged.

## Build and checks
`python3 build343.py XENIUS_X96_342_UNSIGNED.apk XENIUS_X96_343_UNSIGNED.apk`
- classes5: only gpu235 and the marker user changed. classes4: only applyConfigFromPath changed; strings and method
  ids unchanged; every other method byte-identical. tyck/outsck/dexlayck/refck: no new findings (classes4 tyck's 5
  findings are in the stock dex too).
- `tools/dex/dexpatch.relocate` now pads when class_data does not start 4-aligned (classes4).
- APK SHA256 `bfee1b181d88aec68022d2adc6fa19e1ca27ecb6e6f5fd9d406bd85f3680e151`
- classes4 SHA256 `3f3ba808cfb4c97e89f578e87dc5a953159700c1877ee8c47c28bb5e8450a50e`
- classes5 SHA256 `5f663b548930be9516416d8b51df4b95b8b1d2f357595dd3bfcce52169155124`
Unsigned; the owner signs.
