> Archived copy of the repository homepage as it stood on 2026-12-15 (headline still said X96_323). The current homepage is [../README.md](../README.md); the current handoff is [X96_378_HANDOFF.md](X96_378_HANDOFF.md).

# Xenius-FullRes — LMC 9.6 GCam port, vivo X300 Ultra 50 MP

GCam **LMC 9.6** patched for the **vivo X300 Ultra**: full 50 MP quad-sensor RAW through GCam's HDR+,
including the ultrawide, with four 50 MP modes in the panel's mode list.

> **Test build: X96_378** (= 375 + motion profile: a profile with LMC ZSL frames 1–5 gets ZSL shutter max 1/100 s, ISO up to 2× the caps, 50 MP and DCG; off `x96_motion378_off.txt`, [README378](../rebuild/X96_378/README378.md)). X96_377 (logging-only test, done: patcher values reach the J0qZ lib; DCG / 50 MP sharpness is set by **Main Sharpening Coefficient**, owner uses XMLs, [README377](../rebuild/X96_377/README377.md)). **Current X300U build: X96_375** (X96_376 withdrawn: its DCG Sabre sharpening cut showed no consistent change in 4 owner pairs, owner tunes sharpness in the patcher instead; [README376](../rebuild/X96_376/README376.md)). X96_375 (= 374 + every DCG (14-bit) frame gets the camera driver's own per-frame black level, whatever the XML sets: fixes purple / blotchy DCG night shadows from a fixed black 1024 (tele driver black 1028–1030.75); off `x96_dcgblack375_off.txt`, [README375](../rebuild/X96_375/README375.md)). X96_374 (= 372 + DCG 12 MP keeps GCam's shutter above ISO 3200, fast DCG HDR+e, `x96_dcgstretch374_on.txt` restores 337's stretch, [README374](../rebuild/X96_374/README374.md); X96_373 withdrawn). X96_372 (= 371 + ZSL shows no progress ring, only the "you can move the phone" toast; ring back with `x96_ring_zsl_on.txt`, [README372](../rebuild/X96_372/README372.md)). X96_371 (= 370 + GR1 viewfinder smooth while a photo processes: X96_235 GPU priority and X96_239 draw split on by default again, off files in [README371](../rebuild/X96_371/README371.md)). X96_370 = 369 + "Captured" toast only on the main thread (crash fix), [README370](../rebuild/X96_370/README370.md); X96_369 = 368 + Bento only with merge 3 and tele ZSL -0.3 EV indoors, [README369](../rebuild/X96_369/README369.md); X96_368 = 367 + tele first 50 MP shot of a camera session at 1/50 s, [README368](../rebuild/X96_368/README368.md). X96_367 (= 366 + tele night HDR+e: shutter kept up to 1/5 s with ISO max 800 instead of GCam's short frame, and the tele GR1 HDR+e noise model x0.75 like main; off files in [README367](../rebuild/X96_367/README367.md)). X96_366 (= 365 + stall recovery for the frozen first night HDR+e shot, GCam's own stills before the 50 MP burst in HDR+e, quick re-create logcat at most once a minute; all on, off files in [README366](../rebuild/X96_366/README366.md); [audit](X300U_AUDIT_2026-12-15.md)). X96_365 = 364 + a "Captured - you can move the phone" toast, [README365](../rebuild/X96_365/README365.md); 364 = 363 with GR1 Sabre sharpness x1.05 / x1.025 / x1.00 on every lens, [README364](../rebuild/X96_364/README364.md); 363 = 362 with the tele ZSL shutter cap at 1/30 s like main, [README363](../rebuild/X96_363/README363.md); 362 = 360 + tele longer ZSL shutter on by default, max 1/50 s, [README362](../rebuild/X96_362/README362.md); 360 = 359 with the last ZSL noise cuts removed, [README360](../rebuild/X96_360/README360.md)). X96_359 = 358 capture work (burst in one piece, shutter wait, ring, stand-in colours, viewfinder
> recovery; [handoff](X96_358_HANDOFF.md)) + 357 noise-model defaults. Build chain: [README359](../rebuild/X96_359/README359.md).
> OPPO Find X9 Ultra line: [X9U_HANDOFF](X9U_HANDOFF.md) (latest X9U_003).

> ## ✅ Landscape autofocus FIXED — X96_323
> The 50 MP preview AF spiking (mostly in landscape) is solved: session/preview now send vivo's stock **Photo** keys
> (no `vivo.control.scenery.subfunction`, `vivo.control.session.uiSwitch_state = 0`) instead of the Landscape/Pro values
> copied from RawR. Owner: *"perfect now, not a single spike"*. Also applies to RawR and Ray.
> **→ [docs/LANDSCAPE_AF_FIX.md](LANDSCAPE_AF_FIX.md)**

> **Continuing in a new chat?** Read **[`docs/X96_323_HANDOFF.md`](X96_323_HANDOFF.md)** (current: 323, open issues:
> night HDR+e stall watchdog, still-request keys), then [`docs/X96_311_HANDOFF.md`](X96_311_HANDOFF.md) and
> [`docs/X96_310_HANDOFF.md`](X96_310_HANDOFF.md).

## Current build: X96_323 (+ 324 test: burst stall watchdog, [README324](../rebuild/X96_324/README324.md))

**323** = 311 baseline + 312 (HDR+e plan rule) + 313 (retry 12) + 314/315 (opt-in long HDR+e) + **landscape AF fix**.
Device-checked: AF (owner) and full-size 50 MP ZSL capture. Build chain and hashes in `rebuild/X96_3xx/README3xx.md`.

## Previous baseline: X96_310

**310** is device-tested: correct active RAW geometry (306), no unsolicited warm-up (307), main automatic ZSL EV capped at −0.3 (308), and asynchronous AE stability guard with repaired ART register handling (310). 309 is rejected due to startup VerifyError. 308 is the fallback. The dedicated RAW50 session remains unresolved (landscape AF: fixed in 323); key40 stays enabled in 50 MP preview. See [detailed handoff](X96_310_HANDOFF.md) for exact source and payload hashes, test evidence, limitations and rebuild instructions. Original source archives and extracted source for 306–310 are under `rebuild/X96_<number>/`, including the failed 309. No proprietary binaries or personal logs/photos committed.

## Historical experimental build: X96_305

**305** moves the 304 main RAW50 preview key40 switch into Experimental features (default OFF); actual 304 capture survived the one-shot switch, optical AF benefit remains inconclusive. 305 is static-validated, pending device testing. All original source archives 293–305, including failed builds, are in their respective `rebuild/X96_<number>/` folders. See [the new handoff](X96_305_HANDOFF.md) for the complete test matrix and next steps. No proprietary APKs or raw user logs are committed.

## Capture reference: X96_292

**Reference APK: X96_292** — opt-in daylight bright-area EV correction, plus ART register-allocation hotfix for 291. Device launch and RAW sampler confirmed; nonzero EV activation still needs validation. Recent overcast JPEGs were correctly exposed at the existing −0.2 EV, so thresholds remain unchanged.

**Provisional stable fallback: X96_289** — device-confirmed improvement in UW GR1: adaptive RAW row + column correction before Sabre, unity sharpness, real 50 MP output in ZSL and HDR+e. In the owner's two test captures the horizontal pattern dropped by approximately 89–90% compared with 288 (indicative comparison, not matched exposure). All 37 frame corrections returned 255; no frame timeouts.

292 retains 290's native stability changes. 290 preserves those image-quality improvements and hardens native patching: loader-based library discovery, scoped NOLOAD reference, readable-range validation, cache invalidation and a nonblocking concurrency guard. Initial Sabre table discovery moves to real capture time. No explicit Java switching flag yet. See the [current handoff](X96_292_HANDOFF.md) for exact hashes, changes, tests, diagnostic codes and next steps.

**Source status:** this repository's full checked-in build folder remains X96_281. X96_282–290 were built separately with incremental patches, now archived as original source files in [`rebuild/X96_282-290/`](../rebuild/X96_282-290/). The owner has the required unsigned APKs; don't rebuild from 281 and label it 290. The exact 289 APK plus the archived 290 source patch are needed to reproduce 290. Corrected 291–292 source, including tests and exact-parent build script, is in [`rebuild/X96_291-292/`](../rebuild/X96_291-292/). Build 292 directly from exact 290. No APKs or extracted proprietary binaries are committed.

### Historical build notes: X96_265 and earlier

X96_265: fixes 264's crash at start (an emptied method kept an empty try range; ART rejected the helper class); the build now refuses such a DEX.

X96_264: unused spare 50 MP frames of an HDR+e shot are released as soon as GCam has all its frames (about 300 MB sooner, `x96_spare264_off.txt` -> off); obsolete code and old experiment markers removed (MARKERS.md lists what is still read).

X96_263: 262's wait ran on GCam's shot thread and stalled the previous shot (z32), so it is gone; 260's HDR+e frame cut is back as the default, only below 3000 MB free (a first shot keeps every frame; `x96_framecut263_off.txt` -> no cut).

X96_262: every planned ZSL / HDR+e frame is kept; a 50 MP shot taken while the previous one still processes waits (up to 15 s) for its frames instead of cutting frames (`x96_framecut262_on.txt` brings the cut back); after the app quits by itself or crashes, the next start logs what happened before.

X96_261: the 50 MP warm-up (257) is off by default (it stalled the camera on quick app switches: `x96_warm257_on.txt` → on); a crash report from Android is saved to `Download/x96_crash_<pid>.pb` after a native crash.

X96_260: memory guard: fewer HDR+e frames and a short wait when a 50 MP shot starts with little free memory (the app was killed for LOW_MEMORY on quick shots).
X96_259: logs how the previous run ended (Android exit reason), free memory at every 50 MP burst and the 50 MP reader errors.
X96_258: crash and freeze diagnostics: a crash writes its stack, and failed shots / crashes add this app's logcat to `x96.txt`.
X96_257: one 50 MP warm-up request after the camera opens, against the rare first-shot freeze (off by default since 261).
X96_256: night NR is gentler on bright areas, so faint marks stay (`x96_nrbright256_off.txt` → off).
X96_255: the longer ZSL shutter runs in every 50 MP mode (ER, SR, GR3, GR1); night NR overlaps CPU and GPU work
(same image, faster) and logs its stage timings.
X96_254: GR1 ZSL on the main camera uses a longer shutter (up to 1/30 s) at lower ISO (down to 50), same brightness:
less noise in daylight (`x96_zslslow254_off.txt` → off).
X96_253: ER frames run their per-shot statistics and finishing passes on all worker threads instead of one (same
output; `Download/x96_pfin253_off.txt` → one thread). The remosaic runs on the GPU by default since X96_252
(`x96_ergpu252_off.txt` → CPU); low-light white balance on viewfinder exposure time × ISO since X96_251 rev 2. Rev 4: less memory held between
shots (GPU bands of 256 rows, ~32 MB instead of ~120 MB; output buffers GCam gives back can be reclaimed by the system).

[`rebuild/X96_281/`](../rebuild/X96_281/) — historical checked-in source baseline, patch chain, tests and build script. The commands below are historical 265 instructions, not a 290 rebuild. Output is an **unsigned** APK;
the owner signs it. It requires the exact owner-supplied 174 APK (not in the repo).

```sh
cd rebuild/X96_281
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_260.dex
python3 tyck.py classes5_260.dex && python3 refck.py classes5_260.dex
python3 sysz_run.py build_x96_265.py rebuilt_174.apk XENIUS_X96_265_UNSIGNED.apk
```

The native lib build commands (libx96cfa187, and libtbin from `tbin/`, GPL-3.0), expected hashes and tests are in
[`rebuild/X96_281/README.md`](../rebuild/X96_281/README.md) and [`rebuild/history/X96_280.md`](../rebuild/history/X96_280.md).

### 50 MP modes (panel mode list)

| Mode | What it is |
|---|---|
| **ER**, **SR** | quad RAW remosaiced to Bayer before GCam (two remosaic variants) |
| **GR3** | quad RAW to GCam, merge 3 |
| **GR1** | quad RAW to GCam's Sabre merge (merge 1) with quad-corrected shaders (217–219, 236) |

### Recent builds

| Build | Change |
|---|---|
| 292 | Fix 291 ART VerifyError; device startup and bright-area sampling confirmed; thresholds unchanged |
| 291 | Opt-in daylight bright-area EV, max −0.5 EV; rejected due to ART register conflict |
| 290 | Lens-switch native stability hotfix: scoped loader reference, safe lookup and range checks; host-tested, device pending |
| 289 | UW GR1 adaptive RAW row + column matching, unity sharpness retained; device-tested provisional fallback |
| 288 | UW GR1 sharpness x1.00; reduced noise, horizontal pattern remains |
| 287 | Fix 286 ART VerifyError (noise flag v12 instead of v11); same UW-only noise tune |
| 286 | UW GR1 noise-model tuning (rejected: startup VerifyError) |
| 285 | UW GR1 local RAW column correction (128×128 tiles), strong vertical stripe reduction |
| 284 | Native outlined-atomic linkage repair, device capture restored |
| 283 | GR1 x1.10/x1.05 sharpness, longer UW ZSL shutter, initial column gain matching |
| 282 | Owner's cold-start hotfix: silent discarded warm-up, cooldown |
| 281 | highlight priority holds (no ON/OFF flapping: OFF after 3 low samples and >= 3 s ON); HDR+e -1.3 EV |
| 280 | highlight priority also in HDR+e (-1 EV with a lamp in view; no curve otherwise) |
| 279 | Experimental switches apply at once (Done restarts the camera after a change) |
| 278 | highlight priority (opt-in): -1 EV more on ZSL while a clipped lamp is in the viewfinder |
| 277 | Experimental list: only auto white balance (250) and RAW dump (214); other switches by txt file |
| 276 | highlight colour rebuild (opt-in): clipped lamp cores get the colour of their glow instead of white |
| 275 | colour corrections (250 auto WB, 213 shadow tint) off by default; Experimental checklist in the 50 MP mode dialog |
| 274 | failed shot no longer freezes the app (no 4 s wait per stand-in frame) |
| 273 | 50 MP stand-in (12 MP frame doubled) instead of a 12 MP frame: fixes the GCam native crash after a failed burst |
| 272 | 50 MP burst sent again once when nothing arrives in 2 s (first-shot stall) |
| 271 | black level 64 for 50 MP frames (orange ER / GR3 shadows); black / white levels logged |
| 270 | 50 MP frames get the camera's colour matrix (was identity); ER black estimate off (black = 64) |
| 269 | colour diagnosis: colour matrices logged; 268 green-tint removal opt-in (`x96_tint268_on.txt`) |
| 267 | ZSL noise profile follows the 50 MP frame ISO (default on; `x96_noiseiso267_off.txt`) |
| 266 | stock noise profile logged once per shot (noise measurement) |
| 265 | fix 264 VerifyError at start |
| 264 | spare frames released early; obsolete code and markers removed |
| 260 | memory guard: HDR+e frames capped by free memory, wait for memory before a 50 MP burst |
| 259 | exit reason of the previous run, free memory per burst, reader error text |
| 258 | crash handler + logcat dumps on failed shots / crashes |
| 257 | 50 MP warm-up request after the camera opens (rare first-shot freeze) |
| 256 | gentler luma NR on bright areas (faint marks kept); GR colour checked: no mode difference |
| 255 | longer ZSL shutter in every 50 MP mode; night NR pipelined (same image) + stage timings |
| 254 | GR1 main ZSL: longer shutter (≤ 1/30 s), lower ISO (≥ 50), same brightness |
| 238 | Manual-shutter shots use the ISO of GCam's long (manual) plan frame |
| 237 | No automatic scene-light EV offset when a manual shutter is set |
| 236 | GR1 sawtooth fix in long exposures (quad-corrected map reads, colour fit only for trusted frames) |
| 235 | GCam's GL processing at low GPU priority (smoother viewfinder while GR1 processes) |
| 230–234 | ZSL EV offset by scene light (main and tele) |
| 229 | Stock GCam AF on the tele in the dark |

Per-build notes: [`rebuild/history/`](../rebuild/history/) (X96_185 … X96_237). Switches: every change has a marker file
(`x96_*.txt`); the list is in [`rebuild/X96_281/MARKERS.md`](../rebuild/X96_281/MARKERS.md).

## Repository layout

| Path | |
|---|---|
| `rebuild/X96_281` | latest checked-in full source baseline (not latest APK) |
| `rebuild/X96_174` | 9.6 baseline (owner: works fine), exact 173 ↔ 174 chain |
| `rebuild/history/` | Historical per-build READMEs and older notes; 282–290 summarized in current handoff |
| `docs/` | handoffs (latest: X96_305_HANDOFF.md), reviews, traces, RAW analysis (`X96_239_RAW_ANALYSIS.md`) |
| `tools/` | dex tooling and analysis scripts |
| **Legacy (8.3)** | `rebuild/P*`, `history/`, `payloads/`, `scripts/`, the `XENIUS_P2x/P30_*_SOURCE.zip` files |

## Legacy: LMC 8.3 Full Res (obsolete)

The earlier port on **Xenius / LMC 8.3** (package `com.meitu.xenius135a01`, builds P148 … P387) is no longer
developed. Its former homepage, build instructions and credits are kept in
[`docs/LEGACY_LMC83_FULLRES.md`](LEGACY_LMC83_FULLRES.md); the last combined handoff is
[`docs/HANDOFF_2026-12-04.md`](HANDOFF_2026-12-04.md), the X200 Ultra investigation is
[`docs/X200U_HANDOFF.md`](X200U_HANDOFF.md).

## Credits

- **Ed (RawR)** — with his permission: the ER remosaic (C port of RawR's `CfaRemosaic`, GPL-3.0, see `LICENSE-RAWR`
  in the build folder), the RAWR NTRL tone, and ideas (shutter ring, night key, burst focus lock, noise handling).
- **MSL (Cocco-san / Bunsaku)**, **Ray**, **juhana** — ideas only (quad Sabre geometry, half-cell map reads, trusted-
  frame fit, handheld exposure caps). No code copied.
- **Google** — GCam and HDR+; **LMC** — the 9.6 port this runs in.
- Everything else (dex patches, native hooks, shaders, tests) was written for this project.
