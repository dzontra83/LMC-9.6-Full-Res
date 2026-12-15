# Hand-off — X96_265 (state 2026-12-07 21:15)

> **Superseded 2026-12-10:** read [X96_290_HANDOFF.md](X96_290_HANDOFF.md) for the latest APK, X96_289 fallback, post-281 history and remaining stability tests. The original notes below are retained as historical evidence.

Read this first when continuing in a new chat. It supersedes [X96_240_HANDOFF.md](X96_240_HANDOFF.md), which is kept
for the history of 240–250. Per-build notes are in [`rebuild/history/`](../rebuild/history/) (`X96_NNN.md`). The
switches are listed in [`rebuild/X96_265/MARKERS.md`](../rebuild/X96_265/MARKERS.md).

## Project in one paragraph
This is an LMC 9.6 GCam port for the **vivo X300 Ultra** (V2547A, SM8850, Android 17) that shoots **50 MP through
HDR+**. There are four 50 MP modes in the panel's mode list:

| Mode | What it does |
|---|---|
| **ER** | quad RAW remosaiced by Ed's (RawR) Detail port before GCam |
| **SR** | vivo-remosaiced Bayer |
| **GR3** | quad RAW to GCam as RAW10, merge 3 |
| **GR1** | quad RAW16 to GCam's Sabre merge, with our quad-corrected shaders |

Patching is done without apktool: Python edits the DEX bytecode in place, and a hand assembler generates the helper
DEX `classes5.dex`. Two native libs come with it: `libtbin.so` (ER remosaic, pre-merge, finish steps, GPU ER) and
`libx96cfa187.so` (GL hooks, Sabre quad shaders, night NR, WB).

## Rules agreed with the owner
- Answer in **English**.
- Builds are **unsigned**; the owner signs them. Output name: `XENIUS_X96_NNN_UNSIGNED.apk`.
- The owner gave standing permission to push:
  - push with `git push -q origin HEAD:main`;
  - afterwards run `git remote set-url origin https://github.com/dzontra83/LMC-9.6-Full-Res` (the repo moved).
- **Never commit:**
  - APKs, keys, logs, photos;
  - vivo / J0qZ libraries, `.so` and `.dex` files;
  - MSL code, or GCam's extracted GLSL.
- When using `git add -A`, unstage these from the build folder: `classes*.dex`, `libtbin.so`, `libx96cfa187.so`,
  `rebuilt_174.apk`. Simpler: add only the paths you mean.
- Credits:
  - **Ed / RawR** code is GPL-3.0 (`rebuild/X96_265/LICENSE-RAWR`); tbin is GPL-3.0.
  - MSL, Ray and juhana are credited for **ideas only**. No MSL code.
- Commit messages end with:
  - `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
  - `Claude-Session: …`
- Owner preferences:
  - GCam's look, and fewer frames rather than losing the merge.
  - Keep 30 frames where it is safe.
  - Don't touch tele exposure unless asked.
- Don't build blind on guessed specs: probe first (the owner agreed: "fair enough").
- `git reset --hard` is blocked by the session's command check. Undo folder moves with `git mv`.

> **Update 2026-12-08 15:20:** current build **X96_281**. 280 device-confirmed in ZSL and HDR+e (blown-out area /3-4 with highlight priority). 281: no ON/OFF flapping (OFF after 3 low samples and >= 3 s ON), HDR+e -1.3 EV. test_281.py 25 checks.
>
> **Update 2026-12-08 15:10:** current build **X96_280**. 279 device-confirmed (switch on/off + restart works). 280: highlight priority also in HDR+e (-1.0 EV with a clipped lamp, else HDR+e untouched).
>
> **Update 2026-12-08 15:00:** current build **X96_279**. 278 device-confirmed (shot EV -1.36/-1.7 with a lamp). The EV offset only updates when GCam re-asks for the AE spec, so 279 restarts the camera when the Experimental checklist is closed after a change. test_279.py 17 checks.
>
> **Update 2026-12-08 14:45:** current build **X96_278**: opt-in highlight priority (RawR approach per the X200U owner: darker frames, tone-mapped up). 276 highlight rebuild looked wrong on the phone (left off, txt only). X200U: owner asked for adb logcat of probe v9 + one RawR 50 MP shot (RawR bursts work on his phone).
>
> **Update 2026-12-08 14:15:** current build **X96_277**: Experimental list trimmed to auto WB (250) and RAW dump (214); other switches by txt only (old app ticks ignored).
>
> **Update 2026-12-08 14:05:** current build **X96_276**: opt-in highlight colour rebuild (tbin/hl276.h, N.hl; x96_hl276_on.txt or the Experimental list) on GR frames and ER quad input. Host test on the 11:22 lamp dump: core B/G 0.75 -> 0.31. X200U: v9 again shows only the first 50 MP session of a run completing a burst; waiting for the second (warm/cold) run.
>
> **Update 2026-12-08 13:05:** current build **X96_275**. Owner wants every colour correction off by default: 250 automatic WB (grey ER portrait in front of an orange curtain) and 213 shadow tint are now opt-in (x96_wb250_auto.txt, x96_tint213_on.txt). New Experimental button in the 50 MP mode dialog: checklist of the colour switches + RAW dump, stored as LMC prefs x96x_<marker>; marker153 = file OR pref. 270 CCM / 271 black stay on.
>
> **Update 2026-12-08 09:45:** current build **X96_274**. 273 device result: no crash, stand-in built; but the failed shot froze ~20 s (4 s wait per frame) and the picture came out magenta/blotchy (likely forced Bento boosting a stand-in planned as ultrashort). 274 returns stand-ins at once. Failure pattern so far: first shot of a new process / right after quick restarts (09:27 after a LOW_MEMORY kill, tele).
>
> **Update 2026-12-08 09:30:** current build **X96_273** (`rebuild/X96_273`). Crashes 08:52 / 09:01 (log a64be1b5): after a failed 50 MP burst (HAL fatal error 4 / HAL stall) GCam read 12 MP stand-ins as 8192x6144 and ran off the buffer (tombstones: same pc, fault one page past FWK_EXT_32_4080x3064). 273 hands GCam a 50 MP stand-in (12 MP doubled into quad layout, N.u + X96U). Open: why the HAL fails on some first shots after quick restarts. JWB note: WB offset sets a fixed warm target (1.0 ~2700 K) and most of the strength; intensity scales it linearly (strength = intensity x weight(offset) x 0.05).
>
> **Update 2026-12-08 07:50:** current build **X96_272** (`rebuild/X96_272`). Colour settled at 271 (owner: acceptable). New problem: a 50 MP burst sometimes delivers nothing (first shot, also after a clean force stop); 12 MP stand-ins in GR1 then crash GCam natively. 272 resubmits the burst once after 2 s. Still open: a safe stand-in (12 MP frame enlarged 2x into a 50 MP quad buffer) and the cause of the stall.
>
> **Update 2026-12-08 07:20:** current build **X96_271** (`rebuild/X96_271`). Colour: owner keeps the look "in the middle" (between stock and RawR). 270 matrix change had no effect (GCam uses its own calibration). 271 gives GCam black 64 for 50 MP frames (`x96_black271_off.txt`) against the orange ER / GR3 shadows, and logs the camera's dynamic black / white levels.
>
> **Update 2026-12-08 07:05:** current build **X96_270** (`rebuild/X96_270`): 50 MP frames had an identity COLOR_CORRECTION_TRANSFORM, now they get the 12 MP frame's matrix (`x96_ccm270_off.txt`); black is exactly 64 (covered-lens dump), so the ER black estimate is off (`x96_blfix270_on.txt`). Waiting for the owner's A/B against the vivo stock camera.
>
> **Update 2026-12-08 06:55:** current build **X96_269** (folder `rebuild/X96_269`): colour diagnosis. RAW is warm, the green-yellow comes from GCam colour processing; 269 logs the colour matrices. Next: render the RAW dumps with the logged gains and matrix, plus a covered-lens dump for the true black. 268 tint removal is opt-in.
>
> **Update 2026-12-07 22:45:** current build is **X96_267** = 266 + ZSL noise profile scaled to the 50 MP frame ISO (default on, `x96_noiseiso267_off.txt`); see `rebuild/X96_267/README.md`. Folder is now `rebuild/X96_267`. X200U: probe v6 sent, results pending (continue tomorrow).
>
> **Update 2026-12-07 21:55:** current build is **X96_266** = 265 + stock noise profile logged once per shot (`rebuild/X96_266/README.md` has the first ISO noise fit and the next-series instructions; script `tools/analysis/noise/iso_series_fit.py`). The noise-model work replaces open item 3. Paths below say X96_265: the folder is now `rebuild/X96_266`.

## Current build: X96_265 (HEAD b6268f8 + docs 1cace02, 4f0182c)
- Helper `helper_gen.py` hash `fb34c86009f3`; helper DEX `classes5_265.dex` `3eee2decf864`, 221 methods.
- The base APK `rebuilt_174.apk` (X96_174, sha256 `6ba7adaf…`) is the owner's file. It sits in the local build
  folder only and is never committed; **ask the owner to upload it** in a new session.
- **265:** 264's `probe161` kept an empty try range, which gave a VerifyError and a crash at start. 265 fixes it.
  `test_265.py` (a try-range validator) now runs in the build next to `tyck.py` / `refck.py`.
- **264:**
  - Spare 50 MP frames are released as soon as GCam has taken all it needs (`spare264`, after `take150`).
  - A big cleanup: about 25 obsolete experiment markers are folded into their defaults, and the 257 warm-up and the
    260 / 262 waits are removed.
- **263:**
  - `fi()` never waits on GCam's shot thread. It is GCam's serial executor; blocking it deadlocked the next shot.
  - The 260 HDR+e frame cut applies only when free memory is below 3000 MB (`x96_framecut263_off.txt` disables it).
- **261:** a crash report saver (reasons 4/5/6 → `Download/x96_crash_<pid>.pb`). The 50 MP warm-up is opt-in
  (`x96_warm257_on.txt`).
- Owner status: 265 starts and shoots. After a dirty install, **swipe the app away once** (the first shots otherwise
  run low on memory).

### Build chain (new build N+1 from N)
```bash
cd rebuild
git mv X96_265 X96_266                       # folder carries the current sources
cp X96_266/README.md history/X96_265.md      # archive the old README
cd X96_266 && git mv build_x96_265.py build_x96_266.py
sed -i 's/classes5_265.dex/classes5_266.dex/; s/into X96_265/into X96_266/' build_x96_266.py   # + patch-list text
# write patch266.py (asserts the previous helper_gen.py hash, rep() edits), then:
python3 patch266.py helper_gen.py
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_266.dex
python3 sysz_run.py build_x96_266.py rebuilt_174.apk /tmp/XENIUS_X96_266_UNSIGNED.apk   # runs tyck / refck / test_265
```
Then update `README.md` (build), `MARKERS.md`, the top-level `README.md` table, and the paths in
`tools/er_gpu/{host_pfin.c,README.md,host_tbin_gpu.c,er_band.py}`. Then commit, push, and send the APK.

Native libs (only when native code changes; commands in `rebuild/history/X96_251.md` / `X96_253.md`):

    clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld \
      -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c
    cd native && python3 gen_x217_glsl.py && clang … -o ../libx96cfa187.so cfa187.c     # see X96_251.md line 67

### Hand-assembler pitfalls (each one cost a build)
- `A()` ops:
  - control: `.L`, `.go`, `.b21`, `.b22`;
  - calls: `.inv`, `.mr`, `.mro`, `.mrw`;
  - constants: `.cs`, `.c4` (−8..7 only), `.c16`;
  - other: `.t21`, `.iof`, `.raw`.
- Method tuples are `(regs, ins, outs, words[, tries])`.
- **A try range of length 0 is rejected by ART** (264). An emptied method must drop its try.
- A trailing `# comment` inside a `rep()` replacement string can comment out the rest of a generated line (262).
- Patches insert CODE after `code_balET254=bal254(True); code_balISO254=bal254(False)`, so newer code comes before
  older definitions. New methods are registered in the big method list next to `crash261`.
- The test interpreter is `test_200.py`. `METHODS[name] = (name, regs, ins, code)`, with code a dict
  pc → (op, a). It doesn't model exceptions. Its step limit is 10000; raise it for long loops.
- GCam threading: `fi()` runs on GCam's serial shot executor (`ila.B` → ldj/ldm/ktx). **Never block there.**
- Frames handed to GCam are held until its merge ends.
- The 50 MP reader: `ImageReader(8192, 6144, RAW_SENSOR, 32, usage 1<<24 GPU_DATA_BUFFER)`, 96 MB per frame,
  10-bit (black 64, white 1023).
- Frame counts:
  - HDR+e: GCam takes exactly X96PSZ frames.
  - ZSL: plan 2, but GCam takes 17 (`max_burst_size`, fixed when the pipeline is created). **No per-shot ZSL frame cut
    is possible.**

## Findings this session (2026-12-07), all pushed

| Topic | Result | Where |
|---|---|---|
| Rawr remosaic update | Rawr's Detail is unchanged since #128/#139, which we already have. The newer #164 gain field, #166 disparity and #169 thin stage were measured on 4 main dumps: small metric gains, no visible gain, artifacts at clipped edges / high ISO, ≥ 1 s CPU. **Not ported.** Open: UW (2×2 OCL), which needs UW dumps | `tools/analysis/rawr_quad_ab/` |
| Sabre "Zero copy not supported … stride(1)" | All 118 errors in 4 logs are **GR1 shots** (the only Sabre mode). GCam gets its own camera frame with its real HardwareBuffer; libgcastartup leaves the RAW16 frame's buffer description empty, so Sabre falls back. Not caused by us; the only lever (reader usage flags) is risky. **Left as is** | `tools/analysis/sabre_zero_copy.md` |
| Oppo X9 Ultra recipe (from Ray / MSL) | Known keys: session-only `com.oplus.is.sdk.camera.package`=1 (byte) and `com.oplus.is.from.extension`=1 (int32); `com.qti.sensorbps.mode_index` int32 (modes 13/5/8/25 for physical cameras 2/3/4/5); `org.quic.camera2.sensormode.info.SensorModeTable`; RAW10 8160×6128 main / 8192×6144 others; white 1023. **No blind build**; it needs a probe on a tester's phone | this file |

### Earlier context still relevant
- Memory:
  - 50 MP bursts are capped by free memory (260 / 263).
  - The 32-slot reader, and frames are released early (264).
  - The owner wants 30 frames kept in ZSL and HDR+e where safe.
- The ER remosaic runs on the GPU by default (252); `tools/er_gpu/README.md` covers the bit-exact checks.
- Sensors:
  - main: LYT-901 200 MP QQBC; 50 MP is a 2×2-binned quad with DCG.
  - tele: HP0 200 MP.
  - UW: LYT-818 50 MP, 2×2 OCL.
- Rawr's X300U profile (D/H/L lenses) is the reference for vendor keys: H lenses use
  `vivo.control.ai_highresolution`=1, ProRaw 2, pro mode 1, scenery 5, ui 74.

## X200 Ultra side track (separate phone, tester's V2454A)
Base doc: [X200U_HANDOFF.md](X200U_HANDOFF.md). Probes live in `tools/x200u_probe/` (`mkprobe*.py`, `native/`,
`GUIDE*.md`).

**Probe v3 results (2026-12-07 21:00):**
- The 50 MP reader must use GPU_DATA_BUFFER; a CPU-readable one is refused. A native lib locks it for reading.
- **Tele (camera 5, 8160×6144, `forceSensorMode`=1):** true **2×2 quad**, and it works **beside the viewfinder**
  (T7: 30 viewfinder frames in 1.5 s, still in 665 ms), as well as photo-only.
- `forceSensorMode` as a **session parameter** gives CAMERA_ERROR (3) every time. Use it **on the still request
  only**.
- VCF (key33=2) makes no difference.
- A binned RAW16 viewfinder next to the 50 MP stream fails to configure.
- **Main (camera 3, 8192×6144, mode 4):** the frame arrives, but the 512×512 centre crop is 1023 in every pixel and
  the corners are near black (65–76). This happened in all three runs, viewfinder or not, so it can't be read yet.

**Probe v4 is built and sent** (`mkprobe4.py`, `native/x200p4.c`, `GUIDE4.md`; APK not committed; commit 4f0182c).
It runs 6 tests:

| T | Test |
|---|---|
| 1 | main mode 4 with AE warm-up on YUV |
| 2 | main manual 10 ms ISO 100 |
| 3 | main beside the viewfinder |
| 4 | main without `forceSensorMode` |
| 5 | main plain |
| 6 | tele reference |

Each test logs the capture result (exposure, ISO, AE state) and whole-frame stats. It saves an 8×8 preview
`x200probe4_T<n>_cam<c>_preview1024x768.raw` (1020×768 for the tele; rows packed, u16 LE) and a best-tile
512×512 crop with the quad test.

**Next:** analyse the owner's v4 output. View the preview with numpy (`reshape(768, pw)`); `prow` is the means.
- If the main frame is a valid quad, an X200U build can use: main mode 4 / tele mode 1 on the still request only,
  key40=1 before open, GPU_DATA_BUFFER reader.
- If the main frame is broken in mode 4, try other sensor modes or Rawr's X200U values (`forceSensorMode` on still,
  `separatePhotoSession`, `keepTemplateEntries`).

## Open items / next steps (priority)
1. **X200U probe v4 results** (owner will send `x200probe4.txt` + `.raw`): decide the main's 50 MP path.
2. **UW remosaic test:** the owner sets `x96_rawdump214_on.txt`, takes close-focus UW ER shots, and sends `X96RAW_*`.
   Run `tools/analysis/rawr_quad_ab` (set the QSC bit and the UW size) to see whether Rawr's #166 disparity helps
   on the 2×2 OCL UW.
3. Optional:
   - an X9 Ultra probe (the recipe above);
   - a noise-model calibration probe.
4. Keep watching `x96.txt` logs for:
   - memory kills (`x96_crash_*.pb`);
   - first-shot freezes;
   - the frame-cut log `X96_260 MEM avail=… HDR+e frames A -> B`.

## Useful local paths (session workspace only, not in the repo)
- Rawr upstream: `/home/claude/upstream/rawr` (GPL-3.0). Re-clone it in a new session if the A/B is needed.
- Owner RAW dumps: `/home/claude/data/z1|z3|z4/X96RAW_*_id3_*.raw16` (main only; re-request them if the workspace is
  gone).
- For RE of GCam: extract `lib/arm64-v8a/libgcastartup.so` and `classes*.dex` from `rebuilt_174.apk`. Then use
  `tools/dex/dex.py` (`Dex`, `.dis`, `.xrefs`) and `llvm-objdump`. Scanners for ADRP+ADD string xrefs and BL targets
  are about 20 lines of Python; see the Sabre note for the addresses.

## State at 2026-12-08 19:00 (end of this session)

- **Latest X300U build: X96_281** (`rebuild/X96_281`, commit 0ade486). Highlight priority (278, Experimental switch,
  off by default) holds without flapping; HDR+e gets -1.3 EV when it is active. Experimental list (LX96E, from the 50 MP
  mode dialog): Auto WB in dark scenes (250), Highlight priority (278), RAW dump (214). Every colour correction is off by
  default.
- **Open item: ER sharpness.** The owner finds ER too sharp. Proposal (not built): ER-only Sabre sharpness x0.8 by
  default plus an Experimental switch, using the existing Sabre table rescale (native t(), sq217/sh219 path). Sharpness
  addresses in J0qZ96x.so: 0x33eac40 (per-ISO coefficient, lib_SharpCoeff_key), 0x33ec11c (global sharpening),
  0x3883a74 (SabreDetail fmov #1.0). The owner has not picked x0.8 or x0.7 yet.
- Rejected: 276 highlight rebuild ("way off"). Bento: forced only in GR3 ZSL; `x96_bento16_on197.txt` is an untested
  -4 EV option.
- X200U: see `docs/X200U_HANDOFF.md` (probe v11 solved the 50 MP burst: RAW16-only photo session).
- Build chain, rules and commit trailer: see the sections above and `rebuild/X96_281/README.md`.
- **Open item: soft first shot (user photo IMG_20261208_125735834, GR1, 6144x8192).** 100% crops look smeared and
  blocky, with no real 50 MP detail: most likely the 273 stand-in (12 MP doubled into the quad layout) was used for the
  first burst after a start. Ideas: save stand-in shots as 12 MP (or tag them in the file name), or discard the
  stand-in once the real 50 MP burst works. Check x96.txt for X96SB273 at that time to confirm.
- **Planned real fix for the first-shot failure (replaces the 273 stand-in; not built):**
  1. Confirm the cause on the X300U first: record a logcat during a failing first 50 MP burst and look for
     `Fatal signal 6` in `vendor.qti.camera.provider` / `CamX::CNodeImpl::PostPipelineCreate`. On the X200U that
     crash happens whenever ANY other stream sits next to the 50 MP RAW16 stream (probe v11).
  2. If it is the same crash: on the shutter, close GCam's viewfinder session, open a photo session with the 50 MP
     RAW16 reader only (session-parameter sensor-mode key), take the burst, hand the frames to GCam, reopen the
     viewfinder. No stand-in, no crash, real 50 MP every time.
  3. If it is not: warm up the HAL with one silent, discarded 50 MP capture when the 50 MP mode opens, so the first
     user burst is never the HAL's first; keep 272's retry; drop the 273 stand-in (or save it as 12 MP, never upscaled).
- Confirmed by the owner (2026-12-08 19:11): on that user's phone ONLY the first shot after opening the camera is soft;
  all later shots are fine. That matches the 273 stand-in (it only covers the first burst after a start). Start with
  fix 3 above (silent discarded 50 MP warm-up capture when the 50 MP mode opens, then drop the stand-in).
- User's x96.txt (2026-12-08, phone clock UTC-3) confirms it: 12:57:37 X96_272 RETRY (no 50 MP frame 2 s into the
  shot), 12:57:38 HAL "fatal error (4)" on camera 3, 12:57:40 X96_273 stand-in -> the soft photo 125735834. The camera
  app had died twice just before (12:57, SIGNALED / EXIT_SELF). Again at 13:02:43: "RETRY failed: Session has been
  closed", then a stand-in. So on his phone the first 50 MP burst after a (re)start triggers a HAL fatal error 4.
- 2026-12-09 logs: HAL fatal error 4 at 15:09:47 (main, camera open 7.2 s) and 15:35:02 (TELE camera 5, open 5.6 s),
  each followed by 272 retry + 273 stand-in. Both on the first 50 MP shot within seconds of opening: the pattern holds
  and is not main-only. A second phone's x96.txt had no HAL errors (only EXIT_SELF / LOW_MEMORY exits).
- **Recommended order (supersedes "start with fix 3" above):** 1) X300U probe like X200U v11 (RAW16-only 50 MP
  session, main + tele, first burst right after open) to confirm the RAW-only session never triggers error 4;
  2) if it holds, build the RAW-only photo session (fix 2); otherwise the silent warm-up (fix 3). Keep 272 retry and
  273 stand-in as safety nets until the new path is proven.
- **2026-12-09 18:00, for the next builder (ChatGPT):** the owner has a ChatGPT-built v282 (cold-start hotfix 2) that
  is NOT in this repo; the repo still ends at X96_281. A Claude X96_282 (Sabre x1.10) was pushed by mistake and
  reverted. Requested changes to put into the next build on top of the owner's v282:
  1. GR1 Sabre sharpness boost x1.10 on all lenses (now x1.15 below ISO 800, x1.075 for 800-1599; suggest x1.05 for
     the middle tier). Code: helper_gen.py `a.c16(2,1150)` (two places, 217/219 per-ISO and the 'sh' path) and
     `a.c16(2,1075)`; plus the log texts "x1.15".
  2. Longer shutter in dim scenes (14 mm example: 4.9 ms, ISO 72, noisy).
  3. 2-px column stripe in 50 MP frames: even/odd column gain match per colour on each 50 MP frame before GCam
     (GR1 + ER; GR3 is binned and unaffected).
- **Crashes 2026-12-09 14:54:53 and 15:13:56 (x96_crash_29613.pb / _25663.pb, owner's build):** both SIGSEGV
  SEGV_MAPERR on the MAIN thread in OUR `libx96cfa187.so` (build id 3918f3ecef9e8919, same as rebuild/X96_281), at
  rel pc 0x151dc and 0x193c8: `ldrb w8,[x0]; cmp w8,#0x7f` right after a helper returned a non-null pointer, i.e. it
  checks an ELF magic byte at an address that is no longer mapped (fault addrs 0x7636db8000 / 0x7636981000, page
  aligned). Both happen ~50-150 ms after a lens switch / camera reopen, right after a burst of six
  `X96_116 GR (50 MP): merge 3 + Sabre MTK fix off (merge_method_set / RamPatcher)` calls in ~60 ms.
  So the RamPatcher's memory scan (finding the GCam lib by its ELF header) races with a mapping going away.
  Fix ideas: run the RamPatcher once per loaded lib (cache by base + build id) instead of on every call; find the lib
  via dl_iterate_phdr (holds the loader lock) instead of /proc/self/maps; check readability before touching a page
  (process_vm_readv / mincore / msync EFAULT) and skip it; never let the scan run while the camera is switching.

## X96_363 (14 Dec 14:0x) — tele cap 1/30 s
Tele ZSL shutter cap 1/50 s -> 1/30 s (as main), `rebuild/X96_363`. Evidence: GR1 tele 1/50 s ISO 159 vs RawR MF6 1/26 s
ISO 80 (same ET × ISO): our fine grain 2.7× in sky, 1.4× on brick; the "thin white points" are that grain sharpened by GR1.
Owner raises tele Grain Intensity (XML) himself. X9U_004 still has 1/50 s on the 70 mm (230 mm 1/125 s).

## X96_364 (14 Dec 14:5x) — GR1 sharpness equal on all lenses
Owner: "revert sabre sharp to 1.05 for all lenses equal". sh219 / sq217: every lens gets main's ladder x1.05 / x1.025 / x1.00
(teles were x1.10, UW x1.00). Evidence: ZSL tele 17 frames at 1/30 s ISO 97 still 3.4x RawR MF11 (11 frames) sky grain, so the
remaining ZSL grain is processing (sharpening + GCam's low-ISO denoise), not light or frame count. Watch UW GR1 for the stripe.

## X96_365 (14 Dec) — done toast
"Captured - you can move the phone" when GCam has every 50 MP frame it needs (HDR+e: X96PSZ; ZSL: LMC ZSL + 2). next150 counts, posts a fresh acquire to the main looper, run() shows the toast. Off x96_donetoast365_off.txt. Same code in X9U_006.

## X96_366 (15 Dec) — stall recovery, HDR+e stills first, quiet logcat
From the [X300U audit](X300U_AUDIT_2026-12-15.md): two night HDR+e first shots froze (driver silent after our first 50 MP request
landed between GCam's stills). All on by default: (1) 324 watchdog at 6 s, acts only on total silence (no burst answer, no camera
result for 4 s; `X96V.vf` stamps `X96HB366`): soft reset (abortCaptures + viewfinder), camera restart 2.5 s later if still silent,
off `x96_stall366_off.txt`; (2) HDR+e burst held 150 ms so GCam's stills go first, next150 waits +2 s for those shots, off
`x96_gfirst366_off.txt`; (3) 326 quick re-create logcat dump once per minute, off `x96_qr366_off.txt`. See rebuild/X96_366/README366.md.

## X96_367 (15 Dec) — tele night: shutter kept, ISO max 800, noise model like main
Tele vs main night pair (00:52, same hallway): tele frames 100 ms ISO 1705 (-2.6 EV vs its viewfinder) because cap158 swapped our
200 ms for GCam's short plan frame; main 200 ms ISO 1600 (+0.2 EV). Tele HDR+e noise model x0.5 vs main x0.75. Same wall: tele noise
6.4 % of level vs 1.3 %. 367: cap158 keeps our shutter and caps ISO at 800 when GCam's plan frame is above ISO 800 (off
`x96_teleiso367_off.txt`); tele GR1 HDR+e noise x0.75 (off `x96_telenoise367_off.txt`). Physics stays: ~3.5x less light per tele pixel
(f/2.67 vs f/1.85, smaller pixels). See rebuild/X96_367/README367.md.
