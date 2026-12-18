# X96_310 handoff — 10 December 2026
## Current decision
X96_310 is the current **working, device-tested baseline**, not a fully regression-tested release. Owner reports "looks good". X96_308 is the fallback (no AE guard); 307 is the no-warmup control; 306 is the geometry reference. Reject 309: reproducible ART verification error at startup. Do not base subsequent changes on 309. The separate dedicated RAW50 session / AF project remains open. Read [305 AF handoff](X96_305_HANDOFF.md) for failed 293–303 probes and the 304/305 gate experiment; [292 handoff](X96_292_HANDOFF.md) for the earlier capture baseline.
 
## Exact reproducibility and distribution
All five original source archives and their unpacked build scripts/tests are checked into rebuild/X96_306 through rebuild/X96_310, including failed 309. Use exact unsigned parents, not a rebuild of 281 masquerading as a later build. Source archive contents preserved byte-for-byte (Git blob SHA verified against local originals). APK and extracted proprietary DEX binaries are not committed; owner signs with existing certificate. All future APKs, DEX patches and source archives should also be placed in the owner's Xenius Builds library folder. No raw logs, crash reports, or personal JPEGs are committed.

| Build | Parent | Source ZIP SHA256 | Unsigned APK SHA256 (from original build notes) |
|---|---|---|---|
| 306 | 292 APK + exact 305 helper | 8476b899d70f620e8d537bdabea67b50edb4cd2b31e450ce03750b79fbc87393 | b4cf5af46427f290d2a663a8cfafadc2f15880dbbfde1ee7b8ca4a84230de64b |
| 307 | 306 | 9ce2ae62eb5e8d743a1deaba6922f64528d62a90f5eb94284c984129953ed4d2 | c37bc0f380e88c6314dc1a3466a8a879e975362081876e85386dbf39e87ca1e2 |
| 308 | 307 | 413542e9634a05d6ed5e20e40ab1054465b801c98ed0bb78f6163bff7991eeb5 | b1b94f9bb41f6fda3a8c552c03b0cff9f4fa9fac22ea6381f1503d6dc3fc76fc |
| 309 (REJECT) | 308 | 5e4721f2b8bd8e892694ef105c5b819b81a20dc0ad290095fad3c0fe72acd182 | see rejected artifact |
| 310 | 308 (NOT 309) | 1e0b0e129715b33a89c6dfd67dccf2dae22295f432e7f3a4e35e1873d6967e5c | 04a8cee92d811445a4810f5b3f116c97c9eea46d458ad0bf88fbaab1a09e0597 |

Verified payload hashes from original DEX ZIPs:
- 306 classes5: 2bcc041ff4ad0d88260eef6e76348684f60fc1cd01b3c577af5c9817e97a08cc
- 307 classes5: f4cfa31d79e54f68081db76ebb0a3849eaf4f4a6577fe7c524880a2473617cff
- 308 classes5: be133aa7b15d8074f563831cd84560db109d17abda9b462692d81737b117638b
- 309/310 classes3 (identical): 920b3f027e50f85b88ea88b381174b9f8d4714511121f74782b264ebfc4ef0d4
- 309 classes5: af199ace4db7cbb06866df331a3c8503af4833a7d9d138b7527a61017c33c899
- 310 classes5: 4a42663a7716b7ccb93d26692088ff9805d894a843a9f7131750f21ea32dd5bb

Build with Python 3.12+, from each version directory (see archived README for exact inputs and local test commands). For 306, extract exact 305 classes5.dex to base.dex and use exact 292 APK. Run build306.py and test306.py / geometry_test306.py. 307/308 each take immediate predecessor APK; 309 and 310 both take 308. For current release:
```sh
cd rebuild/X96_310
python build310.py /path/to/XENIUS_X96_308_UNSIGNED.apk /path/to/XENIUS_X96_310_UNSIGNED.apk
python check310.py /path/to/XENIUS_X96_310_UNSIGNED.apk
# Optional: python replay309.py /path/to/original_308_bad_good_log.txt
```
Static checks are not Android ART verification; 310 has actual device-launch evidence, unlike 309.

## 306 — fix the source of artificial edges, not the JPEG
Historical 215/216 filled zero padding by copying the final 4 CFA-phase columns/rows repeatedly. Portrait images showed a 32-pixel bottom strip with four-pixel periodicity. Main also has 16 padded rows. The initial common 8192×6144 ImageReader allocation was adopted during the earlier 8.3/RawR-derived capture experiments; the mistake was treating allocation as the active image area in GCam. Native ER already had per-sensor valid dimensions, but wrappers/metadata/packing restored the padded dimensions. 306 keeps the working HAL allocation, changes the logical RAW geometry throughout the helper, and disables artificial edge fill. This is not output cropping or rescaling.

| ID | Lens | Reported maximum pixel array | Active RAW50 | RAW10 packed stride | RAW16 allocation stride |
|---|---|---|---|---|---|
| 3 | main | 16320×12256 | 8160×6128 | 10200 B | 16384 B (or real source plane stride) |
| 4 | UW | 8192×6144 | 8192×6144 | 10240 B | 16384 B |
| 5 | tele | 16320×12288 | 8160×6144 | 10200 B | 16384 B (or real source plane stride) |
| 9 | 200mm TC | 16320×12288 | 8160×6144 | 10200 B | 16384 B (or real source plane stride) |

ID9 inherits tele geometry; actual Camera2 max array confirms both match. The independent TC RAW border dump was not performed, but TC JPEG and processing geometry passed. Keep real ID available where needed; do not conflate all camera-specific settings simply because ID5/9 share size. For 306 details see [README306](../rebuild/X96_306/README306.md).
- StaticMetadata: pixel array, active area, raw max dimensions. X96F/R/U: per-frame width/height and crop rectangle. X96P/Q: stride and bounded buffer views. SR/GR/ER pack only valid dimensions. Defect/highlight/probe bounds updated. RAW16 GR1/SR1 main and tele go via plane-backed wrapper (not original padded Lpng). The ER native remosaic already processes active region into aligned pool; no native binary change. The historical 273 stand-in and exceptional fallback paths are not removed; monitor them, do not assume every delivered frame is authentic solely because output is 50 MP.
- Native RAW10 stride is width×5/4, not allocation stride. Never change only one side of the wrapper/packer contract.
- 306 original GR1 device test: four JPEGs, four cameras, correct final RGB and JPEG dimensions; no 4-pixel repeat or artificial strip, no EDGE_FILL calls, 63 RAW frame records. Owner subsequently reported all resolutions good. Detailed per-mode/per-lens matrix not independently exhausted. Preserve normal 12 MP pipeline, rotation, aspect, zoom, and real metadata. Diagnostic: X96_306 RAW50 active metadata width=... height=...; X96_306 RAW16 active wrapper; HAL stride retained. HAL logs still correctly show 8192×6144.

## 307 — remove unsolicited warm-up
Users reported viewfinder freezes, sometimes complete, during the automatic discarded RAW50 request. 304/305 first-shot key40-off experiment depended on idle warmup; retire it. 307 removes invocation/dispatch of warm282/warmInner282 and the experimental checkbox, ignores the persisted setting, keeps other four Experimental switches. Standard 50 MP key40=1 remains, normal 12 MP unchanged. Dedicated RAW50-only capture session has NOT been implemented. First actual high-res request is part of the real shot. Do not reintroduce a warmup to work around a first-shot error without owner's agreement.
- 307 cold-start test: 11 JPEG EXIF callbacks / 231 RAW50 frame records in reported analysis. Main and tele GR1/GR3/ER, ZSL/HDR+e exercised; UW/ID9 not independently verified in that particular log. First ER burst had 9 capture failures, recovery completed image (~23.4 s); rest reported without those failures. No warmup. Owner reports good.
- 302–303 isolated RAW50-only sessions timed out (no matching RAW/result). Dedicated session is an open investigation, not a proven solution. See prior 305 handoff for exact failures.

## 308 — cap automatic main-camera ZSL EV
Owner noticed indoor -0.5 EV with optional 291 bright-area checkbox unchecked. It was not the 291 correction: old 230/231 automatic ZSL curve was still enabled and could reach -0.7 EV indoors. Original 307 EXIF: four ZSL shots -0.5, one HDR+e 0.0. 291 independent and optional. Owner requested indoor max -0.3. Only ev230(J)F constants + startup message changed. No changes to tele, HDR+e, native, manual EV slider or 291. The TET meter is ET(ns)×ISO, not a scene classifier; to avoid pretending to distinguish illuminated night streets from indoors, entire main auto-ZSL curve capped at -0.3:
- TET <= 1e9: -0.2; log ramp 1e9–2.5e9 to -0.3; flat through 1.2e11; log fade to 0 by 3.5e11; 0 beyond.
- Existing Download/x96_mainev230_off.txt disables curve; remove for normal testing. Combined manual EV / other optional corrections are not capped by this change. No new marker.
- Host interpreter test 10,001 values plus boundaries; actual 308 log shows -0.3. Retain 308 as fallback.

## 309 experiment — defer unstable metering before planning
Owner's bad GR3 21:37:20 vs next good 21:37:48: prior log analysis found viewfinder 1/50 s both, ISO 400 searching vs 145 converged, regular RAW50 ~1/30 s ISO57 vs ~1/57 s ISO50, exposure product ~2.15× (+1.11 EV). EV -0.3 and Bento on both. Mode restart shortly before bad shot; metering likely stale/unstable, sensor obeyed requests. Scene equality not independently established; only bad JPEG supplied. This is evidence for a metering guard, not proof of sole root cause.
- ShutterButton.performClick() hook in classes3 before original click/planner; reflective call into acquire BiFunction. Main automatic 50 MP ZSL only; no camera-thread sleep. Session-bound preview Lpro state and TET snapshots, two successive converged/locked samples within 85–115%, freshness <=550 ms. Poll asynchronously every 100 ms, deadline 2500 ms; coalesce taps, cancel on session change, detached/hidden/disabled shutter or incompatible mode. Original click path on initial reflection failure. Stable click passes without log spam. Best-effort timeout still releases, so exposure may be wrong. Hardware shutter or other paths bypassing performClick not verified.
- Reuse dead warm282/warmstamp282 slots for metering only, no old warmInner282 capture. No change to GCam exposure planner, merge or RAW geometry.
- REJECT 309: actual ART VerifyError acquire.apply(Object,Object) CU 0xE70, tried to get class from non-reference v5 (Undefined). Crash report 22:03:40/43; older hp278 errors in cumulative report unrelated. Static checks missed shared-control-flow join reached without initialized v5. Archive source and replay; do not distribute as usable.
 
## 310 repair and actual device test
Rebuild from exact 308. Reset at old CU3438 moved into non-rear onConfigured branch at old CU3433 after local getProperties; rear CU3417 and open CU382 retained. No reset at unrelated callbacks. Internal property names retain 309; log marker X96_310. Same classes3 as 309, corrected classes5. Static relocation/CRC/alignment/branch and local reset path checks pass; source contains check310.py. Device opens and saves photographs.

Latest owner log: 10,662 newline-terminated records, SHA256 b9e29e88613257d7e0a9694305719b035145508a42840c09fadcc9f948c95a5f. Verified again from original:
- 10 BEGIN generations; 9 FIRE / 9 JPEG_EXIF / 179 RAW50 records. One interrupted generation before FIRE (do not describe as 10/10 success). Six CAPTURE_FAILED records in first main burst, existing retry mechanism ultimately produced JPEG. No EDGE_FILL or WARMUP submitted markers. Startup markers on three opens. No new logged verifier rejection; prior LAST EXIT entries refer to earlier runs.
- Guard defers 3 times: 1796936983229→1796936983330 stable (101 ms); 1796936990638→1796936993144 timeout (2506 ms); 1796937002693→1796937002796 stable (103 ms). All three proceed into real generations. Stable immediate paths do not log. One timeout demonstrates residual exposure risk; do not call guard fully validated under all conditions.
- Four main JPEG EXIF callbacks, four corresponding RGB 8160×6128. Five ID9 JPEG callbacks: two full 8160×6144 (actual reference ET ~0.4 s and 3 s), three RGB 5792×4344 explicitly preceded by X96_088 shot output target 5792x4344 (digital zoom 2.0x). This smaller size is intentional zoom-output target, not a reintroduced padding or RAW geometry regression. Original 310 JPEGs not supplied; output conclusions based on native RGB/EXIF logs. No independent UW/ID5 test in this log.
- Main automatic EV -0.3 observed. No warmup. Owner: "Here, looks good." Keep 310 as working baseline, no unnecessary EV tuning.

## Next priorities and test plan
1. Preserve 310 and all 306 geometry, 307 no-warmup, 308 cap. Daylight stress test rapidly switching GR1/GR3, dark→bright and bright→dark, immediate shutter and normal shots; measure delayed/timeout paths, exposure plan vs delivered metadata. Test 12 MP, all lenses, ER/SR/GR modes, HDR+e, manual ISO/shutter, zoom, hardware shutter, rapid taps/session close, pause/resume, low memory. Avoid interpreting lens moving flag alone as visible hunting; owner perception and matched scene tests matter.
2. If repeated 2.5 s timeouts, gather AE state/TET/sample age and plan timestamps; investigate rather than blindly change cap or add fixed delay. Test exposure stability and actual output against a matched reference. Current timeout remains best-effort.
3. Dedicated RAW50 session/AF separate experimental branch/probe from 310. Key40=1 remains during 50 MP preview; landscape excursions may persist. Earlier 295–303 failures mean configuration alone does not establish working capture. Preserve actual real-shot exposure, AF distance, matched image/result metadata, frame ownership, correct per-lens geometry, Google's HDR+ input. No unsolicited warmup. Do not change native libs, noise, merge, or shutter plan without separately justified test. Keep safe working fallback; use Download/x96.txt local logging, no LADB. Archive failed builds as well as successes.
4. Motion UI proposal remains not implemented: old 8.3 reused LDR, 9.6 existing LDR in classes4 ModeButton. User wants motion button, manual controls already exist. Treat as separate task; no accidental LDR native patch or camera restart. See earlier history rather than assume 310 includes Motion.

## Rebuild / evidence notes
README306–310 in each archive is the original pre-device build documentation; this handoff supersedes its pending-device-test wording, not the archived bytes. The original logs/photos are in owner's chat/library and are not committed. 310 log totals above were rechecked directly; earlier test summaries are historical session results, not newly re-run device tests. Do not assume cross-device/global ROM compatibility from these tests.
