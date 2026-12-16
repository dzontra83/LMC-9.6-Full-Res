# Xenius-FullRes — LMC 9.6 GCam port with full-resolution RAW

GCam **LMC 9.6** patched for flagship phones whose stock driver hides the full sensor from third-party apps: full 50 MP
quad-sensor RAW through GCam's HDR+ (all lenses, four 50 MP modes), plus the 12 MP **DCG** (14-bit) path, with
stability, exposure and capture fixes on top.

> **Continuing in a new chat?** Read **[docs/X96_382_HANDOFF.md](docs/X96_382_HANDOFF.md)** and the open AF task
> **[docs/AF_HANDOFF_2026-12-16.md](docs/AF_HANDOFF_2026-12-16.md)** (next build X96_383), then
> **[docs/X96_378_HANDOFF.md](docs/X96_378_HANDOFF.md)** (16 Dec 2026): status
> of all three phone lines, what was built and learned, the owner's standing decisions, build and check process, open items.

## Current builds

| Phone | Line | Current build | What it is | Notes |
|---|---|---|---|---|
| **vivo X300 Ultra** (owner's phone) | X96 | **[X96_382](rebuild/X96_382/README382.md)** | 378 + tele 50 MP brighter (379), main HDR+e −0.3 EV (381), 12 MP highlight clip (382) | device-tested; fallback [X96_378](rebuild/X96_378/README378.md) |
| **OPPO Find X9 Ultra** | X9U | **[X9U_006](rebuild/X9U_006/READMEX9U_006.md)** | X96_362 base, burst 32 + 8, skip moving-lens frames, done toast | [X9U handoff](docs/X9U_HANDOFF.md) |
| **vivo X200 Ultra** | X200U | **[V2.6](rebuild/X200U_V2_1/README_X200U_V21.md)** | X96_174 + 281 code, X300 noise defaults, done toast | [X200U handoff](docs/X200U_HANDOFF.md) |

APKs are not in this repository. Each build folder holds the build script, which patches the **exact parent APK**
(hash-checked) and prints the SHA-256 of the result; the owner signs the unsigned APK.

### What's new (X300 Ultra)

- **X96_378 — motion profile.** A profile whose LMC *ZSL frames* is 1–5 (LMC → Fix → Number of frames → ZSL Mode, on
  every lens) gets a ZSL shutter of at most **1/100 s**, ISO up to 2× the caps (3200 main / UW, 1600 tele / TC), in
  50 MP and DCG ZSL. HDR+e unchanged. Off: `x96_motion378_off.txt`.
  When you copy a profile, **pick the GCam library again inside the new profile** — LMC loads the library per profile
  at app start and silently falls back to the stock one when that profile's own entry is empty.
- **X96_375 — DCG black level.** Every DCG (14-bit) frame uses the camera driver's own per-frame black level, whatever the
  XML sets: no more purple / blotchy DCG night shadows. Off: `x96_dcgblack375_off.txt`.
- **Sharpness** is tuned in LMC's patcher (Sharpening → **Main Sharpening Coefficient**), per XML; the X96_377 test
  proved the patcher writes into the running custom library. Owner's values: DCG main 0.375, 50 MP 0.75, tele 0.75.

## 50 MP modes (panel mode list)

| Mode | What it is |
|---|---|
| **ER**, **SR** | quad RAW remosaiced to Bayer before GCam (two remosaic variants) |
| **GR3** | quad RAW to GCam, merge 3 |
| **GR1** | quad RAW to GCam's Sabre merge (merge 1) with quad-corrected shaders (needs LMC's Sabre MTK fix on) |

12 MP modes (including DCG) keep GCam's own shutter choices, so capture stays fast; DCG only gets the driver ISO fix
(÷8, top ISO 3200), the driver black level and, in a motion profile, the 1/100 s cap.

## Switches

Every change can be turned off (or an opt-in turned on) by an empty text file in the phone's **Download** folder, e.g.
`Download/x96_motion378_off.txt`. New features are on by default. Each build's README lists its files; recent ones are
in the table below. Colour corrections are off by default.

## X300 Ultra build history

| Build | Change | Switch file |
|---|---|---|
| **382** | 12 MP RAW highlight clip (no pink burnt sun/sky) + automatic final-RGB pink check, native `libx96hl382` | `x96_hlclip382_off`, `x96_hlrgb382_off` |
| 381 | Main 50 MP HDR+e −0.3 EV (GCam exposure value) | `x96_mainev381_off` |
| 380 | *Dropped* | — |
| 379 | Tele 50 MP HDR+e low light brighter (GCam's brightening cap); DCG tele Sabre Brightness 1.75 | `x96_tele50379_off`, `x96_dcgtele379_off` |
| 378 | Motion profile: LMC ZSL frames 1–5 → ZSL shutter max 1/100 s (50 MP + DCG) | `x96_motion378_off` |
| 377 | Logging only: running library's sharpening / denoise values per DCG shot (patcher check) | `x96_libdump377_off` |
| 376 | *Withdrawn* — DCG Sabre sharpening cut, no consistent change | — |
| **375** | DCG frames get the driver's own black level (purple night shadows fixed) | `x96_dcgblack375_off` |
| 374 | DCG 12 MP keeps GCam's shutter (fast DCG HDR+e) | `x96_dcgstretch374_on` = old stretch |
| 373 | *Withdrawn* | — |
| 372 | ZSL without the progress ring, only the "you can move the phone" toast | `x96_ring_zsl_on` = ring back |
| 371 | GR1 viewfinder smooth while a photo processes (235 / 239 on again) | `x96_gpulow235_off`, `x96_gpusplit239_off` |
| 370 | Fix: crash from the "Captured" toast | — |
| 369 | Bento only with merge 3; tele ZSL −0.3 EV indoors | `x96_bento369_off`, `x96_teleev231_off` |
| 368 | Tele: first 50 MP shot of a session at 1/50 s (first-shot crashes) | `x96_telefirst368_off` |
| 367 | Tele night: longer shutter, ISO max 800, same noise model as main | `x96_teleiso367_off`, `x96_telenoise367_off` |
| 366 | Stall recovery, GCam's stills first in HDR+e, quiet logcat dumps | `x96_stall366_off`, `x96_gfirst366_off`, `x96_qr366_off` |
| 365 | "Captured – you can move the phone" toast | `x96_donetoast365_off` |
| 364 | GR1 Sabre sharpness ×1.05 on every lens | `x96_sabresharp217_off` |
| 363 | Tele ZSL shutter up to 1/30 s (same as main) | `x96_teleslow362_off` |
| 362 | Tele longer ZSL shutter on by default | `x96_teleslow362_off` |
| 360 | Last ZSL noise-model cuts removed on every lens | — |
| 359 | 358 capture work + 357 noise defaults | see [X96_358 handoff](docs/X96_358_HANDOFF.md) |
| 358 | Taking 50 MP pictures: burst in one piece, shutter wait, progress ring, stand-in colours, viewfinder recovery | several, see README |
| 357 | Noise-model cuts off by default (267 ZSL scaling, 243 HDR+e daylight ×0.5) | `x96_noiseiso267_on`, `x96_hdrenoise243_on` |
| 356 | 50 MP frame staging, stage 1 (opt-in) | `x96_stage356_on` |
| 355 | 12 MP HDR+e uses LMC's HDR+e frame count | — |
| 354 | DCG night "6 frames" only for ZSL | — |
| 353 | DCG defringe (DCG only) | — |
| 350–352 | DCG Sabre Brightness by light: main up to 1.25, tele / TC up to 1.5 (+ two fixes) | — |
| 349 | XML load keeps the selected lens | — |
| 348 | Main DCG overexposure: post-RAW boost 100 | — |
| 346 | GR1 sharpening ×1.05 + higher noise estimate, main camera | `x96_gr1sharp346_off`, `x96_gr1noise346_off` |
| 343–344 | XML load keeps the shooting state, no double restart | — |
| 341 | First 50 MP HDR+e burst after app start: 6 at once, rest paced | — |
| 340 | Stall watchdog off by default | `x96_wd324_on` |
| 339 | DCG night ZSL: 6 fresh frames at GCam's plan | — |
| 338 | DCG night viewfinder may slow to 7 fps | — |
| 335–337 | DCG ISO ÷8 rule, DCG top ISO 3200 (on by default from 337) | — |
| 330–334 | Opt-in 12 MP DCG for main and tele, RAW level logging, lamp AE / plateau fix | — |
| 328–329 | Gentle first HDR+e burst per camera session | — |
| 324–326 | Burst stall watchdog, still-request switches, close-window logging | — |
| 323 | **Landscape AF fix** — stock Photo session keys ([docs](docs/LANDSCAPE_AF_FIX.md)) | — |
| 311–322 | UW GR1 row / column correction speed-up, HDR+e plan rule, retries, AF tests | — |

Every build: `rebuild/X96_<n>/README<n>.md` (parent, change, checks, hashes). Builds 174–310:
[archived homepage](docs/README_ARCHIVE_2026-12-15.md), [rebuild/history/](rebuild/history/), older handoffs in `docs/`.

## How builds are made

Builds patch the app's dex bytecode; the project's own native helpers (ER remosaic, RAW corrections, written in earlier
builds) ride along unchanged from the parent APK. A few features write values into GCam's library in memory at run time (e.g. 350 DCG
Sabre Brightness, 364 GR1 Sabre sharpness); everything else in the library is tuned by the owner with LMC's patcher.

```sh
cd rebuild/X96_378
python3 build378.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_378_UNSIGNED.apk   # exact parent required
python3 ../../tools/dex/tyck.py classes5.dex       # register types
python3 ../../tools/dex/outsck.py classes5.dex     # outgoing-argument sizes
python3 ../../tools/dex/dexlayck.py classes5.dex   # dex layout
python3 ../../tools/dex/refck.py classes5.dex <other classes*.dex>   # references resolve
```

- `classes5` changes are assembled with `reloc306.py` (insert / replace blocks, new strings allowed, no new methods).
- Other dex files are edited in place at the same size, then the dex signature and checksum are recomputed.
- All four checkers must report 0 problems, all other methods must equal the parent's, and the new code is read back in
  disassembly; risky paths are also run in a small Dalvik interpreter (e.g. `rebuild/X96_375/test375.py`).

### Diagnostic tools

| Tool | Use |
|---|---|
| [`tools/gcam_shotlog/`](tools/gcam_shotlog/README.md) | GCam's own processing report from a JPEG: library version, black levels, noise model, merge, per-frame exposure |
| `tools/lib_patch_values.py` | compare LMC patcher targets in two GCam libraries (APK lib vs custom lib) |
| `tools/dex/` | dex reader / disassembler and the four checkers |
| `tools/hdrp_decode.py`, `tools/makernote/` | older makernote summary decoders |

## Repository layout

| Path | |
|---|---|
| `rebuild/X96_<n>/` | X300 Ultra builds: script, README, tool copies (X96_174 = 9.6 baseline, X96_281 = last full source baseline) |
| `rebuild/X9U_<n>/` | OPPO Find X9 Ultra builds |
| `rebuild/X200U_V2_1/` | vivo X200 Ultra builds V2.1–V2.6 |
| `rebuild/history/` | older per-build notes |
| `docs/` | handoffs (latest [X96_378_HANDOFF](docs/X96_378_HANDOFF.md)), audits, traces, RAW analysis |
| `tools/` | dex tooling, analysis and diagnostic scripts |
| `source-archives/` | original source archives of older builds |
| Legacy (8.3) | `rebuild/P*`, `history/`, `payloads/`, `scripts/`, the `XENIUS_P2x/P30_*_SOURCE.zip` files |

Not in the repository, by design: APKs, signing keys, logs, photos, vivo / custom GCam libraries, compiled `.so` / `.dex`.

## Legacy: LMC 8.3 Full Res (obsolete)

The earlier port on **Xenius / LMC 8.3** (package `com.meitu.xenius135a01`, builds P148 … P387) is no longer developed.
Its former homepage, build instructions and credits: [docs/LEGACY_LMC83_FULLRES.md](docs/LEGACY_LMC83_FULLRES.md); last
combined handoff: [docs/HANDOFF_2026-12-04.md](docs/HANDOFF_2026-12-04.md).

## Credits

- **Ed (RawR)** — with his permission: the ER remosaic (C port of RawR's `CfaRemosaic`, GPL-3.0, see `LICENSE-RAWR`
  in the build folder), the RAWR NTRL tone, and ideas (shutter ring, night key, burst focus lock, noise handling).
- **MSL (Cocco-san / Bunsaku)**, **Ray**, **juhana** — ideas only (quad Sabre geometry, half-cell map reads, trusted-
  frame fit, handheld exposure caps). No code copied.
- **Jacob (Jovelou)** — idea only for the OPPO burst size (32 + 8). No code copied.
- **Google** — GCam and HDR+; **LMC** — the 9.6 port this runs in.
- Everything else (dex patches, native hooks, shaders, tests, tools) was written for this project.
