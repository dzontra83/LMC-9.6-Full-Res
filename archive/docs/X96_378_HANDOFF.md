# Handoff — X96_378 (16 December 2026)

Read this first when continuing in a new chat. It covers where every phone line stands, what was built and learned on
15–16 Dec (X96_375 … X96_378), the owner's standing decisions, how builds are made and checked, and what is still open.
Older context: [X300U audit](X300U_AUDIT_2026-12-15.md), [DCG audit](DCG_AUDIT_2026-12-15.md),
[X96_358 handoff](X96_358_HANDOFF.md), [X9U handoff](X9U_HANDOFF.md), [X200U handoff](X200U_HANDOFF.md).

## 1. Status at a glance

| Phone | Line | Current build | Exact parent | APK SHA-256 (unsigned) | State |
|---|---|---|---|---|---|
| vivo X300 Ultra (V2562, SM8850, Android 17) — owner's phone | X96 | **X96_378** | X96_375 | `4c3021b3fd98127aa18c1e8c2e0c745a4ff9dda5dce55e9519ed218b1c0b6ce3` | device-confirmed (owner log 414b6a40) |
| OPPO Find X9 Ultra | X9U | **X9U_006** | X96_362 | `84c101b65cc30014063627df665b620bce70f160ef49feca7455277d9efc1f15` | 50 MP works since X9U_003 |
| vivo X200 Ultra | X200U | **V2.6** | V2.4 | `b1c8f0640a1b3cae5712f1aeb73142d368502178720c5cf6a1600e7c8226c08c` | captures since V2.2 |

- The owner runs **X96_378** with the **J0qZ96x** custom GCam library (not the `libgcastartup.so` inside the APK).
- X96_376 is **withdrawn**, X96_377 was a **logging-only** test, X96_373 is **withdrawn** (folder untracked, reverted).
- If X96_378 ever misbehaves, the fallback is **X96_375** (`0765402871c3ba383bff5d2e838a1998fc47525aa42e043141b0191c664e06f2`).
- APKs are never in the repo. The owner keeps the unsigned APKs and signs them himself. Every build is made from the
  exact parent APK (hash-checked by its build script).

## 2. X300U build chain (latest first)

Every change has a switch file in `Download/` (on by default, `…_off.txt` disables; a few opt-ins use `…_on.txt`).

| Build | Change | Switch |
|---|---|---|
| **378** | Motion profile: a profile whose LMC *ZSL frames* is 1–5 gets ZSL shutter max 1/100 s (50 MP + DCG ZSL), ISO up to 2× the caps | `x96_motion378_off.txt` |
| 377 | Logging only: dumps the running library's sharpening / denoise values per DCG shot (patcher check) — not for daily use | `x96_libdump377_off.txt` |
| 376 | *Withdrawn.* DCG Sabre sharpening main ×0.85, tele ×0.93: no consistent change in the owner's 4 pairs | — |
| **375** | Every DCG (14-bit) frame gets the camera driver's own per-frame black level, whatever the XML sets: fixes purple / blotchy DCG night shadows | `x96_dcgblack375_off.txt` |
| 374 | DCG 12 MP keeps GCam's shutter above ISO 3200 (fast DCG HDR+e) | `x96_dcgstretch374_on.txt` restores 337's stretch |
| 373 | *Withdrawn* (not in the repo) | — |
| 372 | ZSL shows no progress ring, only the "you can move the phone" toast | `x96_ring_zsl_on.txt` brings the ring back |
| 371 | GR1 viewfinder smooth while a photo processes: 235 GPU priority + 239 draw split on again | `x96_gpulow235_off.txt`, `x96_gpusplit239_off.txt` |
| 370 | "Captured" toast only on the main thread (crash fix) | — |
| 369 | Bento only with merge 3; tele ZSL −0.3 EV indoors | `x96_bento369_off.txt`, `x96_teleev231_off.txt` |
| 368 | Tele: first 50 MP shot of a camera session at 1/50 s | `x96_telefirst368_off.txt` |
| 367 | Tele night HDR+e: shutter up to 1/5 s with ISO ≤ 800; tele GR1 HDR+e noise model ×0.75 | `x96_teleiso367_off.txt`, `x96_telenoise367_off.txt` |
| 366 | Stall recovery for a frozen first night HDR+e shot; GCam's own stills before the 50 MP burst in HDR+e; logcat dump ≤ 1/min | `x96_stall366_off.txt`, `x96_gfirst366_off.txt`, `x96_qr366_off.txt` |
| 365 | "Captured – you can move the phone" toast | `x96_donetoast365_off.txt` |
| 364 | GR1 Sabre sharpness ×1.05 / ×1.025 / ×1.00 on every lens | `x96_sabresharp217_off.txt` |
| 363 | Tele ZSL shutter cap 1/30 s like main | `x96_teleslow362_off.txt` |
| 360–362 | ZSL noise cuts removed; tele longer ZSL shutter | — |
| 359 | = 358 capture work (burst in one piece, shutter wait, viewfinder recovery) + 357 noise-model defaults | see [X96_358 handoff](X96_358_HANDOFF.md) |
| 350 | DCG night Sabre Brightness main 1.25, tele / TC 1.5 (**owner keeps this**) | — |
| 335–339 | DCG ISO ÷8 rule, DCG top ISO 3200, DCG night 7 fps, night ZSL 6 fresh frames | — |

Per-build details, hashes and checks: `rebuild/X96_<n>/README<n>.md`. Full list on the [homepage](../README.md#x300-ultra-build-history).

## 3. What was done on 15–16 Dec

### 3.1 X96_375 — DCG black level from the driver (the purple-shadow fix)

- **Problem:** Martin's (X300U tester) DCG night tele shots had purple / blotchy near-black areas (70 % of a 0.24 lux
  frame). The DCG XML sets a manual black 1024, but the 14-bit DCG driver black is main ≈ 1021.5 and **tele 1028–1030.75**
  (per frame). Found with GCam's own report in the JPEG: `Black levels at FinishRaw: {1024, 1024, 1024, -1}`.
- **Fix (two dex files):**
  - `classes2` `Ltbt;->w` (GCam's FrameMetadata builder), in place, same size: the call to LMC's
    `Lmod/update_data;->getBlackLevel(Lpnu;[F)[F` (pc 1840) jumps into a dead block (pc 1871–1913, same try range) that
    keeps LMC's result and then asks `Class.forName("acquire").newInstance()` → `BiFunction.apply(driverBlack, lmcBlack)`.
  - `classes5` `acquire.apply` prologue: a `float[]` key with 4 values in [512, 4096) → return the driver's array (DCG
    only, not 50 MP `on()`), else LMC's value. Log ≤ every 2 s: `X96_375 DCG black from the camera driver [..] cam N`.
- **Checks:** a small Dalvik interpreter (`rebuild/X96_375/test375.py`) ran the built `tbt.w` path: 17 checks pass
  (374 fails the first). tyck / outsck / dexlayck / refck 0.
- **Device result** (log 8bf4c977): 40 `X96_375` lines, black 1030.75 / 1025.5 used, near-black B/G from 5.9 to
  0.1–0.2. Owner: "I think it's better."

### 3.2 Sharpness: X96_376 withdrawn, X96_377 logging, the real lever found

- X96_376 cut the DCG Sabre sharpening table (main ×0.85, tele ×0.93) through `X96Cfa187.t`. Owner's 4 pairs:
  −19 / +13 / 0 / −2 % — no consistent change. **Withdrawn.**
- X96_377 read the running library's values from the camera process (`/proc/self/maps` base + `sun.misc.Unsafe.getInt`)
  on each DCG shot. Result: **LMC's lib patcher really writes into the running J0qZ library.**
- **The lever is "Main Sharpening Coefficient"** (LMC patcher → Sharpening). It replaces the per-shot load
  `ldr s1, [x28, #0xeb8]` at `0x33eac40` with an `fmov` immediate. Measured on the owner's pairs (same scene, fine / coarse
  edge energy, natively cropped, no warping):
  - DCG main 0.375 vs default: edges −12…−23 %, fine detail −22…−29 %.
  - 50 MP main: 0.75 = −13…−20 % vs 1.0; 0.5 ≈ 0.75.
  - 50 MP tele: 0.75 = −2…−15 %, 0.5 = −9…−24 %.
- **Owner's settings now (in his XMLs, no build needed):** DCG main 0.375, 50 MP 0.75, tele 0.75.
- Things that barely move DCG main: the Sabre table, Sabre Luma L3/L4 (−1…−8 %).
- **Caveat — "Sabre Sharp Tuning multiplier":** it multiplies Google's *stock* values, so with J0qZ it re-enables J0qZ's
  disabled L6 (−1) and L8 (0). Don't use it on J0qZ.
- J0qZ96x vs the APK's lib: 196 patcher addresses differ (sharpen strength A/B 0.5 / 0; Sabre Sharp 2, Contrast and
  Sabre Sharp 3 = 0; Sharp L1 GID14 = 3.6 at every level; Sabre Luma L1 = 1, L2 = 3, L3–L5 = 0; chroma denoise halved;
  MicroContrastBlack2 1.5). Reproduce with `tools/lib_patch_values.py` (section 6).

### 3.3 X96_378 — motion profile

- Owner's idea: a profile for moving subjects. Answers he chose: trigger = *ZSL frames ≤ 5*; shutter 1/100 s; ISO up to
  2× the caps; 50 MP (GR1 / GR3 / ER / SR) and DCG 12 MP.
- **How to use:** copy a profile (owner: P2 "motion"), then in LMC → Fix → Number of frames → **ZSL Mode = 1–5 on every
  lens**. Every normal profile keeps ZSL frames ≥ 6 (LMC's 0 / default = 7).
- 50 MP ZSL: `balET254` / `balISO254` (mode 0, callers `fire150`, `zsl186`): ET > 10 ms → 10 ms, ISO × ET / 10 ms, cap
  3200 main / UW, 1600 tele / TC (beyond the cap GCam brightens). 254's longer-shutter trade is skipped.
- DCG ZSL (not HDR+e, `acquire.he()`): `X96V.pv` at the plan-ISO read: ET > 10 ms → 10 ms, plan ISO × ET / 10 ms, then
  the 335 / 336 / 374 rules (top 3200).
- Limits: HDR+e is never changed; the viewfinder frames GCam keeps for DCG ZSL are exposed by the driver and stay as
  they are.
- **Device result** (log 414b6a40): `X96_378 MOTION` lines, EXIF 1/100 s.

### 3.4 The motion profile's 3 MB photos — an LMC profile bug, not ours

- Symptom: same settings, main profile 1/100 s → 21 MB; motion profile → 3.2–3.4 MB, softer, heavier denoise.
- GCam's report in the JPEG showed `Gcam version: 1.0.695519190` (the APK's **stock** library) for the motion shot
  instead of `1.0.J0qZ96xxx`.
- Cause: LMC loads the library **once at app start** (`Lmod/add;->patch_on_start` → `Lmod/lib/custom;->StartWithMainLib`)
  from the key `pref_custom_lib_selection_key` + profile tag (`_p2`…`_p6`; P1 none) + lens suffix (`''`, `_2`…`_5`).
  If that value is not a `.so`, it silently loads the stock `gcastartup`. A copied profile shows the library in settings
  but its own key was empty.
- **Fix (owner did it, settled):** re-pick the J0qZ library inside each profile (on the main lens) and restart the app.
- Tip: when a photo looks oddly small or soft, check `Gcam version` with `tools/gcam_shotlog` first.

## 4. Owner's standing decisions (respect these)

- Colour corrections off by default; WB / warmth set by the owner in settings.
- No warm-up without agreement. **Pre-warm on cold start is banned** (it froze the phone).
- New features on by default, each with a txt file in `Download` to disable it.
- 12 MP modes keep GCam's own shutter choices (fast capture); no shutter stretching there.
- DCG night Sabre Brightness boost stays (350: main 1.25, tele 1.5).
- DCG and Fullres use **separate XMLs**; per-mode sharpening / denoise is tuned in the XMLs and LMC's patcher, so no
  per-mode sharpness builds.
- GCam's own merges and processing stay; no own merge pipeline.
- The burst merge is always on; fewer frames are better than losing the merge.
- X9U: no library bundled in the APK.
- Credits: Ed (RawR) code only where permitted (ER remosaic, RAWR NTRL tone; GPL-3.0); MSL, Ray, juhana, Jacob — ideas
  only, no copied code. The RawR source zip is reference only.

## 5. DCG facts (vivo X300 Ultra)

- The DCG driver multiplies the requested ISO by 8 (335 sends ISO ÷ 8); DCG top ISO 3200 (337).
- 14-bit DCG RAW, black ≈ 1024 nominal, per-frame driver values are right (375 uses them).
- 374: above ISO 3200 GCam's shutter is kept (no stretch) → DCG HDR+e as fast as Fullres.
- 353 defringe, 354 night 6 frames only in ZSL, 338 night 7 fps, 339 night ZSL 6 fresh frames.
- Not verified yet (from the DCG audit): UW mode 23 ×8 rule / clip level; weaker colour matrix of still frames vs
  viewfinder frames (DCG HDR+e may be less saturated than ZSL).

## 6. How to build and check

Build scripts live in each `rebuild/X96_<n>/` folder with copies of the tools they need.

```sh
cd rebuild/X96_378
python3 build378.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_378_UNSIGNED.apk   # parent hash is checked
python3 ../../tools/dex/tyck.py classes5.dex
python3 ../../tools/dex/outsck.py classes5.dex
python3 ../../tools/dex/dexlayck.py classes5.dex
python3 ../../tools/dex/refck.py classes5.dex <other classes*.dex>   # --only 'Lcls;' for one class
```

- **classes5 edits** go through `reloc306.py`'s assembler `A()`: `p.IN[method] = {pc: block}` inserts before `pc`
  (a label at the block's end = the original pc), `p.REPL` replaces same-length code. New strings are allowed; new
  method ids or types are not.
- **Other dex files** (e.g. classes2 for 375, classes6 for 372) are edited in place, same size: patch the words, then
  recompute the SHA-1 signature (`b[12:32] = sha1(b[32:])`) and adler32 (`b[8:12]`).
- Read code with `tools/dex/dex.py` (`Dex(path)`: `.find`, `.insns`, `.dis`, `.xrefs`, `.xrefs_string`).
- Every build: all four checkers 0 problems, every other method equal to the parent, APK alignment / CRC checked, and the
  disassembly of the new code read. For risky paths, run them in a small interpreter like `test375.py`. No blind builds.
- **GCam's report from a photo:** `python3 -I tools/gcam_shotlog/gcam_shotlog.py IMG.jpg --frames` — library version,
  black levels, noise model, merge, per-frame exposure / gain ([README](../tools/gcam_shotlog/README.md)).
- **Patcher values of two libraries:** `python3 tools/lib_patch_values.py classes4.dex libA.so libB.so`. LMC patcher
  addresses = static `adr_*` fields of `Lcom/RamPatcher$1;` in classes4.
- **Comparing sharpness / noise between photos:** same scene; locate the same region with ORB / phase correlation, crop
  each image natively (no resampling — warping blurs and biases), then fine / coarse ratio on the top 5–10 % edges
  (Gaussian 1.2 vs 4) plus mean fine energy.

### Commit rules

- Stage `.py` / `.md` files explicitly. Never commit APKs, keys, logs, photos, vivo / J0qZ libraries, MSL code, `.so`,
  `.dex` (build folders hold untracked `base*.dex` / `classes*.dex`), GCam's GLSL or XMLs.
- `rebuild/X96_282/` and `rebuild/X96_373/` stay untracked.
- No force-push (denied); `git reset --hard` is blocked, `--soft` works.

## 7. Other lines

- **X9U (OPPO Find X9 Ultra):** X9U_006 = X9U_005 (skip frames taken while the lens moves) + the 365 done toast, on
  X96_362, burst 32 + 8 (the OPPO driver differs; Jacob's port uses 32 + 8). Not yet ported from X96: 366–375, 378.
  Candidates: 371 (smooth viewfinder), 372 (no ZSL ring), 374 / 375 only if the X9U has a DCG-like 14-bit mode.
- **X200U (vivo X200 Ultra):** V2.6 = V2.4 + V2.5's X300 noise / sharpness defaults (267 / 243 off, 154 cut removed,
  GR1 sharpness ×1.05) + the done toast at the right moment (when GCam has every frame it needs; V2.5's came too early).
  V2.4 is X96_174 + 281 code, so 358 capture work, tele longer shutter, 32 + 8 burst and lens skip are not portable.
  Notes: [README_X200U_V21](../rebuild/X200U_V2_1/README_X200U_V21.md).

## 8. Open items and ideas (none requested yet)

1. **HDR+e motion cap** — 378 leaves HDR+e alone; a capped HDR+e in the motion profile is possible.
2. **Faster DCG viewfinder frames in the motion profile** — ZSL keeps driver-exposed viewfinder frames.
3. **LMC library fallback** — make `StartWithMainLib` fall back to the P1 library when a profile's key is empty (not
   needed now; the owner re-picked).
4. From the X300U audit: lens switch restarts the app (drop LMC's 500 ms sleep cheaply; in-process switch is large);
   first-shot cold freeze (data: bug report after a freeze); `x96_keys310_on.txt` test; frame count by light; on the
   Mac with real Java: live viewfinder during the burst, one request type for 50 MP shots.
5. Port 371 / 372 to X9U; check Martin's reported app exits with his next log.
