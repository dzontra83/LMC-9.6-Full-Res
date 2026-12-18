# X96_305 handoff — 2026-12-10 — X300 Ultra main-camera AF

## Current state
- Exact X96_292 is the capture reference; owner reports portrait AF is 100% fine and 12 MP works. Landscape 50 MP sometimes shows visible focus excursions. Keep 292 as rollback for this experiment; 289 remains earlier provisional image-quality fallback.
- Latest experimental build is 305 (unsigned, owner signs). Parent exact 292 SHA256 066512167adfae2c554e86ddc48025e14c8598698e13c7401518d5b9edb48fa4. Full 305 APK SHA256 4e405dd82c862d58999752ca54e87fda400f27932ba7d425ffbfd2cb80fd8afe. DEX patch ZIP SHA256 396983e833b5634199ed99322fbf26ddc8c90ce6630845617766b7a6ff5556fc. Source archive SHA256 3176016f2692c1af908cbab50b557dae04ce0fa7922b00257ced9dc14208cf8f.
- 305 changes only classes5.dex, with all 2562 other entries byte-identical to 292. The source and validation scripts are in [rebuild/X96_305](../rebuild/X96_305/). Use exact 292 APK, not the old full source baseline 281. The 305 APK and small replacement DEX are in the owner's Xenius Builds Library, not in this public repo. All 293–305 original source archives are preserved under rebuild/X96_<number>/; earlier sources are in ZIP form with build scripts, helpers, README and tests.
- 305 static validation passed (CRC, entry comparison/alignment, checksum, 12 modified DEX methods, control flow and invoke bounds); no Android runtime or device test of 305 yet. Do not label stable or assert AF fixed.

## Experimental option
Experimental -> RAW50 preview gate switch (305, first shot) -> Done (existing restart flow). Default OFF. Preference x96x_x96_gate305_ui, only 1 enables; old x96_304_gate_switch.txt ignored. OFF preserves 292 capture behavior, with diagnostic logging. ON uses 304's exact 292 dual-stream capture architecture:
1. Configure main ID3 with key40=1 and 8192x6144 RAW50 reader in dual-stream session.
2. Original 282/292 discarded warmup (per-camera 30 s cooldown). Arm only on matching current reader/session and verified idle 8192x6144 image; close it before gate change.
3. key40=0 during preview. At first actual fire150 shutter restore gate=1, verify readback, then original burst. Keep gate enabled through retries and subsequent shots; normal exit reset. Never close gate while GCam may request replacement RAWs. Read back key1 before and after gate writes, never modify it or key33.
4. Main only; no changes to AF algorithm, sensor mode, exposure, GR/SR/ER/HDR+, native libs or other lenses. Gate query includes original 200 ms delay. If warmup skipped or verification fails the experiment doesn't arm. If gate restore fails, do not submit experimental RAW50 burst.

## History — including unsuccessful approaches
| Build | Change | Outcome / caveat |
|---|---|---|
| 293 | Remove six preview vendor keys from post-configuration builder, leave session and capture intact; full logs | Rejected: owner reported AF worsened in portrait and landscape. Clearing request keys cannot prove clearing inherited HAL settings. |
| 294 | key40=0 before main dual-stream configuration; restore at shutter, no warmup | Rejected: main black viewfinder/onConfigureFailed, tele fine. Do not ship or assume RAW50 can configure with key40 off. |
| 295 | Standalone close/reopen stock -> RAW50-only -> stock | Stock recovery worked; RAW50 image timeout. No reliable still callback distinction in this version. |
| 296 | Standalone forced mode 3, independent result and buffer callbacks | Startup failure reported; cause not confirmed. Static checks did not guarantee ART validity. |
| 297 | Smaller 295-based recovery probe with crash logging, force [3] on session and still | Startup problem reported in thread; later probe log configured RAW50-only but no image/completion/failure before timeout. Do not call this working capture. |
| 298 | Dual RAW12+RAW50 comparison, RAW50-only no forced mode / [3] controls | First dual RAW50 capture timed out, device close not confirmed; later cases not established. |
| 299 | Real GCam 292 with optional gate-only/no-warmup markers and full AF trace | Baseline recorded large AF excursion despite no explicit trigger. Not a demonstrated fix. |
| 300 | Standalone AF isolation A stock, B gate-only, D dual, C dual+warmup | A settled near infinity; B showed small repeated movements with key40 on; D larger excursion ~0.76 D; C fatal camera error 4 after warmup submission. |
| 301 | Standalone timing/keys/output matrix A/B/E/D/H/J/F/G | One full run, one failed permission run. A and H stable at 0.0006710193 D; enabling gate after stock session was configured (H) did not induce movement; J enabling before configuration did. Dual G with gate off failed. Suggests configuration-time effects; does not prove actual RAW50 delivery. No reliable orientation comparison. |
| 302 | Standalone A same-device reconfigure, B close/reopen, C dual live gate | Two sets: A/B both timeout; C fatal camera error 4 at still; stock recovery succeeded, no actual RAW50 delivery. C preview after gate off was stable in these tests. |
| 303 | Standalone RAW50-only controls K3/K4 forced mode [3]/[4] before transitions | Both configured and submitted, neither result nor image; A/B/C skipped. Global key1=2, key33=2, key40=1 in this probe, versus key1=1 in actual GCam 304. Do not blindly force key1. |
| 304 | Exact 292 GCam warmup and capture; marker enables one-shot gate switching | Initial log did not arm experiment (marker/cooldown issue). Second run successfully verified warmup, gate off, gate on at shutter and actual RAW50 delivery; two full-res outputs. Not conclusively an AF fix. |
| 305 | Move 304 marker to Experimental UI preference; default OFF | Built and statically validated. Device checkbox, startup and ON/OFF comparison pending. |

## Evidence and interpretation
- 299 trace: reported ~5.174 D excursion; no explicit AF triggers. Metadata is not a direct measure of image sharpness or user-visible hunting.
- 300–303 standalone Camera2 requests are approximations of GCam, not the proprietary capture pipeline. They never established a verified RAW50 capture. No JPEG/HDR+ processing, pixel fidelity, or physical orientation validation. A failed standalone probe must not be interpreted as failure of actual GCam's already working RAW50 path.
- 303 bytecode inspection of actual 299/292 fire150 shows main forceSensorMode is int[]{3} in normal GR/ER burst; main warmInner282 uses int[]{4}; SR may omit. Do not confuse this with X200U-specific key types or assume either forced mode alone solves standalone delivery. Global key1 readback differs between standalone and GCam; actual 304 held key1=1.
- 304 activated run: at 1796917742047 verified idle warmup, 1796917742249 preview key40 off readback 0, 1796917791211 shutter key40 on readback 1 (about 49 s). Original GCam RAW50 path produced 43 received RAW50 frame records, 34 EXIF-input records, two full-resolution RGB outputs and two JPEG EXIF callbacks; no logged fatal camera error. Exit gate reset. Counts are log records, not independent optical or saved-file checks.
- During the gate-off interval 1313 preview result records, ~54.9% reported moving, max reported ~5.183 D, no explicit AF trigger. Final ~9 s/162 frames stable at 0.0006710193 D. User reported **no visible hunting** in this run. Scene/phone motion, orientation changes and low-light contrast confound the trace. Do not equate lens movement or reciprocal diopters with measured blur. Earlier assistant characterized this too strongly as an AF failure; optical behavior remains inconclusive.
- Live gate change is feasible in actual GCam for one first shot per session; repeating per-shot gate cycles are NOT validated. No reason to abandon 304/305 before matched visual tests. No exposure or merge tuning in this AF branch.

## Next device test (priority)
Sign/install 305 with same certificate. Delete old marker (ignored) and old x96.txt. Set Experimental option OFF, Done/restart; ensure warmup cooldown elapsed. Main ID3 50 MP GR, hold same static distant detailed building in daylight, 20–30 s landscape, then ONE shot. Save log and JPEG/dimensions and note visible blur/spikes, subject and orientation. Repeat ON after force-stop and >=35 s from previous warmup with same scene and settings. For ON confirm X96_305 warmup armed / preview key40 off readback=0 / shutter key40 on readback=1 / actual 8192x6144 frames and output, not just output dimensions (fallback can upscale). Repeat portrait and 12 MP reference without changing AF overrides. If no arm, verify cooldown, readbacks and checkbox preference before interpreting. Record tap-focus separately. Low light is useful for diagnostics but cannot establish optical AF accuracy.
If matched ON/OFF tests show no improvement, consider native continuous-picture AF (mode 4) vs existing video override (mode 3) and warmup on/off on exact 292, individually, without artificial focus locks, clamps or extra triggers. Preserve portrait behavior. Keep actual working burst recipe and HDR+ frame ownership unchanged. Do not repeat unproven standalone RAW50-only experiments unless a genuine working control is established.

## Rebuild
Extract source ZIP or use unpacked 305 scripts:
```sh
cd rebuild/X96_305
python3 build305.py /path/to/XENIUS_X96_292_UNSIGNED.apk /path/to/XENIUS_X96_305_UNSIGNED.apk
python3 test305.py
```
See README305.md for exact menu flow, DEX patch option and caveats. No proprietary APK/DEX/native blobs or raw user logs are committed; historical archives contain source only. Log findings here are diagnostic summaries.
