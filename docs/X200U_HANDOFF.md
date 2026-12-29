# Hand-off — vivo X200 Ultra (X200U) port investigation (state 2026-11-30)

> **State 29 Dec 2026: [X200U_V3_0](../rebuild/X200U_V3_0/README_X200U_V3_0.md)**, sent 27 Dec, not run on a phone yet. The whole X300 Ultra build 499 with this phone's own way to its 50 MP frames (a session with nothing beside them); 50 MP only, three lenses, no DCG. The last build that ran is V2.6.
> To test: a photo with each lens in GR1 and HDR+ Enhanced, SR on the 35 mm, two photos right after each other, then `x96.txt`. Open: lowest ISO of its sensors (the OPPO needed one, X9U_024); 500, 501, 505, 507, 514, 515 are not in this line. Settings file: `tools/xml_port.py`. Everything below is older.

Separate from the X300 Ultra work in [`HANDOFF.md`](../archive/docs/HANDOFF_2026-12-04.md). The project rules from that file apply here too:
- Answer in English.
- Builds are unsigned (the owner signs with K13).
- Push only when the owner says "Push".
- No vivo / SCAMERA files, no J0qZ files, no APKs, no third-party code in the repo.
- Credit Ed (RawR) for anything that comes from his work.

> **Update 2026-12-11: builds exist.** V1 (RAW-only session test: 11/11 12-frame bursts, preview restored) and V2
> (first HDR+ integration, built from X96_174 + 281 sources, see `rebuild/X200U_V2_1/v2_source/`). V2 on the phone
> produced only 13 MP photos: ART rejected class `X2Switch` (VerifyError, missing check-cast) so the X200U path never ran.
> **V2.1** fixes that one instruction — [README](../rebuild/X200U_V2_1/README_X200U_V21.md). V2.1 on device: session switch
> and 17-frame burst submitted, then capture failed (libtbin.so would not load: outline-atomics helpers) and the app crashed
> (executor shut down too early). **V2.2** fixes both (+ the same load problem in libx96cfa187.so).
> **V2.2 WORKS (owner, 2026-12-11 21:28, log x96_2):** main 50 MP — keys → RAW-only session → 17/17 frames copied in
> 1.5 s → viewfinder restored → 17 exact result joins → HDR+ → 50 MP JPEG (~28 s shot-to-file). 3 JPEGs saved (2× main,
> 1× tele), no crash.
> **All three lenses confirmed (log x96_3, 21:32):** main ×2, tele (camera 5), UW (camera 4) — each 17/17 frames copied
> in ~1.4 s, viewfinder restored ~0.7 s later, JPEG written, no errors. V2.2 is the X200U reference build.
> **V2.3:** tele RAW geometry 8160×6144 (was reported as 8192 incl. 32 padding columns); main/UW 8192×6144 unchanged.
> **V2.3 failed on device** (tele: GCam `CheckPayloadBaseFrameSize` 8192 vs 8160 → no JPEG). **V2.4:** copied tele frames report width 8160 (`X2w`), main/UW 8192 — see README_X200U_V21 V2.4. **V2.4 confirmed by the tester (2026-12-12); X200U work parked at V2.4.**
> Still to confirm main/UW active array from probe v1 files.
>
> **Next (new session): merge the X200U path into the X300 line (324) — one app, phone model picks the path.**
> Plan: extend reloc306 to import the X2* classes (from x200_switch_v21_gen.py output) into the 324 helper; hook
> click/observe/closed/take as V2 does; gate on Build.MODEL V2454*; patched libtbin/libx96cfa187 approach not needed on
> the 324 libs (324 libx96cfa187 has no outline-atomic imports) but libtbin x2copy/x2release must be added. Then X200U
> calibration from test shots (main/tele/UW, dark, landscape AF), executor cleanup (V2.2 leaks one idle thread per shot),
> stall watchdog for the session switch. X300 fixes 310/312/313/323 do not apply as-is (V2 bursts before GCam's replay;
> no X300 keys sent).

**Status (2026-11-30): investigation done, no X200U Xenius build exists yet.** The full-size RAW recipe is known and confirmed on
a tester's phone (he runs RawR at 50 MP). The next step is the session-switch test build (see the end of this file).

## The phone
- Model V2454A, device PD2454, build PD2454B_A_17.2.13.4.W10.
- Snapdragon 8 Elite (SM8750), Qualcomm CamX HAL (`vendor_qti`). Android 17 (SDK 37), vendor partition Android 15.
- Sensors (props):

  | Sensor | Camera |
  |---|---|
  | imx06c (LYT-818) | main |
  | imx06c_wide (LYT-818) | ultrawide |
  | s5khp9sp (HP9) | tele |
  | s5khp9sp_external | tele with teleconverter |
  | s5kjn1 | front |
  | nova327, gc1 | auxiliary sensors |

- RAW is 10-bit: black 64, white 1023. Colour order:
  - Main / ultrawide RAW: BGGR (ultrawide RGGB).
  - 50 MP quad frames: BGGR block order.

## Camera IDs (dumpsys + probe v1)

| ID | What | Binned RAW16 | Full sensor | Notes |
|---|---|---|---|---|
| 0 | logical (4 + 3) | 4096x3072 | – | public, API1 |
| 1 | front JN1 | 4080x3072 | 8160x6144 | public |
| 2 | logical (4 + 3 + 5) | 4096x3072 | – | |
| 3 | main 35 mm f/1.69 | 4096x3072 | 8192x6144 | |
| 4 | ultrawide 14 mm f/2.0 | 4096x3072 | 8192x6144 | |
| 5 | tele 85 mm HP9 f/2.27 | 4080x3072, 4048x3040 | 16320x12288 | |
| 6 / 7 | mono / small aux | – | – | API1 public |
| 8 | tele with converter | as 5 | 16320x12288 | |
| 9 | logical (4 + 3 + 8) | 4096x3072 | – | |

- `getCameraIdList()` returns only `[0, 1]`, but **any app can read and open 0–9 by ID** (probe v1, plain package
  name).
- Standard Camera2 offers no full-size stream at all:
  - no `streamConfigurationMapMaximumResolution`;
  - no ULTRA_HIGH_RESOLUTION capability;
  - `getKeys()` shows no vendor keys.
- **The package name does not matter.** Probe v1 ran as four package names: the `vendor.camera.fullsize.packagelist`
  benchmark names `com.xsoftstudio.androtics` and `com.feisu.cpujkds`, `com.finalwire.aida64`, and a control name.
  All four saw identical characteristics. The Meitu-name trick is not needed.

## Full-size recipe (from Ed's RawR, profile `vivo_x200_ultra`, verified by him on V2454DA)
Our tester runs RawR at 50 MP on his V2454A, so the recipe works there too.

1. **Gate**: vivo key40 = 1 before `openCamera`, held until the device has closed.
   - Same reflection as on the X300: `android.hardware.vivocamera.VivoCameraManager.getInstance()`,
     `setValue(40, 1)`, then `getInfo(40)` to read it back.
   - Restore the previous value afterwards.
2. **Viewfinder**: binned 12 MP RAW16 / normal streams. Main 4080x3064, tele 4080x3072.
3. **Still**: RAW16 full-size output with `vivo.control.forceSensorMode` (int32) **on the still request only**.
   No session-level key is needed on the X200U.

   | RawR lens | Camera | Still size | forceSensorMode | Data |
   |---|---|---|---|---|
   | H14 ultrawide 50 MP | 4 | 8192x6144 | 0 | Bayer |
   | Q35 main 50 MP | 3 | 8192x6144 | 4 | 2x2 quad -> remosaic |
   | Q85 tele 50 MP | 5 | 8160x6144 | 1 | 2x2 quad -> remosaic (levels dynamic) |
   | F85 tele 200 MP | 5 | 16320x12288 | 0 | 4x4 cells (RawR reduces to 50 MP Bayer) |

   These rows match the HAL sensor-mode table in dumpsys:
   - main: modes 0 / 4 / 12 = 8192x6144;
   - tele: mode 0 = 16320x12288, mode 1 = 8160x6144@24.
4. **Separate photo session** (`separatePhotoSession`): the X200U HAL fails as soon as a full-size output is
   configured beside the viewfinder.
   - Stills get their own session, then the viewfinder session comes back (about 1 s per switch).
   - On the X300 the full-size reader sits in the viewfinder session; that does NOT work here.
5. **`keepTemplateEntries`**: never clear the request template's entries. Clearing them loses the camera on the first
   viewfinder frame.
6. **Main quad calibration**: the main's quad sub-pixels differ by up to ±11 % towards the corners, depending on
   focus. Out of focus, the 2x2 phase-detect halves are also shifted (about 6 px on close focus).
   - RawR handles this with `photoPhaseFit`: a gain field (quadratic plus 32x24 residual) and a disparity correction.
   - It is used only on the X200U quad lenses; RawR's X300 profile gets HAL-remosaiced Bayer instead.
   - Our auto QSC is the 32x24 grid only. Using Ed's gain field / disparity code needs his OK, as for the ER port.

## Plan for a GCam (Xenius) port
What carries over:
- the key40 gate;
- 12 MP viewfinder plus our own 50 MP burst handed to GCam (the X300 "ZSL" is already a burst after the shutter
  touch);
- ER remosaic, noise model hook, XML / profile system.

What's new or different:
- **The session switch at the shutter.**
  - Close GCam's viewfinder session.
  - Open a stills-only session (RAW16 full-size reader, forceSensorMode on each still) and take the burst.
  - Rebuild GCam's viewfinder session with its own surfaces. We already intercept GCam's output list at session
    build (X96 `Lpmz.d` / 8.3 equivalent).
  - GCam must not treat the closed session as an error.
  - Lock AE / AF from the viewfinder before the switch.
  - Cost: about 2 s of frozen viewfinder per 50 MP shot.
- **Per phone:**
  - camera IDs and forceSensorMode rows;
  - BGGR in ER (X300 = RGGB);
  - keepTemplateEntries;
  - drop all X300-only vendor keys and HAL workarounds;
  - noise calibration and colour;
  - burst pacing and in-flight limits must be re-found by testing.

**First test build (next step):** on shutter, switch to a stills session, take ONE 50 MP main frame (camera 3,
8192x6144, forceSensorMode 4) and save a raw crop. Then switch back to GCam's viewfinder. Pass = GCam keeps working
over several shots. After that comes the normal build-and-test loop (burst, ER, merge, tuning).

## Tools
`tools/x200u_probe/`: probe v1 generator (`mkprobe.py`, `axmlw.py`, `GUIDE.md`). It is a hand-assembled ~3 KB APK
(DexGen) that writes every camera's characteristics to `Download/x200probe_<package>.txt`. Build:
`python3 mkprobe.py` (needs `tools/dex`) -> four unsigned APKs (different package names).

Probe v2 (forced capture attempts) was started and dropped once RawR's recipe was known.

**Probe v2 (2026-12-07, `mkprobe2.py`, `GUIDE2.md`)**: does the X200U give the 50 MP quad RAW in the viewfinder's
session (X300 way, no session switch)? 12 tests on main (camera 3, 8192x6144, forceSensorMode 4) and tele (camera 5,
8160x6144, mode 1): RawR's separate-photo-session baseline, then viewfinder + full-size RAW in one session with key 40,
key 33 = 2 (RawR's `vivoFullSizeVcf`), forceSensorMode as a session parameter, a GPU_DATA_BUFFER reader and a binned
RAW16 viewfinder. Logs configure / frames / still timing, a 2x2-quad test and corner means, saves 512x512 centre crops.
Build: `python3 mkprobe2.py` -> `X200PROBE2_UNSIGNED.apk` (package com.xenius.camprobe2).
Result (tester 11:07, V2454A PD2454B_A_17.2.13.4.W10): photo-only session with a CPU-readable 50 MP RAW16 reader
-> onConfigureFailed in 2 ms; the same with GPU_DATA_BUFFER -> configured in 191 ms, 8192x6144 still in 304 ms (no
pixel check possible). After that every open of camera 3 / 5 failed ('unknown device') to the end of the run, so the
one-session tests never ran. Keys at start: key1=2 key33=2 key40=0; key33 read -1 after the first 50 MP session.

**Probe v3 (`mkprobe3.py`, `native/x200p.c`, `GUIDE3.md`)**: all 50 MP readers GPU_DATA_BUFFER; pixel check by
locking the HardwareBuffer for CPU in libx200p.so (quad test, corner means, 512x512 crop; host-tested on synthetic
Bayer / quad data); gate given back only after onClosed; waits up to 20 s for the camera to be listed again before each
test; one-session tests first (main T1-T5, tele T7-T8), photo-only controls T6 / T9. Package com.xenius.camprobe3.

## Data received (not in the repo)
- The owner sent `dumpsys media.camera` (UTF-16), `getprop`, and the `/odm/etc/camera` + `/vendor/etc/camera`
  listing.
- Notable props:
  - `vendor.camera.fullsize.packagelist` (benchmark apps);
  - `vendor.camera.aux.packagelist` (vivo apps);
  - `persist.vendor.camera.sensor0..6`.
- RawR source (`rawr-debug.zip`, the owner's copy of Ed's repo): profiles in
  `app/src/main/cpp/camera/profiles/vivo_x200_ultra.json`, details in `docs/vivo-fullres.md`.

## Probe v4 result (2026-12-07 22:04, tester's V2454A)
- **Main (camera 3, 8192×6144, `forceSensorMode`=4): a valid 2×2 quad.**
  - Exposure is normal: auto 10 ms, ISO 222; the centre is about 280 DN and the corners about 170 (vignetting);
    nothing is clipped.
  - Inside each 2×2 block the pixels differ by about 3 %, and neighbouring blocks differ by about 2.5×.
  - Manual 10 ms / ISO 100 is honoured.
  - The camera works beside the viewfinder (37 viewfinder frames in 1.5 s, still in 482 ms) and in a photo-only
    session.
  - The v3 "all 1023" centre was a bright scene, not bad data.
- **Without the `forceSensorMode` key, no 8192×6144 frame arrives at all** (T4: none within 8 s).
- Tele (camera 5, 8160×6144, mode 1): quad again, auto 11 ms, ISO 800.
- Recipe confirmed for both lenses:
  - set key40=1 before opening the camera;
  - put `vivo.control.forceSensorMode` (main 4, tele 1) **on the still request only**;
  - use a RAW16 8192×6144 / 8160×6144 reader with GPU_DATA_BUFFER usage;
  - a 1920×1440 viewfinder in the same session is fine.
- Still open before a port:
  1. 50 MP burst capability (HDR+ needs 12–30 frames: timing and memory);
  2. whether `Image.getPlanes()` reads the GPU_DATA_BUFFER frame (the probes lock the HardwareBuffer natively);
  3. the UW camera.

## Probe v5 result (2026-12-07 22:23)
- **Main burst: works.** All 12 of 12 frames arrived held open: the first at 603 ms, then one every ~40 ms (all in
  1.0 s). Free memory went 7766 → 6989 MB with 12 held (about 65 MB each counted).
- **Tele burst (8160×6144, mode 1): stalled.** Only 3 of 12 arrived (603 / 684 / 724 ms), then nothing within 20 s.
- **UW burst (camera 4, mode 0): stalled the same way.** 4 of 12 arrived.
  - Likely cause: a small HAL buffer pool for those streams while the frames are held.
  - To test next: release or copy each frame at once, and log `onCaptureFailed`.
- **Java `Image.getPlanes()` works on every lens.**
  - Main: row stride 16384, centre mean 274, the same as native.
  - Tele: row stride 16320 (8160 px, no padding), mean 260, the same as native.
  - UW: mean 299, the same as native.
  - So the port can read frames the way the X300U build does; no native lock is needed.
- **UW mode 0 = full-resolution Bayer, already remosaiced by the HAL.** It has a clean 2-pixel CFA period
  (phases 291 / 378 / 378 / 146) and no 2×2 quad structure, like SR on the X300U, and it isn't upscaled.
- Main and tele: 2×2 quad confirmed again. The tele is perfectly even inside each block; the main's blocks differ
  by about 3 %, which our auto-QSC handles.

## Probe v6 result (2026-12-08 10:50)
- Every burst stalled: tele 6 / 2 / 4, UW 4 / 4, main 4 of 12, with `onCaptureFailed` (reason 0) for 1–5 frames.
  The main had managed 12/12 in v5.
- Closing each frame on arrival didn't help, and neither did no viewfinder (T3). Free memory was 5.5–6.4 GB.
- The only complete burst (v5 T1) and the best v6 burst (T1, 6 frames) were each the first test of their run, the
  only tests with vivo key 33 = 2. The camera resets it to -1 after the first 50 MP session.
- Probe v7 (`tools/x200u_probe/mkprobe7.py`, `GUIDE7.md`) sets key 33 = 2 before every test, with one main control
  without it.

## Probe v7 result (2026-12-08 11:26)
- **T1 main with key 33 = 2: 12/12**, no failures (567–970 ms).
- **Every later test stalled:**
  - T2 main without key 33: 4 frames.
  - Tele with key 33: 3 and 3 frames.
  - UW with key 33: 5 frames.
  - Main with key 33, held: 5 frames.
- So key 33 is not the cause. The camera was unlisted for 12 s after T1.
- **Pattern:** only the first 50 MP session of a run completes a burst (v5 T1, v7 T1).
- **Probe v8** (`mkprobe8.py`, `GUIDE8.md`; A = main first, B = `ORDER=tele`, tele first) fires 3 bursts per
  session.

## Probe v8 result (2026-12-08 11:53)
- **Even the first session failed:** A main 4/12, B tele 3/12.
- **A stalled burst closes the session:** the next burst threw "Session has been closed".
- **Keys at start were key1=0 key33=-1.** The good first sessions (v5, v7) started with key1=2/1 and key33=2, the
  state the vivo camera leaves behind.
- **Probe v9** (`mkprobe9.py`, `GUIDE9.md`) dumps every vivo key 0–127 before and after each session and sets key 1
  (2 / 1). The owner runs it once cold (after a reboot) and once warm (after a vivo-camera 50 MP photo).

## Logcat 2026-12-08 18:05 (RawR + probe v9)
- **RawR took 20/20 50 MP frames** on the X200U, 33 ms apart.
- **Its recipe:**
  1. 12 MP viewfinder with key1=1, key33=2, key40=1.
  2. On the shutter, the viewfinder session is closed and a separate photo session is configured: RAW16
     8192x6144 only, maxImages 4, GPU_DATA_BUFFER.
  3. `forceSensorMode` 4 is set as a session parameter and on the request.
  4. Still requests: AE off, AF off, 24.8 ms at ISO 472, frame duration 33.3 ms.
  5. One 20-request burst; each frame is copied (~10 ms) and released at once.
- vivo's camera HAL logs nothing to logcat.
- **Probe v10** (`mkprobe10.py`, `GUIDE10.md`) runs that recipe on main / tele / UW and drops one ingredient at a time
  on the main.

## Probe v10 + logcat 18:16 (2026-12-08)

- All six v10 tests got 1-4 frames, then 3+ "capture failed reason=0" and a 20 s wait.
- The logcat shows why: the vendor camera HAL (`vendor.qti.camera.provider-service_64`) aborts in
  `CamX::CNodeImpl::PostPipelineCreate()` (ubsan out-of-bounds, via `DeferPipelineCreate`) about 5 ms after the 50 MP
  session is configured, in every test. The v9 bursts in the 18:02 logcat crashed the same way. The earlier "stalls
  after 2-9 frames" were most likely this crash too.
- RawR never triggers it. Its photo session holds the RAW16 8192x6144 stream only; ours also held a 640x480 YUV stream.
  RawR also runs a 12 MP viewfinder session (RAW16 4096x3072 + YUV 320x240) before the photo session.
- Probe v11 (`tools/x200u_probe/mkprobe11.py`, GUIDE11.md): RAW16-only 50 MP session, a variant with the 12 MP viewfinder
  session first, tele/UW, and the RAW+YUV setup as a control.

## Probe v11 result (2026-12-08 18:56): SOLVED

- RAW16-only 50 MP session: 12/12 frames, 0 failures, no HAL crash on main (T1, T5), main after a 12 MP viewfinder
  session (T2), tele (T3) and UW (T4). Frames ~40 ms apart (~25 fps).
- Control T6 (RAW16 + 640x480 YUV in the same session): 6 frames, then the HAL abort in PostPipelineCreate (logcat
  18:56:57.535), the only crash of the run.
- Cause: ANY extra stream next to the 50 MP RAW16 stream crashes the vivo/CamX HAL. Port rule: on the shutter, close the
  viewfinder session and open a photo session with the 50 MP RAW16 reader ONLY (GPU_DATA_BUFFER usage), key1=1 key33=2
  key40=1, forceSensorMode (main 4, tele 1, UW 0) as session parameter and on the request; then reopen the viewfinder.
