# X96 385 — stock Vivo AF investigation (2026-12-16)

## Status
385 is planned, not built or tested. Base: XENIUS_X96_384_UNSIGNED.apk supplied by user. No source or APK modifications in this session.

## Reproduction
Difficult indoor mall scene with repetitive patterns, reflections and near/far transitions. RAWr also struggles including portrait. User reports stock Vivo camera works normally in same scene. In last ten seconds of 384 test user alternated near/far; previous analysis suggested HAL could report passive focused near infinity. Do not treat this as proven root cause.

## Live camera dumps
Stock com.android.camera uses logical ID2 (physical IDs 4,3,5); Xenius org.codeaurora.snapcam uses ID3. Stock snapshot zoom 1.5 vs Xenius 1.0: not fully matched. Both NORMAL operation, PREVIEW intent, FACE_PRIORITY, default AF/AE regions, 5–30 FPS, AF trigger IDLE. Stock AF CONTINUOUS_PICTURE (4), Xenius CONTINUOUS_VIDEO (3). Stock antibanding AUTO, Xenius 50HZ. Stock request 201 metadata entries vs Xenius 98. Stock two 1440x1080 preview streams and configured inactive 8192x6144 output; Xenius 1440x1080 preview, continuous 4080x3064 RAW and configured inactive 8192x6144 RAW. Stock output is not equivalent to GCam RAW. Snapshot does not establish capture-time configuration. Vendor tag differences remain unresolved.

Both standalone watch dumps failed with Binder transaction error 2147483646. Live dumps succeeded and contain monitored tag event logs. Previous analysis reported stock focus changes ~0.43–0.76 D and Xenius sweep ~3.467 to 0.00067 D; verify raw logs before relying on exact values. Separate intervals, not synchronized subjects. Do not infer AF quality solely from sweep amplitude.

## 385 implementation plan
- Restore native AF mode 4 on main continuous preview; remove mode 3 override.
- Remove artificial continuous AF distance restrictions, far guard/hold and median feedback into control; keep median diagnostic only if useful.
- Restore AUTO antibanding for main preview as stock-inspired change; log it and consider separate A/B if needed.
- Preserve explicit tap AF, portrait behavior where possible, existing physical ID3, 12MP and 50MP capture pipeline, HDR+ metadata and existing local x96.txt logging.
- No warmup or forced lens holds. No logical ID2 switch in this build.
- Log requested/effective AF mode, trigger, regions, HAL AF state, raw lens distance, lens state, orientation, exposure and frame timing. Test same difficult scene, near/far transitions, portrait/landscape, tap, normal daylight, 12MP and 50MP captures. Compare against 384. If regressions isolate changes individually.
- If still failing, separate ID2 vs ID3 probe with matched zoom/streams/settings where supported; inspect vendor AF tags and session parameters. Do not compromise Google HDR+ pipeline or full-res RAW compatibility.

## LADB capture procedure
cmd media.camera watch stop
cmd media.camera watch clear
cmd media.camera watch start -m 3a,android.control.afMode,android.control.afState,android.control.afTrigger,android.control.afRegions,android.lens.focusDistance,android.lens.state,android.control.captureIntent,android.sensor.exposureTime,android.sensor.sensitivity,android.sensor.frameDuration,android.logicalMultiCamera.activePhysicalId -c com.android.camera
(sleep 20; dumpsys media.camera > /sdcard/Download/stock_live.txt; sleep 25; cmd media.camera watch dump > /sdcard/Download/stock_af_watch.txt) >/dev/null 2>&1 &
Repeat with org.codeaurora.snapcam and xenius_live.txt/xenius_af_watch.txt. Open camera immediately, keep active during dump. Stop watch afterwards. Standalone watch dump failed; live dump is useful.

## Evidence files (user uploads, not committed)
stock_live.txt, xenius_live.txt, stock_af_watch.txt, xenius_af_watch.txt, vivo_stock_50mp.txt, vivo_camera_dump.txt, x96.txt (384 test), 25936.mp4 (other app demonstration), XENIUS_X96_384_UNSIGNED.apk. Raw files and APK not included in this handoff commit.
