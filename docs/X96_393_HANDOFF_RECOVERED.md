# X96_393 recovery handoff — 2026-12-17

## Status and provenance
Latest reported build is 393, not a fully recovered source baseline. This handoff reconstructs prior conversation reports and log excerpts; exact build scripts, APK hashes, source patches and full MSL disassembly were not available for this commit. Do not claim a reproducible 393 build from this document. Main README still identifies 382; leave its reproducible baseline unchanged until source is recovered. No APK or proprietary binaries included.

## Build history
- 384: AF comparison found 175 final frames with unchanged 0.000671 D. Investigated forced AF_MODE=3 vs native continuous-picture mode 4. Prior AF handoff reportedly committed as 057411cb5fc437e445e087e4d907bf8f3ec7cd09.
- 385: native AF behavior investigation; inherited by 388. Intermediate 386–387 exact changes not recovered.
- 388: ID3 RAW50 restored, stand-in disabled on ID3, inherited 385 AF, NO WARMUP. Reported genuine 8192x6144 RAW, 60 merged frames across three photos, GR1/GR3 saves, 97.95% PASSIVE_FOCUSED, zero AF scans. Removal of four preview vendor overrides improved AF; exact keys must be recovered from source.
- 389: exact changes not recovered.
- 390: GCam-first standard HDR+ trial on ID3, RAW probe opt-in, pick timings. Preserve first RAW50 alone, six-request pacing, shutter protection, low GPU priority, workload splitting and frame count. RAW_PROBE previously cost about 1.3 seconds per 20-frame shot. 11 host tests reported passing. Regression: reversed Bento timestamp matching caused 26 RAW frames per shot, second burst and freeze.
- 391: first still slot for GCam-first Bento.
- 392: ID3 retained RAW cue.
- 393: wrapper pressure guard/adaptive RAW buffer management; 22/22 host tests reported passing. Preserves GR1 correction, GPU settings, AF, frame counts and 32-buffer limit. Exact source and rollback artifacts need recovery.

## Device feedback and open regression
GR3 described by owner as perfect/smooth. GR1 improved but repeated shots still took about two seconds from shutter to capture. Artifacts returned in later tests. Do not equate successful save or host tests with image-quality pass. Logs include FRAME_MAP, RAW/GCam joins, NATIVE_TCR, BENTO_ULTRA, HOT_QUAD and AF/AE metadata. GR1 uses quad RAW16 to GCam Sabre with quad CFA, active wrapper/HAL stride retention. Example exposure 29,999,993 ns ISO 393.
Temporary A/B switch x96_gr1merge240_off.txt disables X96_240 merge shader rewrite; remove after testing and force-stop/reopen. Not a production fix.

## MSL R240 comparison and proposed 394
Owner supplied MSL_GCam_3.28_Shimae_R240_Experimental.apk. Prior analysis reported optimized 3x3 Quad Bayer correction with four packed texture-cell fetches and reuse, versus Xenius 393 5x5 up to 25 reads. This is a reported finding, not independently reverified here. 393 reportedly has an experimental 3x3 switch; exact name not recovered.
Proposed 394: retain 393 buffer management and optimize GR1 only. Verify shader semantics, CFA phase, texture packing, edge handling, precision, and output against original correction before replacing it. Do not blindly copy proprietary code. Keep GR3, ER/SR, 12 MP, AF, frame counts and exposure unchanged. No 394 build confirmed.

## Test plan
1. Recover exact 393 parent APK, patch, build script, hashes, test reports and rollback. Compare repository tree with recovered files.
2. Reproduce 393 and verify exact changed entries; run host tests.
3. Controlled GR1 A/B with same scene, exposure, lens, frame count and library; compare correction on/off and optimized candidate. Inspect artifacts, detail, color and latency.
4. Record cold first shot and repeated shots, shutter-to-capture, frame joins, duplicate bursts, wrapper pressure, session recovery, AF state and processing duration. Compare GR3 and 12 MP controls.
5. Regression-test all lenses, low light, portrait/landscape, ER/SR, DCG, teleconverter where applicable. No automatic 12 MP fallback for 50 MP capture.

## Optional root-assisted research
Owner is on X300 Ultra Global Android 17. Temporary root discussed but not confirmed installed or working; Play Protect blocked Shark-en installation. Root is not a Xenius runtime requirement. Exact Global compatibility and APK trust remain unverified. Prefer read-only camera configuration and metadata diagnostics, no persistent firmware or SELinux modifications. Do not treat root as a solution to Google's internal GR1 shader issue.

## Next action
Recover actual 393 source artifacts before promoting README or building 394. Keep all existing repository files intact. This commit is documentation only.
