# X96_152 — Main-camera VIDEO AF experiment + full diagnostics
Base: X96_151, device-tested capture pipeline. Only classes5.dex changed. Unsigned; sign as usual.

## AF experiment
- Default: main camera ID3 only, normal-light state m=0, preview/ZSL intent, idle AF and AE precapture triggers, original AF mode 4 and empty/zero-weight AF region -> mode 3 (CONTINUOUS_VIDEO). Existing low-light hold logic, other cameras, weighted focus regions, explicit START/CANCEL, manual/AUTO/OFF modes preserved. This does not suppress triggers or add an infinity lock; those would risk blocking user taps or normal refocusing without evidence. GCam internal AF logic still expects its original mode; device behavior must be tested. The mode override is not landscape-only because display rotation does not reliably describe physical orientation in a portrait-locked app.
- A/B switch: create an empty file Download/x96_af_picture.txt, then force-stop and reopen GCam to return to 151 AF policy. Delete marker and force-stop/reopen to test VIDEO. The setting is checked at camera open. Check `X96_152 AF experiment=...` to confirm which mode is selected; file visibility may depend on Android storage permissions. `AF_OVERRIDE` records each eligible override; `AF_FRAME` confirms the actual request and HAL result.
- `AF_REQ`: every rear-camera GCam request-builder hook, original request tag, capture intent, AF mode, AF/AE triggers, AF/AE regions, crop, requested focus distance, OIS mode, Android configuration orientation and display rotation (0/1/2/3). Orientation is NOT a physical attitude sensor; unavailable values explicitly logged. This traces builder requests, not necessarily every HAL submission.
- `AF_FRAME`: each observed preview result without 151's 100ms/change throttle, request tag/mode/trigger/focus distance, actual AF state/mode, lens state and distance, sensor timestamp, AE state/exposure/ISO, OIS mode. The existing 151 AF_VF and AF_RAW remain. Extra synchronous text logging may increase overhead; use short diagnostic sessions. OIS mode does not measure actual OIS movement.
- RAW50 request builder, bracketing, metadata, burst isolation, ZSL ordering, GR/SR/ER and image tuning are unchanged in source. Preview AF can indirectly affect capture focus. No claim that AF hunting is fixed before device testing.

## Verification
123 methods passed local approximate type-flow and outs_size scans; 2,561 APK entries verified; classes5.dex only changed. helper_gen.py byte-identical to 151. No Android runtime test. SHA256 a7c46b263e72fbdf92e139b7b181a8e5d28680fb60ff0529a9414be7e62d1822.

## Test
Clear Download/x96.txt; keep XML and Auto shutter unchanged. Main camera, 50MP, same distant subject, portrait 10s then landscape 20s, no touches, note any automatic focus circles/spikes. Send log, video if issue persists. Repeat with marker file for baseline and a separate log. Verify ordinary tap focus/near-to-far focus and one HDR+E/ZSL shot. If VIDEO causes problems, marker restores baseline; keep 151 APK as backup.

## Rebuild
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python helper_gen.py classes5_152.dex
python tyck.py classes5_152.dex
python build_x96_152.py /path/to/X96_151.apk /path/to/output.apk
