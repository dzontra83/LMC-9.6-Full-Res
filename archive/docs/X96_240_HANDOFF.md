> **Superseded** by [X96_265 handoff](X96_265_HANDOFF.md) — kept for history (240–250).

# ER on GPU — step 1 (2026-12-06 21:45)

- `tools/er_gpu/`: GLES 3.2 compute port of libtbin quad.c mode 0 (QSC, pass A green, M moments, C colour line; RawR
  Detail by Ed, GPL-3.0). Offline on Mesa: **bit-exact with the CPU** on six owner RAW dumps (QSC, green and Bayer out,
  every pixel). Not on the phone yet: needs bands (memory), and an integration point in front of libtbin `e7bf3aa2…`
  (newer than committed source X96_136), whose denoise / green equilibration / merge stay on the CPU.

# X96_250 — update (2026-12-06 21:15)

- **Current build: X96_250**, APK `3c08c473…`, untested. = 249 + local WB strong (1.0) by default when the viewfinder ISO
  is ≥ 3200 and ≤ 0.05 % of the frame reaches luma 200 (no light source); `x96_wb247_off.txt` disables, `_strong` /
  `_on` force 1.0 / 0.7 anywhere. Owner 21:02: "only where there is no light source, really low light".
- 245 lamp test (20:58–20:59): shoulder working on the lamp shot (levels 245–254 kept, lamp ring visible); the wall
  hotspot shot had p99.9 = 255, stretch not run, blown area is GCam's tone. 245 considered OK pending owner comment.
- **250 device-checked (21:13–21:14, no markers):** lit pendant (VF ISO 2044, 1.4 % ≥ 200) and wall lamp (VF ISO 358,
  4.5 %) untouched; dark kitchen (VF ISO 12800, 0 %) shifted automatically (100, 187 tiles), mid tones R−G / B−G +0.4 / −2.6.
- Next: 243 daylight still open; ER on GPU.

# X96_249 — update (2026-12-06 20:55)

- **Current build: X96_249**, APK `451fc7a9…`, untested. = 248 with the local WB grid measured from luma 6 (was 12),
  smoothed σ 1 tile (was 1.5), shadow ramp 4 → 10 (was 6 → 14). Native only.
- 248 on the phone (20:40–20:42): off / on 0.7 (113 tiles) / strong 1.0 (118 tiles). Owner: strong best, a little pink
  left on the dim left marble (luma ~10: +1.4 / +2.5 there, wall +0.5 / −1.8). Offline 249 strong on 20:40:07: left marble
  +0.6 / +0.1, wall +0.1 / +0.2.
- **249 device-confirmed** (20:51–20:52, ISO 2398 ZSL GR1, 186–189 tiles measured): owner "strong best, on also not bad".
  R−G / B−G off → on → strong: lit wall +6.1 / −9.9 → +1.7 / −4.1 → 0.0 / −0.6; left marble +3.1 / +2.2 → +0.5 / +1.5
  → +0.1 / +1.8 (pink gone, faint lavender left); near-black unchanged within 0.4.
- Next: owner decides whether strong becomes the default; then 243 daylight, 245 lamp; ER on GPU waits.

# X96_248 — update (2026-12-06 20:30)

- **Current build: X96_248**, APK `887f11eb…`, untested (243–246 too). = 247 with the WB shift local.
- 247 on the phone (20:07–20:09, ISO 2398 ZSL GR1): shift ran (0.5 / 0.8, cast −0.384 / +0.192, −0.321 / +0.172), lit
  wall neutral at 0.8, but the near-black cabinet / ceiling and the dim left marble (second, cooler light; R16 G12 B14,
  magenta) went blue-purple: a global gain also hits areas that were already neutral or differently lit.
- 248: cast per 512 px tile (median ln(B/G), ln(R/G), luma 12–200), smoothed grid (σ 1.5 tiles) as an RG16F texture,
  bilinear in the compose pass; gains exp(−k·cast); no shift below luma 6 (ramp to 14) or in highlights. Markers keep
  their names: on 0.7, strong 1.0. Offline on 20:07:53 (off): wall +6.6 / −10.2 → +0.5 / −1.7 (strong), left marble
  +4.2 / +1.7 → +1.0 / +1.8, blacks unchanged. Ratios against G (247 used luma) catch the magenta cast.
- Next: owner test of 248 strong / on on the same view; then 243 daylight, 245 lamp; ER on GPU waits.

# X96_247 — update (2026-12-06 20:10)

- **Current build: X96_247**, APK `ba894ad3…`, untested (243–246 too). = 246 + opt-in white-balance shift towards
  neutral for the measured cast (`x96_wb247_on.txt` 0.5, `_strong` 0.8). 246 on the phone: pull ran, patches gone,
  but lit marble still orange / backsplash pink (owner 19:47) -> owner chose a global WB shift.

# X96_246 — update (2026-12-06 19:55)

- **Current build: X96_246**, APK `baa4c893…`, untested (243–245 too). = 245 + neutral-whites gate on the smooth
  denoised low-res chroma (244's per-pixel gate left orange / grey patches on the marble, owner 19:32).
- 244 on the phone: neutral pull ran (50 / 75), dark-area cast roughly halved.

# X96_245 — update (2026-12-06 19:45)

- **Current build: X96_245** (`rebuild/X96_245/`), APK `1c28bac5…`, untested (243 / 244 too).
- Lamp test 19:21–19:22: the clipped lamp came from our X96_119 highlight stretch (37–39 k px clipped when it ran, 9
  when it did not); Bento ultrashort only ~1 EV shorter there, no visible effect. 245: own stretch with a shoulder
  above p99.9 (`x96_hlshoulder245_off.txt` = old). Highlight-recovery idea 5 closed unless a scene shows real sensor
  clipping in all frames.

# X96_244 — update (2026-12-06 19:25)

- **Current build: X96_244** (`rebuild/X96_244/`), APK `43fb34e9…`, untested (243 untested too). = 243 + opt-in
  neutral dark whites (`x96_neutral244_on.txt` 0.5, `_strong` 0.75; GPU path).
- Highlight recovery: measurement protocol only (ZSL lamp with / without `x96_bento189_off.txt`, plus HDR+e).
- ER on the GPU: CPU baseline runs on the host (`tools/er_host/`, X96_136 quad.c from history, 2.8 s / frame
  single-threaded). Next session: GLSL passes A / M / C, compare on the four RAW scenes, then integrate.

# X96_243 — update (2026-12-06 19:10)

- **Current build: X96_243** (`rebuild/X96_243/`), APK `e333ea3a…`, untested. = 242 + HDR+e in good light (requested ISO
  < 200) uses the ZSL noise model S x0.40 O x0.25 (`x96_hdrenoise243_off.txt` = 242). Friend's daylight bark: ZSL
  (GR1) +40–60 % fine detail vs HDR+e ER / GR3 (confounded by mode).
- **242 device-confirmed** (17:01–17:25, 14 night shots): GPU path every time, 0.93–1.33 s, surfaceless, LOW priority,
  no fallback; owner: "quality is great". Remaining: faint pink on dark white tiles at full screen brightness = warm
  WB (R−Y +4, B−Y −6 in all dark levels) plus 1–2-level large-scale chroma; wider à-trous passes tested, no effect.
- Next: owner A/B in daylight (same mode, ZSL vs HDR+e, marker on/off); then ideas 4/5 (ER detail GPU, highlights).

# X96_242 — update (2026-12-06 16:50)

- **Current build: X96_242** (`rebuild/X96_242/`), APK `b149f755…`, untested on the phone. = 241 + **GPU night
  denoise** (handoff idea 3): luma non-local means (new) + X96_212 chroma NR + highlight fix on the GPU, own LOW-priority
  ES 3.1 context, 512-row strips, CPU fallback. Luma "light" by default from ISO 400 (full at 1600),
  `x96_lumanr242_strong.txt` = "medium", `x96_lumanr242_off.txt` / `x96_gpunr242_off.txt` to compare.
- Owner 16:11–16:24: 241 GR1 OK ("a little noisier than GR3", accepted); dark GR1 and manual 1/8 s + ISO 400 OK; RAW
  tuning (idea 2) done offline on the existing dumps (`X96_239_RAW_ANALYSIS.md` §8, no change needed).
- **Phone check needed:** the log's `X96_242 GPU_NR` line (rc ≥ 0, ms, ctx, priority 12547 = LOW). rc < 0 = the GPU
  path couldn't start (EGL / GL entry point missing or context failed) and the CPU path ran: send the log.
- Next ideas: ER detail on the GPU (4), highlight recovery from the Bento short frame (5).

# X96_241 — update (2026-12-06 15:55)

- **Current build: X96_241** (`rebuild/X96_241/`), APK `77f4eb2a…`, untested. = 240 with **GCam's own guide in GR1**
  (our quad guide behind `x96_gr1guide241_on.txt`).
- 240 marker set (15:42–15:47, log `ea15f0e2`): only "our guide off" removes the streaks (1.67 → 1.00) and the lace is
  clearly sharper; details `docs/X96_239_RAW_ANALYSIS.md` §6. Capture: crop_offset 0,0; GCam's
  `covariance_parameters1.z = −31` (round flat-area kernel never used); all three programs built with
  `SQRT_COLOR_SPACE`; dumped sources = GCam 9.6 blocks unchanged.
- Owner 16:01: 241 GR1 "ok, just a little noisier than GR3" (no streaks; ~2× fine luma grain, analysis §7).
  Next: try `x96_sabresharp217_off.txt`; if still too noisy, a GR1 merge-kernel strength marker (242).
- Earlier plan: owner compares GR1 (241) with GR3 in daylight and dark (`streak.py`, `detail_any.py`, 2× crops). Optional:
  array-free rewrite of our guide (Mali suspect) behind the `_on` marker.

# X96_240 — handoff (2026-12-06 15:20, Europe/Belgrade)

Everything in `X96_239_HANDOFF.md` (below, kept as is) still holds; this section is what changed.

- **Current build: X96_240** (`rebuild/X96_240/`), APK `89016ab4…` built 15:20, untested. = 239 + GR1 diagnosis:
  capture of GCam's Sabre draws (uniforms, crop_offset, textures, source defines / hash) logged as
  `X96_240 SABRE_CAPTURE` after each GR1 shot; markers for guide / merge / stretch / fit / 3×3 / source dump.
- **Why:** GR1 streaks + softness are ours (14:36 A/B), but our shaders are isotropic on Mesa with GCam's GLSL and the
  real RAW (`docs/X96_239_RAW_ANALYSIS.md` §4–5); the phone's inputs decide.
- **Owner test plan:** `rebuild/X96_240/README.md` → "Test on the phone" (6 dark GR1 shots, app restart between,
  the dump marker on the first).
- **MSL:** 2.70 vs ours compared (§5: same geometry at crop 0, MSL handles crop, 3×3 default). MSL 2.74 (owner
  15:14) only changes its M1 sharpening helper (per-shot native float in Sabre finishing); `libmslsabrequad.so` is
  byte-identical to 2.70. Nothing to adopt for the streaks; our GR1 sharpening table write is device-confirmed (13:37).
- **Until GR1 is fixed:** GR3 is the recommended 50 MP mode.
- Build inputs for a new session: the 174 APK (owner) → `patch_dex187/192/205.py`, `patch_dex217.py` (see 239 section).

# X96_239 — detailed development handoff (2026-12-06, Europe/Belgrade)

Continues `X96_238_HANDOFF.md` (same day). New since then: owner answers at 13:50 and build 239; see
["Since 238"](#since-238-1350-) below. The rest is carried over from the 238 handoff.

## Read this first

- **Current build: X96_239** (`rebuild/X96_239/`). APK built 13:59. **Owner 14:03: viewfinder now smooth while GR1 processes.**
- **Repository:** renamed on 2026-12-06 to **`dzontra83/lmc-9.6-full-res`** (old `Xenius-FullRes` URLs redirect).
  PR #1 (`x96-174-baseline-185-retry`) is merged into `main`; `main` carries the 9.6 homepage README. The 8.3
  homepage is `docs/LEGACY_LMC83_FULLRES.md` (obsolete). The repo description can't be set from a Claude session
  (settings writes are refused, HTTP 403); the owner sets it.
- **Device:** vivo X300 Ultra.
  - GCam: LMC 9.6 port; the GCam lib in use on the phone is the J0qZ custom lib.
  - Camera IDs: main "3", UW "4", tele "5", teleconverter "9", front "1".
  - 50 MP RAW: 8192×6144, quad CFA, 10-bit, black ≈ 64, white 1023.
- **Baseline chain:** 174 (owner: works fine) → … → 225 → 238 → 239. Every build is the previous one plus one small,
  testable patch with an off marker. Older READMEs are in `rebuild/history/` (X96_185 … X96_238).
- **Output:** unsigned APK; the owner signs it.
- **Never commit:** APKs, keys, logs, photos, vivo/J0qZ libs, MSL code, `.so` / `.dex`, or GCam's extracted GLSL
  blocks.
- **Credit:**
  - Ed (RawR) is credited for code (`LICENSE-RAWR`).
  - Ray, MSL (Cocco-san / Bunsaku) and juhana are credited for ideas only. MSL code is never copied.
- **Tele exposure:** don't change it unless the owner asks.
- **Commits:** end every commit message with the `Co-Authored-By` / `Claude-Session` lines. Push to the PR
  branch; tag pushes are refused (403).
- **Language:** replies are in English, even when the owner writes in Serbian.

## Reproduce 239

**Inputs**
- The owner-supplied 174 APK, rebuilt as `rebuilt_174.apk`. SHA-256:
  `6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e`.
- `classes_205.dex` and `classes4_217.dex` from `patch_dex205.py` / `patch_dex217.py` (unchanged since 217).

**Build**

```sh
cd rebuild/X96_239
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_239.dex   # helper_gen.py is already patched to 239
python3 tyck.py classes5_239.dex && python3 refck.py classes5_239.dex      # 208 methods, 0 problems
python3 test_237.py classes5_239.dex && python3 test_239.py classes5_239.dex   # 56 + 4 checks
cd native && python3 gen_x217_glsl.py && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding \
  -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now \
  -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o ../libx96cfa187.so cfa187.c x217gl.c && cd ..
python3 sysz_run.py build_x96_239.py rebuilt_174.apk XENIUS_X96_239_UNSIGNED.apk
```

**Expected results**
- `helper_gen.py` SHA-256 starts `f07c5852`.
- Native lib SHA-256 starts `e04528cd` (still no imports).
- APK SHA-256: `a3e72b10d685102612bd64e17633877ea01d9e77b21d27c26a8df1ecab64d585`.
  (The same tree with the 238 helper / lib reproduces 238's `a69325e1…d5bf5e` byte-for-byte.)
- Intermediate DEX inputs: `patch_dex187.py <174 apk>` → `patch_dex192.py` → `patch_dex205.py` (classes_205 `1c4c0771`);
  `patch_dex217.py <classes4.dex from the 174 apk> classes4_217.dex` (`d34a34eb`).

**Patch chain**
- Each `patchNNN.py` checks the input SHA prefix and makes exact `rep()` replacements.
- 225 `b713f579` → 230 → 231 → 232 → 233 → 234 `d0bcb840` → 235 `f4e4449f` → 236 `2dab32fc` → 237 `e81b6c89` → 238
  `def61af3` → 239 `f07c5852`.
- `vf_gen.py` is at its 229 version (`965b2886`).

**Native tests**
- `test_x217gl.py` (39 checks on Mesa llvmpipe). Needs GCam's extracted GLSL in `X217_GCAM`; that GLSL is never
  committed.
- `test_c235.c`: `cc -DX96_HOSTTEST native/test_c235.c native/x217gl.c`.
- `test_c239.c`: `cc -DX96_HOSTTEST native/test_c239.c native/x217gl.c`.
- The older `test_c2xx.c` tests are unchanged.

## Since 238 (13:50)

**Owner answers:**
- 238 manual ISO: OK.
- 235 GR1 viewfinder: **still choppy while processing.**
- 236 sawtooth in night shots: OK.
- 234 main −0.5 EV indoors: OK.

**239: GCam's large draws split into short GPU jobs** (`rebuild/X96_239/README.md`)
- Why: a LOW context priority only acts between GPU jobs; each Sabre merge / guide draw on a 50 MP target is one
  60–160 ms job, and the viewfinder waits for it.
- What: GCam's draw imports (GOT) are hooked; a draw into an off-screen FBO of ≥ 4 Mpx is issued as horizontal
  scissored strips of 2 Mpx with `glFlush` between them. Same pixels, drawn once each. Default framebuffer, transform
  feedback and small targets pass through; scissor state is put back.
- Log: GR1 `SABRE_QUAD` line `| X96_239 SPLIT large= split= strips= dispatch= maxKpx= rc=`.
- Off: `x96_gpusplit239_off.txt`.
- **Built (APK `a3e72b10…`). Owner 14:03: "now smooth while processing".** GR1 time and the SPLIT counters
  not reported yet.
- If `strips=0` and `dispatch` is large: GCam's heavy pass is compute, so split `glDispatchCompute` instead (needs
  a per-strip offset in the shader, i.e. a shader rewrite like 217).
- If it splits but is still choppy: try smaller strips (JNI `w` bits 8–15, 256 Kpx units; needs a helper change to
  pass them), then suspect memory bandwidth rather than scheduling.

## RAW dump analysis (14:05–14:06 set, after 239) — [`X96_239_RAW_ANALYSIS.md`](X96_239_RAW_ANALYSIS.md)

- 4 GR1 shots with RAW dumps + JPEGs + log `58e865fc`. 239 works: 70 large draws per shot split, GR1 time 9.3–10.1 s
  (12.4 s dark), unchanged.
- **Streaks:** single RAW frames are white noise (no row / column / in-cell correlation); the JPEGs smooth grain along
  **sensor rows** in every shot (streak index 1.54–2.01, row lag-1 autocorr +0.43..+0.71). Our merge / guide code is
  x / y symmetric, so the source is GCam's part of the quad path or its finish: phone A/B pending (GR1, GR1 +
  `x96_sabrequad217_off.txt`, GR3, ER; `tools/analysis/raw239/streak.py`).
- **Detail:** GR1 JPEG (shot 3) follows the RAW to ~0.17 cyc/px, coherence 0.33 at 0.17–0.25 and 0.11 above
  0.25 (the 12.5 MP limit) where the RAW has ~3× signal over noise.
- **Highlights:** no action (RAW clipping only on lamps).

## What happened earlier this session (226 → 238)

| Build | Change | Device result |
|---|---|---|
| 226 | Tele dark continuous AF + 12 fps floor | Worse; reverted |
| 227 | 225 AF + dark mode waits for a running tap scan (`x96_tapwait227_off.txt`) | Better, not perfect |
| 228 | Dark one-shot centre AF sweep | Needed two taps; dropped |
| 229 | Stock GCam AF on the tele in the dark (`x96_tele_dark229_on.txt` brings the dark mode back) | **"Fixed"** |
| 230 | Main ZSL EV offset by scene light (`x96_mainev230_off.txt`) | Tuned in 234 |
| 231–233 | Tele ZSL EV offset (`x96_teleev231_off.txt`) | 233 = owner's levels |
| 234 | Main −0.2 daylight / −0.5 indoor / −0.7 lit night / 0 no light | Not confirmed separately |
| 235 | GCam's GL contexts at LOW GPU priority (GR1 viewfinder stutter) | 6 contexts lowered, granted LOW |
| 236 | GR1 quad merge: half-cell map reads + colour fit only for trusted frames | Sawtooth gone in 8 shots at 1/8 s |
| 237 | No scene-light EV offset with a manual shutter (`x96_manualev237_keep.txt`) | EXIF bias 0.0 confirmed |
| 238 | Manual-shutter request uses the ISO of GCam's manual (≥ 100 ms) plan frame (`x96_manualiso238_off.txt`) | **Not tested yet** |

Notes on the 235–238 rows:
- **235:** smoothness was not reported subjectively.
- **236:** there is no same-scene comparison shot with the markers set.

### EV offset curves (230–234, helper `ev230` / `evt231`)

- **How the curves work:**
  - Piecewise linear in log10 T, where T = viewfinder exposure in ns × ISO (Properties `X96VET` × `X96VISO`).
  - Generated by `gen231.py`.
  - Applied at the `AeShotParams.g(F)` site in `acquire.apply`. That site has 15 registers; **v11 is the exception
    handler's StringBuilder: never write v11 in `apply`.**
- **Main curve (T, EV):** (1e9, −0.2) (2.5e9, −0.5) (9e9, −0.5) (1.2e10, −0.7) (1.2e11, −0.7) (3.5e11, 0).
- **Tele curve (T, EV):** (2e9, −0.1) (1e10, 0) (4e10, 0) (6e10, −0.3) (2.5e11, −0.3) (7e11, 0).
- **Stability:** the viewfinder AE follows the offset (about 0.22 decade per EV), so the curves stay continuous
  with loop gain < 1.
- **Skipped when:** 12 MP mode, HDR+e, other lenses, no meter yet, or (237) `X96MANUALNS` present.
- **Log:** `X96_230/231 ZSL EV offset … x100=…`, written when round(offset × 100) changes.

### 235: GPU priority (`native/x217gl.c`, JNI `w(I)`, helper `gpu235`)

- **What it does:** GCam's `eglCreateContext` import (libgcastartup.so GOT) gets
  `EGL_CONTEXT_PRIORITY_LEVEL_IMG = LOW`.
  - Only when the display lists `EGL_IMG_context_priority`.
  - Contexts whose config was chosen with an explicit `EGL_WINDOW_BIT` keep their attributes, and so do contexts
    that already ask for a priority.
  - If creation fails, it is retried without the attribute.
- **When it's installed:** at every activity resume (X96_142 site) and again in `sq217`.
- **Log:**
  - `X96_235 GPU_PRIO hook rc=` — rc 1 means installed; −2 means the GCam lib isn't loaded yet (retried later).
  - Counters on the GR1 `SABRE_QUAD` line. Device: `gcamContexts=6 lowered=6 ext=1 granted=12547` (LOW).
- **Off:** `x96_gpulow235_off.txt`.
- **Open:** the owner hasn't said whether the viewfinder is now smooth while GR1 processes.

### 236: GR1 sawtooth (`x217gl.c` `x236_main`, `x217_merge.glsl`)

- **The symptom:** in long manual exposures (1/8 s), one output column in four had its horizontal edges one row
  off.
  - Measured on the 4-column phase of the vertical gradient: 6–33% versus 2–5% in clean shots.
  - Seen in a user's shot and the owner's 08:57 shot, both main camera.
- **What 236 does:** the rewritten Sabre merge `main()` gets four edits.
  - **Half-cell reads:** GCam's rejection, flow and covariance maps are read at `+0.5 × tex_size.zw`. A quad
    cell's true centre is half a cell before its nominal one.
    Off: `x96_gr1halfcell236_off.txt`.
  - **Trusted-frame fit:** the frame weight is passed to our kernel through the global `x96_fw`. The 219
    green-plane colour fit runs only when the weight ≥ 0.95.
    Off: `x96_gr1fitgate236_off.txt`.
  - The markers are sent as mode bits 4 / 8 of `s()`. **Restart the app after changing them** (shaders compile
    once per app start).
  - Log: `| X96_236 mainEdits236=15 flags236=…`.
- **Credit:** ideas from MSL 2.55 / 2.70 (half-cell analysis coordinate; bounded fit gated by frame confidence).
  The code is our own.
- **Evidence so far:**
  - With 236 on, 8 shots at 1/8 s (4 tele, 4 main incl. ISO 1600 + 3.2× boost) all measured 1–9%.
  - One handheld indoor 1/8 s pair hinted the other way (3 comparable tiles: 9.2% on vs 3.4% off), but it was blurred
    and reframed.
  - **The owner was told to keep 236 on and delete the `_off` markers.** If the sawtooth returns in a night shot,
    measure it.
  - Measurement scripts (not in the repo): per 1024-px tile, `100 × (max − min)` over the 4 column phases of
    `mean |dI/dy|` ÷ the tile mean.
- **Next step if it returns:** owner shoots one GR1 1/8 s frame with `x96_rawdump214_on.txt`, then run GCam's
  Sabre shaders offline (Mesa harness, `tools/x217/`) on the real RAW and compare native / 218 / 219 / 236.

### 237 / 238: manual shutter

- **How a manual shutter is recognised:** GCam Pro's shutter slider is hooked (X96_144) and puts
  `X96MANUALNS` (Long) when the shutter is > 100 ms.
  - Shutters ≤ 100 ms and manual ISO alone are **not** detected.
- **237:** skips the EV offset while `X96MANUALNS` is present.
- **238:** the plan-frame handler stores `X96MISO` = the ISO of a plan frame with ET ≥ 100 ms (cleared at each new
  `PLAN_VECTOR`). The manual request (helper, X96_147 `MANUAL SS request`) uses `X96MISO`, else `X96PISO` (the
  first plan frame's ISO, 204 behaviour).
  - Before: GCam plans such as 9.9 ms ISO 171 + 125 ms ISO 60 ran at ISO 171, 1.3–1.7 EV over plan.
- **238 is untested on the device.**
  - Check: the `MANUAL SS request … ISO=` line should equal the 125 ms `PLAN_FRAME` ISO.
  - Manual shutter + manual ISO: expected to use the user's ISO, but no log has shown it yet. Ask for a log at
    1/8 s and ISO 400.
  - The new branch is checked by tyck only; there is no interpreter test yet.

## Other findings this session

- **GR1 colour cast (fireplace / rooftop sets):** measured; not caused by our code. No change.
- **1/8 s in daylight:** overexposure is physics. The meter wanted about 4.5 ms at ISO 50, the sensor's minimum,
  so the RAW clips (`highlight stretch p99.9 = 255000`). Not a bug.
- **MSL 2.70 review** (ideas only):
  - M1 / Sabre sharpening in MSL didn't apply before 2.70: GCam keeps a cached copy of the "Sabre Sharp Tuning"
    table, refreshed only by a native cache-reload routine.
  - **Our 217 / 219 GR1 sharpening writes that table (log: `values changed: 54`) but was never verified on a
    picture.**
  - Suggested test: tripod GR1 shot with and without `x96_sabresharp217_off.txt`, then measure edge sharpness. If
    there's no difference, implement our own reload (idea credit MSL).
- **Wall noise in very dark GR1 shots** (ISO 1600 + 3.2× boost) forms short vertical streaks instead of grain.
  - Not investigated. Compare with GR3 / ER in the same light if the owner minds.
- **GR3 measured 6–9% on the sawtooth metric across a whole indoor frame** (09:45:55), higher than GR1 auto. Merge 3
  isn't ours; just noted.

## Open items (in priority order)

1. ~~Streak / detail A/B~~ done 14:36 (`X96_239_RAW_ANALYSIS.md` §4): streaks only with our GR1 quad rewrite
   (GR1 stock quad, GR3, ER isotropic); GR3 keeps the most detail. Recommended: GR3 as the 50 MP mode; GR1 rework
   via a 240 diagnostic (guide vs merge markers) if the owner wants GR1.
1b. ~~239~~ done: smooth (14:03); SPLIT rc 1027, 70 draws per shot split; GR1 time unchanged (14:05 log).
2. ~~238 manual ISO~~ OK (13:50). A manual SS + manual ISO log (1/8 s, ISO 400) is still not seen.
3. ~~236 sawtooth in night shots~~ OK; ~~GR1 sharpening~~ confirmed (13:37); ~~234 main −0.5 indoors~~ OK.
4. Marker audit (`rebuild/X96_239/MARKERS.md`, 68 markers): the "retire?" entries wait for the owner's list of
   markers actually on the phone.

## Logs and test data seen this session (not committed)

| Log | Content |
|---|---|
| `b2f25fc3` | GR1 viewfinder stutter: video, 66–161 ms gaps during the Sabre merge |
| `77479d4e` | User GR1 08:14 manual 1/8 s with sawtooth (10–33%) + ER reference |
| `19023418` | Owner 08:57 manual / auto pair |
| `9040f5bc` | First 236 set |
| `5522d1c3` | 10:19 / 10:20 auto pair, markers off / on |
| `e9b57b53` | 1/8 s in daylight |
| `09228ffc` | 10:56–10:58 indoor manual / auto, markers off / on |
| `5c375ed2` | 237 tele 1/8 s set |
| `3244b1ee` | 237 main 1/8 s low-light set |

## Next ideas (owner 13:25: "what can we also do with image quality", GPU / Vulkan?)

### Where the time goes now (GR1, about 9–10 s per shot)

- **GCam's Sabre merge:** most of the time. It already runs on the GPU (GLES).
- **Our CPU steps:** about 30 ms per frame after the first (`X96_161 PREP_MS`: hot quad, edge fill, probes).
- **`X96_212 NIGHT_RGB`:** 0.1–2.7 s on the final RGB.

So porting today's steps to the GPU saves a second or two at most. **The GPU is worth it only for heavier, better
algorithms.**

### API choice: GLES 3.1+ compute, not Vulkan

- GCam already processes in GL and we already hook its GL imports (217 / 235).
- `tools/x217` + Mesa llvmpipe test GLSL on the PC.
- Vulkan would be far more code for no gain here.

**What changes for the native lib:**
- `libx96cfa187.so` is freestanding (no imports) by design. A GPU path either links `libEGL` / `libGLESv3`
  normally (a new, separate lib is cleanest), or reuses GCam's GL entry points from libgcastartup's GOT.
- Our own context must not fight GCam's merge for the GPU. 235 lowered GCam's contexts to LOW, so give ours LOW too.

### Ideas, in priority order

1. **~~Verify GR1 sharpening reaches the picture~~ — done 13:37: it does.** Tripod-ish pair 13:36:45 (on) /
   13:37:26 (`x96_sabresharp217_off.txt`), ISO 243 / 255, registered crops: ON has 8–15 % more high-frequency
   energy in 4 of 4 comparable regions (vents, stone ledge, marble) and visibly crisper edges. On the J0qZ lib our table
   write is used; no cache-reload work needed. (A GR1 shot at 13:36:17, first after app start, got no 50 MP frames in
   3 s ×5 and fell back; watch for it.) Original notes:
   - MSL 2.70 found GCam caches the "Sabre Sharp Tuning" table and only re-reads it through a native cache-reload
     routine; LMC's PatchAddresses entry 12 branches to it.
   - Our 217 / 219 write to the table is logged (`values changed: 54`) but was never checked in an image.
   - Test: tripod GR1 pair with and without `x96_sabresharp217_off.txt`, then measure edge sharpness (e.g. 10–90 %
     edge width on a sharp edge, or high-frequency energy per tile).
   - If there's no difference, find the reload routine in the J0qZ lib (by pattern, not a fixed address) and call it
     after our write (idea credit MSL; own code).
2. **Offline tuning from real RAW (removes most phone round trips).**
   - Owner shoots 3–4 scenes with `x96_rawdump214_on.txt`: night street, dim indoor, fine detail, bright
     high-contrast. It dumps one 50 MP RAW16 frame, about 100 MB.
   - Run GCam's own extraction / guide / merge GLSL on it with the Mesa harness (`tools/x217`). Compare GCam
     native, 218, 219 and 236 kernels, and any new idea, before building.
   - Also the place to settle the GR1 sawtooth if it comes back, and the dark-wall noise below.
3. **Dark-scene noise (GPU).**
   - At ISO 1600 + 3.2× digital (11:32:11 / 11:32:23) the wall noise forms short vertical streaks instead of grain.
   - Check first whether GR3 / ER show the same in the same light. That separates our quad kernel (anisotropic
     along a weak "edge"?) from GCam's denoise.
   - Then an edge-aware final-RGB denoise on the GPU (guided filter or bilateral on chroma and lightly on luma)
     replacing or extending `NIGHT_RGB`; it can be stronger at the same time cost.
4. **ER detail (GPU).**
   - ER's remosaic is the C port of RawR's `CfaRemosaic` (Ed, GPL-3.0) on the CPU.
   - A GPU version could afford a stronger edge-directed interpolation (more directions, larger support), tuned on
     the RAW dumps.
   - Keep RawR credit and the license for derived code.
5. **Highlight recovery.**
   - ZSL shots already carry a short frame (Bento ultrashort, `X96_189`, e.g. ISO 50 ~8 ms against ~10 ms
     ISO 135).
   - In bright, high-contrast scenes, fill clipped regions from it after alignment. GCam's own HDR merge may already
     use it; measure first (`highlight stretch p99.9`).

### Open device checks

- 239: GR1 time vs 238 and the SPLIT counters (smoothness confirmed 14:03).
- One manual shutter + manual ISO log (1/8 s, ISO 400).
