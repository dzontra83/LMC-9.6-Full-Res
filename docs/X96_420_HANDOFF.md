# X96 420 handoff — 2026-12-18

## Baseline and scope
Owner confirms build 420 manual exposure works. Preserve 404 AF temperature correction ON, 390 GCam-first OFF, Smart AF removed, and the existing cold-start and preview improvements. Do not regress GR1/GR3, Bento, full-resolution capture or rootless operation. See X96_405_HANDOFF.md and X96_NOISE_PLAN.md for earlier investigations. This update is documentation only; no APKs or unverified source changes.

## Manual exposure regression
The automatic 1/30 s policy must never override explicit manual shutter/ISO. Build 420 owner-tested fix keeps the policy on auto only. Manual UI maximum is ISO 3200 (owner observation), not a physical sensor gain limit. Latest app log at 1797616073668 records MANUAL SS request ns=9999999 ISO=3200 and POLICY_REQUEST with the same values, despite GCam's initial still request 16666667 ns ISO 250. Verify delivered RAW metadata independently for every test. Preserve manual priority in future AE changes.

## Gain research
Existing measured stock Pro results in X96_NOISE_PLAN.md:
- Main IMX09E: analog gain register conversion 16384/(16384-r), cap approximately 91.02x (r=16204), equivalent ISO ~9100 at base ISO100; above cap ISP gain increases. 
- Tele S5KHPE: analog register /32; 128x observed in stock Pro and driver limit 256x in auto (do not confuse configured limit with achieved gain).
- ISO50 and ISO100 share unity analog gain in the earlier stock test.
- Latest root traces: IMX09E 6821/6821 events, SHA256 e794d89065795d547262ba3db38d26f25fb7a7d40cd5f6f50beaa963fd31675c; S5KHPE 3583/3583, SHA256 4556c3b11032263dd8cccf491a35355fda98404bc755218419cc4a879b179688. Both Dec 18 2026.
- IMX09E trace limit maxbits=0x4056c00000000000 (double 91.0), example req=0x41055558, ag=0x4105455e, areg=14417, dg=0x3f800000 (1), dreg=256, isp=0x3f800f58.
- S5KHPE limit maxbits=0x4070000000000000 (double 256), example req=0x41312e45, ag=0x41310000 (11.0625), areg=354, dg=0x3f800000, dreg=256, isp=0x3f802176. cfg16=0x4060000000000000 (128). Decode req/ag/dg/isp as IEEE754 float32; cfg fields and limit as float64. Do not assume cfg fields' semantic names without disassembly.
- Suspected GCam analog ceilings ISO1600 main / ISO800 tele are NOT demonstrated physical limits. Separate camera2 characteristics, app/XML limits, GCam internal analog/digital split, actual sensor registers and ISP residual gain. Manual selector ceiling 3200 is a separate UI constraint.
- Root traces need per-frame correlation with RAW capture timestamps and embedded GCam JPEG shot metadata before asserting exact GCam gain split. Full latest trace aggregates not independently recomputed in this handoff.

## Noise model
Keep S and O multipliers at 1.0 for controlled baseline unless deliberately testing a single change. Latest manual log records GR1 noise 1.0 O x1.0. At ISO3200 manual request the X96_266 stock profile was logged with requestedISO=null and first channel S=9.748212178237736e-4, O=3.514196350806742e-6. This is a potential metadata/profile-selection mismatch, not proof of the final Sabre model. Earlier ISO1600 logs show substantially different stock profiles even at same requested ISO (e.g. first channel S=0.021494733169674873 O=0.00047502151574008167 vs S=0.01194548700004816 O=0.00015006714966148138); check lens/mode and frame context before comparing. Use actual per-frame delivered gain, not preview ISO or planned exposure. Preserve existing X96_NOISE_PLAN.md methodology, including RAW flat-field measurement and embedded JPEG shotlog comparison. No calibrated replacement coefficients established here.

## Root test workflow and next action
Use temporary root, SELinux enforcing, no permanent vendor edits. Existing scripts research/X96_418/X96_Gain_Probe.sh and X96_DCG_Probe.sh; inspect scripts before running, verify binary hashes/offsets against device. Use isolated trace instances, clean up only own probes. Force-stop org.codeaurora.snapcam after marker changes. One test at a time, matched lighting, fixed shutter, main then tele; manual ISO 100/200/400/800/1600/3200 where selectable. Collect x96.txt, original JPEGs with embedded metadata, and gain trace. Correlate boot timestamps, requested/delivered ISO/ET, sensor analog register, digital/ISP gain and GCam per-frame analog/digital gain and S/O. Above UI ceiling use controlled auto tests rather than modifying limits speculatively. DCG and external TC/UW require separate validation. For noise calibration collect flat-field RAWs using x96_rawdump214_on.txt and remove marker afterward; use tools/analysis/noise/noise_vs_gain.py and iso_series_fit.py as described in noise plan.

## Carry-over
AF temperature fix 404 is baseline; earlier PDAF zero-confidence and hunting investigations are historical, not a reason to reintroduce Smart AF. Cold-start fix and shutter/preview improvements are owner-reported working; preserve the implementation in current source. Earlier vendor crash at libvcf_session.so buildOLInfo+4032 (0x191978) is historical. Do not treat historical workaround as proof of universal crash immunity. No new APK or firmware modifications in this handoff.
