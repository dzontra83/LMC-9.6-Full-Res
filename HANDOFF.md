# Hand-off — Xenius-FullRes (current state 2026-11-30, build P387)

Read this first when continuing in a new chat. This file is the **current state only**; the full per-build log
(P148 … P382C, every bug and log finding) is in [`history/CHANGELOG.md`](history/CHANGELOG.md).

## The project
GCam port **Xenius** (LMC 8.3, package `com.meitu.xenius135a01`) patched for the **vivo X300 Ultra** to shoot
**50 MP and 25 MP through HDR+** (native quad sensor mode, own ER remosaic, GCam merges or our own pre-merge).
Patching is done **without apktool/smali**: Python edits the dex bytecode in place and generates an extra
`classes3.dex` (helper `TemporalBinning` + small classes) and a native `lib/arm64-v8a/libtbin.so`.

## Workflow rules (agreed with the owner)
- Always answer in **English**.
- Builds are **unsigned**; the owner signs with his **K13** key. Names `XENIUS_P<nnn>_UNSIGNED.apk`; log build
  `XENIUS_P<nnn>L_UNSIGNED.apk` (`TBLOG=1`, writes `merge.txt`, which the owner sends back).
- **Push to GitHub `main` only when the owner says "Push".**
- **Never commit vivo / SCAMERA model files or code.** No J0qZ files, no APKs, no third-party (e.g. MSL) code in the repo.
- Credits: **Ed (RawR)** — ER Detail remosaic (GPL-3.0 port, with permission) and the NTRL tone; ideas (ring, night
  key, focus lock, noise). **Ray** — only the handheld 1/50 s idea. No other third-party code.
- Never skip or disable the merge (no memory guard); fewer frames rather than no merge.
- The owner tests on the phone (12 GB X300 Ultra) and sends `merge.txt`, photo zips, screenshots.

## Build (current: rebuild/P387)
Base **`XENIUS_P174B_UNSIGNED.apk`** is not in the repo — ask the owner to upload it.
```bash
cd rebuild/P387
export PYTHONPATH=../../tools/dex
BRM=1 OISB=off SETTLE=200 SETTLEN=500 python3 build_p387.py XENIUS_P174B_UNSIGNED.apk XENIUS_P387_UNSIGNED.apk
BRM=1 OISB=off SETTLE=200 SETTLEN=500 TBLOG=1 python3 build_p387.py XENIUS_P174B_UNSIGNED.apk XENIUS_P387L_UNSIGNED.apk
```
- libtbin.so must be built with `-DBRM=1 -DPM_COPYONLY=0` (rebuild/P387/BUILD_SO.txt); the APK env `BRM=1`.
- P384..P384E: auto QSC, 25 MP crash fixes (no pre-merge from arrival ER, deferred burst begin, no pre-arm while the
  merge runs), 25 MP anti-ringing, hue-preserving highlight knee. P385: burst remosaic (50 MP dropped: GCam must get
  different frames). P386 = burst remosaic for 25 MP ER only. P387 = + calibrated noise model. Dump build: env TBDUMP=1 + libtbin_dump.so (-DTBDUMPQ).
- New build: copy `rebuild/P387` to `rebuild/P<next>`, rename the script (sed the version), change, build.
- P383 = P382C byte for byte (cleanup only). Older build folders were pruned 2026-11-29; they are in git history.
- `libtbin.so` is prebuilt from `tbin.c` (freestanding: no libc/libm, no malloc on the phone); clang line in
  `rebuild/P387/BUILD_SO.txt`. Host tests: `test_quad.c`, `tp288.c`, `test_merge/`, `tools/analysis/{bandsT,ghost}.py`.

## Tooling
- `tools/dex/dex.py` (reader / disassembler), `dexpatch.py` (code-item editor, relocation), `xasm.py` (shared:
  `DexGen`/`A` generator for classes3, `S` in-place assembler, `mid`/`sid`/`fix_hdr`, `fix_outs`, `iter_insns`,
  `find`, `rebuild_apk`), `probe_scan.py`. `tools/hdrp_decode.py IMG.jpg [--full]` decodes GCam's HDR+ makernote.
- **const/4 holds only −8..7.** Both assemblers assert it at build time now (it broke P381 PACE 12 and P382B shift 8).
  Use `c16` for anything larger.
- No new strings can be added to classes.dex; reuse existing ones (props keys like `'TBHEQ'` live in classes3).
- Registers are hand-allocated; there is no verifier here. A VerifyError disables the whole helper (app behaves like
  plain GCam, log has only `noise model scaled` lines) or, for the `getWidth` class loaded at UI start, crashes at launch.
- Cross-dex calls: `Class.forName("getWidth").newInstance()` is a Comparator; `compare(arg, null)` dispatches by
  argument type (Integer codes, SimpleDateFormat, Float = night key, `Lljm` = gain lever, String, Image, Class objects
  for package-private callers — never `instance-of` a package-private class: IllegalAccessError).

## Pipeline (what P387 does)
- **Modes**: RES button 12 / 50 / 25 MP (profile per mode in `/LMC8.3/XML/auto/`), remosaic button ER / SR.
- **50 MP request**: key40 (`VivoCameraManager.getInstance().setValue(40,1)`, set **before** openCamera) + vendor keys
  on every request (ai_highresolution 1, ultra_highresolution 0, is_ProRaw_on 2, echo.mode 2, scenery.subfunction 5,
  session.uiSwitch_state 2). RAW16 only (RAW10 quad frames are empty).
- **Pacing**: single full-size requests, one sent per arrival, **12 in flight** (`PACE`, P381B); warm-up ramp sends
  the burst at once. Full-size reader runs on its own HandlerThread (P372), not the main looper.
- **ZSL (50 MP)**: pre-arm at shutter touch-down (`ShutterButton.performShutterButtonDown`, click ignored if `'TBPRE'`
  < 2 s), abortCaptures, our 50 MP burst, **ER at arrival** on the `TBER` thread (map `'TBERM'` Image -> state; payload
  gets the pool buffer), settle 200 ms / night 500 ms, then GCam (Sabre) merges our frames (P373).
  Exposure: viewfinder + ISO cap / night key; **zslEC** (P382C) cuts only the part above GCam's target
  (`'TBSEC'` = 256 x 2^off, target = request TET x k/256).
- **25 MP ER**: no arrival ER; the payload's first frame runs our pre-merge as a **burst remosaic** (real quad samples
  of all frames gathered onto the reference grid after LK + affine alignment, sigma 0.3, ER(ref) prior 0.3), then
  demosaic -> Lanczos-3 (anti-ringing) -> remosaic. 25 MP SR: copy mode. HDR+E at 25 MP does not work.
- **Auto QSC**: main / tele quad sub-pixel gains estimated on the first 3 frames per process, reused.
- **Noise model** (P387, calibrated ISO 50-6400, tools/analysis/noise): vivo's SENSOR_NOISE_PROFILE is ~3x the real
  50 MP raw noise. GCam-merge path (50 MP ZSL / HDR+E) S x0.30, O x0.10 (NZS50 / NZO50); own merge (25 MP) S x0.07,
  O x0.065 (NZS / NZO), times the night scale as before.
- **HDR+E (50 MP)**: plan read at `Llej.f` (GCam captureBurst), held on `LTBHq` until our burst is ready (`'TBHEQ'` =
  pending). Frames at GCam's planned exposure within our caps; **P375 gain lever** in `compare(Lljm)` tells GCam
  gain x k/256 so it brightens to its plan (only when k < 250). Viewfinder poke when the HAL holds the last frame
  (after the first arrival, max 4).
- **12 MP HDR+E**: stock GCam; `Llej.f` sets `pref_hdrnet_key` = request count (K13 payload loop in `Ldvm.p` stops
  after that many frames, default 5).
- **Other**: GCam's ProcessReaper off; video AF + centre region; face-detection switch; file tag (`_ER_J83`);
  shutter ring; XML loader on LMC's Aperture slot; watchdog; 10 ms exposure steps.

## vivo HAL facts (do not re-test)
- **No repeating full-size request**: the pipeline stalls and the viewfinder freezes until a lens switch (P376).
  So no true 50 MP ZSL, and MSL-style acquisition (repeating RAW stream + 25-frame burst) cannot work here.
- The HAL holds the last full-size request until another request arrives -> viewfinder poke.
- 6 in flight with arrival-only pacing left the sensor idle every 6 frames; 10 sent at once as `captureBurst` fails.
- Viewfinder surfaces on still requests -> every frame fails (mixed sensor pixel modes).
- GCam renormalises brightness from frame metadata: only the per-frame reported gain moves the final brightness.

## Tone (owner's LMC config, not in the build)
RawR NTRL curve as Manual curve, all five curves:
0, .015, .047, .1048, .1737, .2581, .3477, .4307, .5055, .5744, .635, .690, .740, .785, .825, .860, .890

## 9.6 track — current build X96_135 (2026-12-01)
- `rebuild/X96_135` on `LMC9_6_Release_1_Fix2_Snapcam.apk` (not in the repo, ask the owner):
  `cd rebuild/X96_135; python3 build_x96_135.py <LMC9_6 apk> XENIUS_X96_135_UNSIGNED.apk` (needs rebuild/P352, P149A, P149B, P163, tools/dex).
- Modes (LMC swipe-down panel, pref quick_save): ER / SR = CFA Auto, RAW16, merge 1. GR (rear, 50 MP) = CFA 5 "Auto -> Quad"
  (decided per camera in Ltbt.x via X96SM), RAW10, forced merge 3, Sabre MTK fix off (RamPatcher.NoiseModelLock runs at app
  start, before any camera is open: "no camera yet" counts as rear).
- Noise model: merge 3, HDR+e (every mode) and dark ZSL S x0.5 O x0.5; merge 1 ZSL x0.30 / x0.10.
- Front: used from the 12 MP mode only (owner). LMC's per-lens sensor id gives the front the main camera's sensor id, so GCam
  processes it with the main camera's static metadata (4080x3064, main CFA): front frames go to GCam as an X96K crop view
  4080x3064 from x 1. In 50 MP mode that metadata is 8192x6144 -> GCam crash; the fix (front's own metadata + Lila.b hook)
  is in rebuild/X96_133, not used.
- Camera id being opened: System property X96CAM ("open" hook). X96K40 holds an Integer (never compare with "1").

## 9.6 track (older notes)
`rebuild/X96_090` on `LMC9_6_Release_1_Fix2_Snapcam.apk` (not in the repo); needs `rebuild/P352`, `P149A`, `P149B`,
`P163`, `tools/dex`. Notes: [`rebuild/HANDOFF.md`](rebuild/HANDOFF.md). The owner's 9.6 XMLs are in `rebuild/`.

## 2026-11-30 findings (P388 / P389 / X96_091, all tests; P387 stays current)
- 50 MP colour speckle (green / magenta dots on plaster, 3-6x 9.6) is made in GCam 8.3 after the merge:
  - merged DNGs have Gr/Gb 0.999 and a quad residual < 1 %;
  - SR (vivo HW remosaic) shows it too;
  - per-frame auto QSC (P389) changed nothing.
- Fix = XML chroma NR `lib_ChromaDenoise` 0.75: speckle at 9.6's level, detail kept.
  - Encoding: `MOVZ x8` double, 0.75 = `08FDE7D2`.
- P388 (BRM chroma pass): rejected by the owner (softer).
- X96_091 (9.6): ZSL at the PSL plan (x1.0) and P387 noise model in 50 MP ZSL (ghosting).
  - Raw exposure now matches 8.3; 9.6 JPEGs are darker by its tone mapping only.
- X200 Ultra port: see [`X200U_HANDOFF.md`](X200U_HANDOFF.md).

## Next: X96_136 — dark-scene AF / AE hold (planned 2026-12-01, not built)
- Owner video (night, bright light source in frame): the viewfinder brightness pumps every 1-2 s while the phone barely
  moves, and focus blurs / sharpens in step -> exposure jumps change the AF contrast and retrigger the AF scan.
- Plan (viewfinder request hook):
  1. Log per frame: CONTROL_AF_STATE, LENS_FOCUS_DISTANCE, CONTROL_AE_STATE, exposure time, ISO (diagnosis first).
  2. Dark gate: viewfinder TET >= 33 ms and ISO >= ~1600.
  3. Dark + AF focused -> CONTROL_AF_MODE_OFF at the reported focus distance and CONTROL_AE_LOCK (Ed's focus-lock idea);
     release on tap, CONTROL_AF_SCENE_CHANGE_DETECTED or after a few seconds.
  4. Dark: CONTINUOUS_VIDEO instead of CONTINUOUS_PICTURE; centre ~30% CONTROL_AF_REGIONS and CONTROL_AE_REGIONS.
- Needed from the owner: an x96 log from a session showing the spike (+ video).

## Open items
- Shooting again while the 25 MP pre-merge runs (GCam ignores the shutter until it ends).
- Occasional "Failed to load metadata for Camera 5" right after a RES switch (app recovers).
- If ZSL ghosts: noise model x0.5 for ZSL (known fix from 9.6, not built).
