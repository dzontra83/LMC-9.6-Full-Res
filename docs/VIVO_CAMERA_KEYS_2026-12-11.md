> **Result: landscape AF fixed in 323 — see [LANDSCAPE_AF_FIX.md](../archive/docs/LANDSCAPE_AF_FIX.md).**

# vivo stock camera (VivoCamera.apk, X300 Ultra) — session keys vs ours (2026-12-11)

Source: owner's `/system/app/VivoCamera/VivoCamera.apk` (8 DEX), read with tools/dex. APK not in git.
Context: landscape 50 MP AF excursions happen in GCam port, RawR and Ray on the X300U only, not on OPPO Find X9U
(Ray). 50 MP needs `key40=1` (vivo-camera classification), so the HAL runs vivo-camera behaviour for a third-party app.

## What stock sends that we don't
Stock builds its session in `c5/h.m(...)` from `SessionParam` (~120 vendor session keys). In the "Advanced"/pro module
(`n3/d.s()`), the high-pixel switch `pref_advance_pixel` sets **two** fields from the same value:
`remosaicAIEnhance` → `vivo.control.ai_highresolution` and `previewAdvanceFullSize` → **`vivo.control.advance_fullsize`**.
Our session (and RawR's) sends `ai_highresolution 1`, `ultra_highresolution 0`, `is_ProRaw_on 2`, `echo.mode 2`,
`scenery.subfunction 5`, `session.uiSwitch_state 2` — **no `advance_fullsize`**, no `com.vivo.current_ui_module` at
session level (stock sends `uiMode` there), no `vivo.control.gyroID` (stock: `SessionParam.mGyroid`), no
`vivo.control.horizon_type` / `HorizonLevelControl`.

Other AF/orientation-related request keys in stock: `vivo.control.af.ui.param` (float[], face AF UI),
`vivo.control.nearObjectFocus`, `vivo.parameter.VivoLaserData` (laser data on capture), `vivo.control.stream.rotation`,
`vivo.parameter.uiOrientation` (AR mode only). `vivo.control.deviceOrientation` exists only as a 3rd-party algo result tag.

## Hypothesis to test first
`advance_fullsize = 1` with `ai_highresolution = 1` is the stock 50 MP preview state. Without it the HAL may run the
preview in a mode/AF tuning that does not match the full-size path. Test as an Experimental switch, A/B in landscape.
Next candidates: session `com.vivo.current_ui_module` (stock module id), `gyroID`.

## Update (316 tested, 318)
316 sent `advance_fullsize = 1` on device (log cb402716): preview AF still jumped (3.8 → 1.0 → 2.3 → 0.10 → 0.5 D). Not it.
Stock re-submits the PREVIEW request with `android.jpeg.orientation` on every rotation (ImageRotationAddition); GCam never
does. 318 tests that. Ruled out: laser data (result only), accelerometer/gyro JNI (panorama only).

## Update (318 tested, 319)
318 sent correct preview jpeg.orientation; landscape still PASSIVE_SCAN-heavy while portrait stays FOCUSED at the same
ISO 4551/60 ms. Next: stock's always-sent session key `vivo.control.gyroID` = getDefaultSensor(GYROSCOPE).getVersion() (319).

## Update (319 tested, 320)
`vivo.control.gyroID` is not a tag in this HAL (Could not find tag) — stock's send is a no-op here. New suspect: we send
`scenery.subfunction = 5`, which stock only sends in its Landscape (scenery) module high-res path; Photo mode never sends
it. RawR's key set came from stock Pro/scenery-pro ProRAW. 320 tests leaving it out.

## Resolved (323)
Cause: `scenery.subfunction = 5` and `session.uiSwitch_state = 2` (stock Pro/Landscape ProRAW values). Leaving out the
first and sending 0 for the second (stock Photo) removed the landscape AF spikes. See rebuild/X96_323/README323.md.
