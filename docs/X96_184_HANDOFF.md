# X96_184 — detailed development handoff (2026-12-04, Europe/Belgrade)

## Read this first

**Current device-tested development baseline: X96_184.** Six owner test captures completed on the Vivo X300 Ultra: three main-camera GR 50 MP ZSL, one GR 50 MP HDR+ Enhanced, and two clean 12 MP controls. This is a working diagnostic baseline, NOT a finished highlight fix or a fully regressed release. Keep 173/172 and 181–183 available as historical fallbacks; do not regress their proven paths. The independent LMC 8.3 / P387 track is not changed by this sync.

Owner requirement: satisfy Google's original GCam 9.6 capture/processing contract as faithfully as the hardware permits. Do not make a cosmetically darker JPEG to hide the failure. No invented exposure, gyro, sharpness, gain, timestamps, motion, or other per-frame metadata. Do not arbitrarily change EV, tone curves, HDR ratios, merge weighting, noise parameters or AF as a substitute for finding a native contract violation. Preserve the original Google frame roles and sensor truth. Bento ON is the current test configuration. Continue in English. Push only when the owner asks. No APK, signing key, private test photos, full logcat or third-party proprietary material should be committed.

## Checkpoint and reproducibility

- Device: Vivo X300 Ultra, main physical Camera2 ID 3; 50 MP physical RAW16 8192x6144, 10-bit values, black about 64, white 1023. Key40=1 before opening 50 MP; reset on exit. 12 MP uses key40=0 and stock static dimensions. Main sensitivity range 50–1600, max analog 1600; timestamp source REALTIME (1), exposure range 34,592–201,349,441 ns. Other observed HAL ranges: ID4 72–3200, ID5/9 50–800. Do not infer telephoto behavior from these main-camera tests.
- Exact input: XENIUS_X96_183_REVERSE_NATIVE_AUDIT_UNSIGNED.apk
  SHA-256: 50cea2eca1e23af177ee89c3a3a548b834a8a65a292bbd90733d9068f8db4b17
- Exact output: XENIUS_X96_184_MEASURED_MOTION_NATIVE_AUDIT_UNSIGNED.apk
  Size: 293,499,084 bytes
  SHA-256: 7353daada63b428f2db8324fbae35b4f1b2d065b1a75514b7378f4f3c89053d0
- Exact source ZIP: [XENIUS_X96_184_SOURCE.zip](../source-archives/XENIUS_X96_184_SOURCE.zip)
  SHA-256: 17b3d06fa9a7285b7367cac7dc61908f632568d1beacfd540b481d97e66df124
  Git blob SHA-1: cb82203ed2ad2979497690bdb73739bfb414e891.
- Extracted verified sources: [rebuild/X96_184](../rebuild/history/X96_184.md). Original build-time notes and log preserved there; the statement "not device tested" in the historical notes predates the successful owner tests below.
- Local verification: 193 helper methods passed static type-flow/invoke checks; 183 existing helper methods unchanged; 2,562 APK entries verified. Only classes.dex, classes2.dex and classes5.dex changed vs exact 183; native libraries unchanged. No full Android verifier or hardware regression suite performed locally.
- Full APK and prior source ZIPs 179–184 are in the owner's ChatGPT Library / Xenius Builds. 184 requires the exact 183 APK, not 173, not the original LMC APK. Git's 173 checkpoint is not sufficient by itself to reconstruct the missing intermediate APK chain. The repo contains the exact 184 source archive and extracted sources, not the required proprietary APK.
- Output is unsigned, like 183. Owner signs locally with their own key. Do not claim installability or signing verification without checking the signed artifact.

## Rebuild

From rebuild/X96_184, with Python 3.11+ and the exact 183 APK supplied privately:
```sh
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_184.dex
python3 tyck.py classes5_184.dex
python3 patch_native184.py /path/to/XENIUS_X96_183_REVERSE_NATIVE_AUDIT_UNSIGNED.apk
python3 build_x96_184.py /path/to/XENIUS_X96_183_REVERSE_NATIVE_AUDIT_UNSIGNED.apk XENIUS_X96_184_MEASURED_MOTION_NATIVE_AUDIT_UNSIGNED.apk
sha256sum XENIUS_X96_184_MEASURED_MOTION_NATIVE_AUDIT_UNSIGNED.apk
```
The checked-in helper_gen.py is already patched. patch184.py plus motion184.inc are the delta against the 183 helper; do NOT apply patch184.py again. patch_native184.py checks exact input SHA and patches one method each in classes.dex and classes2.dex. The repackager checks DEX checksums/outs_size, APK entry count/content and alignment, including 16 KiB alignment of libx96shadow154.so; it does not sign the APK. Keep existing upstream source/credits/license obligations.

## How we got here (177–184)

| Build | Change | Owner evidence / limitations |
|---|---|---|
| 177 | Native replay groups and exposure mapping | 2/2 Enhanced, 3/3 standard ZSL, 3/4 replay; one failure requested ISO 1560, sensor 1557 (0.0028 EV). |
| 178 | Small hardware rounding tolerance, single-PSL replay, timeout latch | 5/6 final images; first ZSL got only 21/28 RAW callbacks (12/18 ref, 9/9 regular, 0/1 short); latch avoided repeated timeouts. Single PSL confirmed; rounding branch not exercised in that test. |
| 179 | Interleave reference/short/regular; short redundancy; same immutable-request retry on captureFailed/bufferLost; duplicate prevention | Six shots GR/ER/SR × both modes; 168/168 base RAW frames, no join failures. Real retry recovery proven. 18 ref + 3 short + 7 regular vs old 18+1+9; initial 12/3/5, paced 6/0/2, max 3 retries. Burnt wall highlights in ZSL remain. |
| 180 | Prefer exact per-frame ET and ISO rather than equal ET×ISO; recapture when exact reference unavailable; request/result audit | Three ZSL completed, 84/84 RAW and 51/51 joins, 45/45 exact references; exact recapture path not exercised. Example invalid previous substitution 20ms ISO149 -> 10ms ISO298. Confirmed native black_lock=true vs physical false. |
| 181 | Native uniform ZSL black-level lock, actual dynamic level/noise audit, sparse RAW16 PGM probes | ZSL 28/28 lock=true; Enhanced unchanged false. Both images completed. 37 probes demonstrate saturated ZSL reference frames but intact short and regular PSL highlight data. |
| 182 | Replace stale original 12 MP TotalCaptureResult in main matched ZSL native submission; RAW10 post-pack probe; optional X96 noise-scale bypass | Four images, 112/112 RAW, 74/74 payload; 34/34 ZSL TCR substitutions; 74 pairs ×196608 = 14,548,992 sampled RAW16/RAW10 values exactly equal. No highlight fix. Later discovered port NoiseMODELer remained active. |
| 183 | Optional newest-to-oldest physical reference replay, Live HDR vendor audit, 12 MP control | Four images; reverse reference ordering worked but did not solve clipping. 12 MP also clipped, with legacy RGB stretch active. Vendor fields absent in audited results. Native logcat revealed specific native errors (below). |
| 184 | Measured gyro attachment, mixed-cache sharpness fallback correction, full physical noise bypass option, clean 12 MP RGB bypass, static ISO audit | Six owner images completed; exact results below. Native consumption not yet confirmed because returned logcat omitted libgcam. |

Important 50 MP architecture: this is post-shutter replay, not genuine pre-shutter FullRes ZSL. GCam native buffered reference timestamps are often descending and separated by ~33.33 ms; our replacement frames were originally ascending and over a longer interval. 183 optionally collects at least 15 matching references and chooses descending actual RAW timestamps; this changes order but cannot reproduce original capture time or motion. Previous 8.3 hardware experiments found repeating full-size capture can stall viewfinder, so do not blindly enable it. Keep generation isolation, buffer lifecycle and same-request recovery intact.

## Evidence: where the highlight information is lost

181 GR lamp scene, one CFA phase sampled before remosaic/RAW10:
- ZSL reference 15 frames, 20ms ISO239, sampled wall peak 1023; ~1450 saturated wall samples per frame.
- ZSL short PSL 1 frame, 7.74ms ISO50, wall peak 399; regular PSL 1 frame, 9.56ms ISO107, peak 966. No saturated wall samples in either.
- Enhanced short 8ms ISO71, wall peak 533; 19 regular 11.89ms ISO84, wall peaks 887–914.
- Largest connected JPEG near-white wall area (all RGB >=250): 290,145 pixels ZSL, zero Enhanced in that pair. Do not confuse this display-domain measure with physical RAW saturation.

182 confirmed same numerical values before/after RAW10 packing for all 14,548,992 sampled pixels. This rules out errors in the sampled CFA phase, not all other CFA phases, stride interpretation, remosaic or native processing. ZSL had ~305,935 / 300,596 near-white connected pixels with and without X96 noise scaling, both Enhanced images zero in that scene. Original frame classification in Java was preserved; matching or submission success does NOT prove native fusion acceptance/weighting. Short and regular PSL RAWs do contain useful highlights.

183 normalized largest connected near-white region: 12 MP ZSL 0.587%, 12 MP Enhanced 0.106%, 50 MP normal ZSL 0.834%, reverse 0.741%. Different framing/exposure means reverse's ~11% difference cannot establish causality. 12 MP had legacy RGB stretch, unlike 50 MP.

## 184 device test — owner files received 2026-12-04

Six original JPEGs; x96.txt 2,149 lines, x184_logcat.txt 10,327 rendered lines. Reverse marker was unexpectedly still active for all three 50 MP ZSLs, so baseline means reverse-enabled 184 without measured gyro or physical noise. Same GR/Bento setup. Test is single-shot per condition and not a full regression.

| Shot | Mode | Motion | Full physical noise | Final RGB | Largest connected near-white wall area (% of whole JPEG) |
|---|---|---|---|---|---:|
| 1 | 50 MP ZSL, reverse | off | off | 8192x6144 | 0.768 |
| 2 | 50 MP ZSL, reverse | on | off | 8192x6144 | 0.681 |
| 3 | 50 MP HDR+e | not injected | off | 8192x6144 | 0.179 |
| 4 | 50 MP ZSL, reverse | on | on | 8192x6144 | 0.712 |
| 5 | Clean 12 MP ZSL | off | off | 4080x3064 | 0.457 |
| 6 | Clean 12 MP HDR+e | off | off | 4080x3064 | 0.386 |

112/112 RAW callbacks in four 50 MP captures; 71/71 matched payloads (3×17 ZSL + 20 Enhanced); 51/51 ZSL native physical TCR joins. Two 12 MP legacy-hook bypass logs. Pure-white pixels in selected lamp region were 305,500 baseline, 220,405 gyro, 53,549 gyro+physical noise. Near-white wall area remains large; no convincing recovery of wall texture; varying ET/ISO/framing prevents causal attribution of small differences. Clean 12 MP control still loses highlights, although 50 MP ZSL is worse. Clean does not mean stock LMC/Pixel: XML, port tuning, sharpness fallback and other modifications remain.

### 184 implemented code and exact markers

- Motion: x96_motion184.txt. Lila.L queries gyro provider by physical timestamp/ET/skew; Lppj/Lpph/Lppi implement actual Google SensorManager ring. Extra main-camera 50 MP opt-in client starts on open/resume and closes on stop/switch. Verify Camera2 REALTIME; query TS-5ms through TS+ET+skew+5ms; copy pooled samples synchronously; require finite XYZ, strictly increasing timestamps, >=2 samples and complete interval coverage; otherwise retain original vector. FrameMetadata.F receives GyroSampleVector. Attached 34/34 measured vectors in B/C, 987 total entries (23–30 per frame). Native consumption unverified.
- Sharpness: Limw.onRescore -> Liik.b/Llsp.b(timestamp); previous mixed valid/missing cache path substituted -10 for missing. 184 preserves incoming native score per missing entry, including mixed-cache cases; applies across capture modes, native input may itself be unknown. This is NOT measurement registration. Native setter/registration not established. Do not copy old cache measurements.
- Physical noise: x96_physical_noise184.txt. Ltbt.w originally invoked Lmod/deeznutz/NoiseMODELer.BuildNoisePairs then X96 multiplier. 184 optional bypass only for matched main ZSL where four input pairs equal actual physical CaptureResult.SENSOR_NOISE_PROFILE; otherwise normal pipeline. 17/17 bypass logs in C. This does not change native static noise model min ISO. Default ZSL scaling S×0.38/O×0.22; Enhanced S×0.5/O×0.5 unchanged.
- 12 MP clean control: x96_clean12_184.txt bypasses X96_123 legacy RGB defringe/stretch only; both tests confirmed. 50 MP already bypasses it.
- ISO audit: Ltbt.u picks vendor float ISO range if present, otherwise standard Camera2 sensitivity; Ltbt.x calls StaticMetadata_iso_range_set. Selected main [50.0,1600.0] equals HAL. ISO audit does not explain native TetModel 0.3.
- Native TCR: X96_182 NATIVE_TCR physicalTS=... originalTS=... uses matching physical result on main ZSL path. 183 audits original/physical Live HDR metadata; absence must remain absence unless native semantics verified.
- Reverse: x96_reverse183.txt; requires at least 15 eligible matching reference frames; REVERSE_READY/REVERSE_PICK. Do not assume marker absent; verify log.
- Keep x96_replay177.txt for replay tests. Older x96_raw_probe181.txt enables RAW16 and RAW10 probes in 182+ (sparse 512×384, one CFA phase, raw numeric values not normal image brightness). x96_noise_zsl182.txt bypasses only X96 noise scale, not port model. Remove old markers unless specifically testing. Marker state cached per process: force-stop/reopen after any change.

## Native errors still open (observed in 183 logcat, not reconfirmed in 184)

1. **TetModel validation**: tet_model.cc:91 "TetModel::model[0]::overall_gain (0.300000) must be >= 1"; tuning.cc:1081 "GetPayloadBurstTetModel: Validation of TetModel failed". Six reported waypoints (ET ms, overall gain): (0,0.3), (8,1), (8,4), (100,40), (100,256), (99999,256). Need trace producer in native tuning/port config, including actual serialized parameters and per-mode defaults. The main static ISO range is already correct. Correct source configuration after demonstrating native semantics, not a blind clamp/validator patch. Separate warning: native noise model min ISO 22.026432 vs expected 50; not fixed by per-frame noise bypass.
2. **Sharpness registration**: shot_process.cc:759/767 unknown sharpness score and measurement for both short and regular PSL replacement timestamps (183 suffixes 462341178 and 659062310). Java cache unavailable for all 15 reference replacement timestamps; native 3A debug also reported payload did not contain base frame timestamp. Need trace timestamp identity and real measurement registration, not fabricate scores or assign unrelated originals. 184 only fixes fallback. Native frame acceptance/fusion weights unknown.
3. **Motion**: 183 reported 15 missing gyro warnings during reverse ZSL. 184 has attached actual samples; native consumer not yet verified. Verify whether original frame registry uses another timestamp; correlate physical timestamp, FrameMetadata and native diagnostics.
4. **Viewfinder exposure**: native warning viewfinder_short_tet=0.000 ms vs overall ISP TET=117.600 ms (100% relative error). Ltbt.z Live HDR vendor fields absent in 183 audit; no reliable equivalent has been established. Need trace missing value to actual producer/native AE state; do not substitute short PSL request TET or unrelated physical TET. Investigate coordinate/clock/reference identity at same time.
5. **Rendering/fusion**: native ShadowLevelMatching warned that 1.15x rolloff gain required to reach shadow target causes midtones/highlights to desaturate and lose local contrast. This is a warning, not proof of root cause. Determine whether short/regular PSL frames are accepted, registered, aligned and utilized by Bento, and whether loss occurs during fusion vs final tone rendering. Native HDR ratio cap previously bypassed; do not revisit arbitrary cap unless evidence supports it.

## X96_185 plan (not implemented)

First obtain useful native logs; last x184_logcat.txt contained zero libgcam entries (cause unknown; possible log buffer turnover/filter or logging configuration). Do not treat absence as proof errors were fixed. Collect immediately after a single capture, or stream filtered log to file while taking it:
```sh
logcat -d -v threadtime -s libgcam:V X96:V AndroidRuntime:E > /sdcard/Download/x185_logcat.txt
```
If native tag still absent, check native log level, process PID and available buffers; optionally use logcat -b all with same filters and include CAM_* or specifically identified native tags. Use short individual tests; logcat -c only if owner chooses to clear diagnostic history. Do not publish raw logs (can contain unrelated app/device data).

Priority 1: compare original unmodified LMC 9.6 on same phone/XML (12 MP ZSL and Enhanced) with clean 184 controls, fixed framing/lighting (TV off), capture order documented. Original LMC APK supplied privately; no need to modify it. Establish whether issue inherited from the port/config vs introduced by replay. Clean 184 alone cannot prove stock Google behavior.

Priority 2: trace native GetPayloadBurstTetModel invalid first waypoint through real configuration/tuning construction; verify min ISO separately. Identify source class/method/offset and expected units before change. Audit viewfinder short TET and exposure metadata consistency, no invented fields. Preserve current exposure request and physical matching unless native request actually demands different behavior.

Priority 3: trace actual native sharpness measurement registration and reference timestamp consistency. Establish how original 12 MP frames are scored; use real measurements from replacement frames if callable and suitable, or explicitly report unsupported. Verify 184 gyro in native logs and native acceptance of both PSLs; compare warnings with baseline. Continue to investigate RAW sensor vs post-merge/render stages using evidence already gathered, not repeated blind exposure tests.

Priority 4: after isolating a specific correction, test one change at a time (same framing, same mode/XML, repeat shots). Track RAW callbacks, join counts, TCR, physical gyro, native warnings, JPEG clipping and motion artifacts. Once stable, full regression GR/ER/SR, both modes, both lenses and repeated shot/switch/AF, EXIF, key40 reset, memory and speed. Enhanced must remain working. Do not promote experimental marker settings to default without owner test.

## Reference logs to look for

X96_147 PLAN_VECTOR / PLAN_FRAME / FRAME_MAP; X96_177 NATIVE_SLOT / SLOT_REFERENCE_MATCH / SLOT_PSL_REGULAR; X96_176 ZSL_SHORT_MATCH; X96_180 exact recapture markers; X96_179 RETRY/CAPTURE_FAILED/BUFFER_LOST/SEQUENCE_COMPLETED; X96_181 BLACK_POLICY/LEVELS/RAW_PROBE; X96_182 NATIVE_TCR/PACKED_PROBE; X96_183 REVERSE_READY/REVERSE_PICK and vendor audit; X96_184 NATIVE_STATIC_ISO_RANGE / MOTION attached measured samples / PHYSICAL_NOISE bypassed / 12MP RGB legacy hook bypass; X96_177 RGB_BYPASS; X96_163 EXIF_PHYSICAL. Correlate by sensor timestamp and generation rather than relying on interleaved log order. Some generic SENSOR_RESULT summaries refer to the common planned exposure, not the specific short request; inspect AF_RAW per request and CBACK for exact physical truth.

## State at handoff

Working: physical frame acquisition and recovery, replay matching, black lock ZSL, sampled RAW10 packing, physical TCR substitution, reverse ordering option, actual gyro attachment, full noise bypass option and clean 12 MP bypass. Unresolved: ZSL highlight reconstruction; native sharpness registration, native TetModel and static noise min ISO, missing viewfinder short TET, native consumption of measured motion, native fusion weighting/acceptance, exact pre-shutter temporal reconstruction, Enhanced black-lock compliance, full 184 regression. 185 is a plan, not a built APK. No unsupported claim of 100% native compliance.
