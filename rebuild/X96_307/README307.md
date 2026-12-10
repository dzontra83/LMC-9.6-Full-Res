# X96_307 — no-warmup control

Parent: exact X96_306 unsigned APK, SHA256 b4cf5af46427f290d2a663a8cfafadc2f15880dbbfde1ee7b8ca4a84230de64b.

## Evidence and scope
In the owner's 306 test, the main lens was reopened during the 30-second warmup cooldown, so no discarded RAW50 frame was requested in that session (x96.txt line 513). The actual burst was submitted (1181), GCam processed 8160x6128 RGB (1870), and JPEG EXIF was emitted (1888). This is encouraging evidence for skipping warmup but NOT a test of a fresh process or cold driver, since an earlier session had warmed the camera. All other lenses in that log had a warmup.

The 302 logs (both runs) showed matched image/result timeouts for same-device and reopened RAW50-only sessions, with dual gate-switch still capture causing camera error 4. 303's isolated forced-mode 3 and 4 control sessions both timed out; the transition cases did not run. Neither is a proven dedicated-session capture recipe. Do not ship the unproven dedicated session transition as if it worked.

## Changes
- Remove the only automatic invocation of warm282 from the ZSL capture-result path, and neutralize its dispatch to warmInner282. No warmup capture on any lens.
- Retire the 305 first-shot gate experiment and its fifth UI checkbox; ignore the old persisted preference. Keep the other four Experimental switches.
- No gate toggles caused by warmup or its retired first-shot token. Keep standard key40 lifecycle: enabled for 50 MP, normal 12 MP path unchanged. Maintain working dual session, including RAW50 GPU_DATA_BUFFER allocation.
- Preserve 306 geometry and all native libs, exposure, AF, HDR+ processing and burst submission. The first actual RAW50 request is triggered by a real photo request, not an idle warmup. Dead historical warmInner282 bytecode remains in the helper, but there is no remaining invocation of it or warm282.

This is phase 1, a no-warmup control, not a dedicated RAW50-only session implementation. 50 MP preview still keeps key40 enabled; possible AF excursions and normal shutter-time delays are not addressed in this build. If it is stable, use it as baseline for a separately tested session transition.

## Test
Sign with existing certificate. Force-stop app and clear/save Download/x96.txt. Prefer a phone restart for genuine cold-driver test. Open 50 MP GR1 on main, idle for 15–30 seconds, confirm no spontaneous VF freeze, then take two pictures (first and subsequent shot). Repeat for tele, 200mm TC, UW after switching lenses. Confirm actual full-resolution JPEG and no WARMUP submission. Check 12 MP capture. Record whether first shutter takes longer and whether VF resumes after each shot. Send Download/x96.txt; no LADB or marker required.

Startup log includes `X96_307 NO WARMUP; 50MP gate stays enabled`. Original 306 active metadata messages and final RGB sizes remain. Look for actual `X96_150 FIRE` and JPEG_EXIF. A freeze at actual capture is distinct from an idle warmup freeze. If no image/driver crash, return to 306 and report.

## Rebuild and validation
`python build307.py XENIUS_X96_306_UNSIGNED.apk XENIUS_X96_307_UNSIGNED.apk`
Seven expected methods changed, bytecode layout preserved, no warmup dispatch, DEX checksums, branch destinations, invoke registers, string ordering pass. All 2563 APK entries compared, CRC and 16KiB native alignment pass, only classes5.dex changed. This is static validation; no Android/device test performed.
APK SHA256 c37bc0f380e88c6314dc1a3466a8a879e975362081876e85386dbf39e87ca1e2
DEX SHA256 f4cfa31d79e54f68081db76ebb0a3849eaf4f4a6577fe7c524880a2473617cff
