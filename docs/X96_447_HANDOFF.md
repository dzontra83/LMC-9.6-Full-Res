# X96 447 handoff — vivo X300 Ultra (V2562), 2026-12-21

**Current build: X96_447b** (unsigned; owner signs) = 446c + LMC's JPG Uncompressed switch per profile (DCG on,
main off by default). Replaces 447. Only `classes5.dex` changed (`acquire.pf()`, plus the build marker in
`acquire.run()`). Build: `rebuild/X96_447/build447b.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_447b_UNSIGNED.apk`;
hashes in `rebuild/X96_447/SHA256SUMS.txt`.

| Build | What | Status |
|---|---|---|
| 447 | DCG keys forced 1, main keys forced 0 | superseded: the switch always showed off and turning it on in DCG reset it (owner log 08:22) |
| **447b** | switch per profile: remembered for DCG and main, loaded on profile change | **current**; owner: works (08:32). But LMC's switch itself turns highlights pink (§ JPEG below), so the owner keeps it **off** and uses HEX patches instead |

**Owner's JPEG setup (2026-12-21, LMC HEX Manual, per profile and per lens; not in the APK):**

| Profile | HEX Manual | Result |
|---|---|---|
| DCG (12 MP) | `0554C4F0` → `35008052` (scale 1) and `05DE3938` → `2004000F` (4:4:4) | ~quality 99, 4:4:4, ~7 MB |
| Main (50 MP) | `05DE3938` → `2004000F` (4:4:4) | J0qZ scale 6 (~quality 97), 4:4:4, ~18 MB |

LMC's JPG Uncompressed switch: **off** in both profiles, plus `Download/x96_jpg447_off.txt` so 447b never sets it again
(447b's DCG default is "on"). Verified on owner JPEGs 11:18–11:20: DCG `11/11/11` sampling, DQT all 1; 50 MP GR1
`11/11/11`, DQT 1–5. Reinstall / config load: re-enter these patches.

## Status since 446c
- 445d UW correction: owner OK. 446c front camera (DCG → front): owner OK.
- §3/§4 of `X96_446_HANDOFF.md` **dropped**: the owner removed the g512 library and sets DCG brightness / ISO in LMC
  settings himself. The DCG GCam-logic plan (exposure bias, longer ZSL shutter, analog ceiling, one-frame HDR) is not
  wanted; DCG is good as is.

## How LMC's "JPG Uncompressed" works (9.6)
- Not a Java setting: `com.RamPatcher.NoiseModelLock()` → `xPatchSet("pref_jpg_quality_key", adr_jpgquality,
  "15008052")`. `adr_jpgquality` = `0x554c4f0`; there GCam does `mov w21, w0` (result of the JPEG quality-scaling
  function) and passes w21 as the scale to both quant-table calls. The patch is `mov w21, #0` → scale 0 → every quant
  value 1 = **JPEG quality 100**. Normal GCam JPEGs are quality ~95 (not checked on this build).
- One-way: `xPatchSet` only writes when the key is non-zero, never restores. Off again only after a process restart.
- Runs at every camera open (`RamPatcher(1)` from `mod.update_data.UpdateData`, called by `tbt.<init>`) and at start.
- Key read: `LensValue.SetLensKeyValue` → `pref_jpg_quality_key` + profile tag (`_p2` for profile 2 = DCG, `_p3`…)
  + lens tag from `pref_aux_key` (0 → none, 1–4 → `_2`…`_5`). The LMC Tweaks switch is a plain global preference and
  only writes `pref_jpg_quality_key` (main profile, aux 0). So the switch looked global (owner video 08:03) but never
  reached DCG; the DCG XML's `pref_jpg_quality_key_p2 = 1` was what counted there.

## 447 change (`acquire.pf()`, superseded)
- At the DCG return (old pc 861) and the common end of every other path (old pc 1068): keys set when different, one
  commit: `pref_jpg_quality_key_p2`, `_p2_2`…`_p2_5` = `1`; `pref_jpg_quality_key`, `_2`…`_5` = `0`.
  Log `X96_447 JPG uncompressed: DCG on, main off (keys set)`.
- DCG with a camera open: System property `X96JPG447 = 1`.
- Main / front end with `X96JPG447` set (DCG → main in the same process): `X96RST` + `rst()`, log
  `X96_447 DCG -> main: restarting so the main profile saves normal JPEG`. Usually replaces the resolution restart
  (main 50 MP ↔ DCG 12 MP), so still one restart.
- Off: `Download/x96_jpg447_off.txt` (switch and keys back to LMC).
- The LMC Tweaks switch now only shows the main setting and is reset to off at the next setting change.
- Static checks: only `classes5.dex` differs (2566 entries checked); `pf` jumps into the old return points land on the
  new blocks; androguard parses the dex. Not run on the phone yet.

## 447b change (`acquire.pf()`, same two places as 447)
- `x96_jpg447_last` = profile seen last (`dcg` / `main`). Same profile: the switch (`pref_jpg_quality_key`) is this
  profile's value → stored in `x96_jpg447_dcg` / `x96_jpg447_main`. Profile changed: the stored value is put back into
  the switch. Defaults DCG `1`, main `0`. Anything but `1` counts as `0`.
- That value goes to the profile's keys: DCG `_p2`, `_p2_2`…`_p2_5`; main plain, `_2`…`_5`, `_front`. One commit, only
  when something differs. Log `X96_447b JPG uncompressed (per profile) set: dcg|main`.
- Value `1` with a camera open → `X96JPG447 = 1`. Value `0` with `X96JPG447` set (DCG → main, or switched off) →
  `X96RST` + `rst()`, log `X96_447b JPG uncompressed now off -> restarting the camera app`.
- LMC restarts the app by itself after the switch is changed (seen in the 447 log), so switching on takes effect then.
- Off: `Download/x96_jpg447_off.txt`.
- Static checks as 447; androguard parses the dex. Not run on the phone yet.

## JPEG in GCam / J0qZ96x — findings (2026-12-21)
- **`0x554C4F0` is in `ConfigureCompression` (`jpg_helper_encode.cc`)**, used by the photo JPEG *and* by
  `EncodeHdrGainMapAsJpg` (HDR gain map). Bundled lib: `mov w21, w0` (scale from quality). **J0qZ96x already has
  `D5008052` = `mov w21, #6`** (fixed scale 6 ≈ quality 97; GCam's quality is ignored).
- LMC's switch writes `mov w21, #0` (scale 0) → **pink highlights** (windows, lamps) on every lens where it is on
  (owner A/B 10:49: pink gone with the switch off). Scale 1 (`35008052`) is clean (owner 11:05). Cause of the pink not
  proven; likely the gain-map path (GCam uses the gain map in FinishImage highlight recovery).
- Dead ends (no effect with J0qZ, its fixed scale wins): `ShotParams::final_jpg_quality` default 95 at `0x32AFA74`
  (`EB0B8052`, field `+0xD0`); JNI `JpegUtilNative.compressJpegFromYUV420spNative` quality (Java constant 95,
  `const/16 v21, 95` in `JpegUtilNative.a`; native load `0x25D15D0` `F61B43B9`).
- **4:4:4:** libjpeg default colourspace loads component-0 sampling from `.rodata 0x6B0740` = (2,2,0,0) at
  `0x5DE3938` (`ldr q0, [x9,#0x740]`). Patch `movi v0.2s, #1` (`2004000F`) → (1,1,0,0). Only the **RGB writer**
  (`WriteJpgRgbCommon`, `jpeg_write_scanlines`) uses the default; the **YUV writer** (`WriteJpgYuvCommon`, raw data)
  sets 2×2 / 1×1 itself after `ConfigureCompression`, so it stays 4:2:0 and cannot break. Owner photos (DCG and 50 MP
  GR1) go through the RGB writer.
- J0qZ96x vs bundled `libgcastartup.so`: same size (150 502 976), 1119 bytes differ, all in code; every address above
  is identical except `0x554C4F0`.

## Crash 2026-12-21 08:31 (pid 20425, DCG tele night ZSL) — GCam, not X96
- `SIGSEGV / SEGV_ACCERR` in `GcamCapture`, pc `0x5FB2720` = `ldaddal w0 = -1` (counter decrement) called from
  `0x5F63974`; caller `ThreadPoolTaskSystem::Task` run loop (`0x5EFCE6C`, decrement of task `+0x88`), outer frame in
  `MeasureMeanSignalLevelNormalized` (`measure_mean_signal_level.cc`, `…LumaHalide`). The task's memory (a large scudo
  block) was already freed: use-after-free race in GCam's thread pool. ~250 ms after the shutter; X96_339 had raised
  payload frames 2 → 6. Once only (the same shot worked after the restart). If it repeats in DCG night ZSL: add an off
  switch for 339 and test. Tombstone pc/lr pages are identical in J0qZ96x and the bundled lib.
- For the next one: `logcat -G 16M`; root logger `su -c 'nohup logcat -b main,system,crash -v threadtime -f
  /sdcard/Download/lc/log.txt -r 16384 -n 4 &'`; tombstone from `/data/tombstones/`.

## Upgrade ideas (2026-12-21, owner chose; nothing built yet)
1. **GCam's own exposure bracketing** (HDR+ with bracketing: long frame(s) merged by GCam's spatial merge). The lib has
   `BuildPayloadBurstSpecOptions default_min/max_bracketing_frames`, `recompute_bracketed_black_levels`,
   `weighted_fraction_of_pixels_from_long_exposure` and `Detected bracketed shot with TET ratio of %f (limit is %f).
   Dropping all bracketed frames.` First check (no build) whether GCam drops X96's bracketed frames:
   `logcat -d | grep -iE "bracketed|TET ratio|long_exposure|X96_149|X96_157"` (adb shell, no root). LADB failed for
   the owner on 2026-12-21; not yet done.
2. Ultra HDR gain-map JPEG (`EncodeHdrGainMapAsJpg` present; check for an LMC flag first).
3. In-sensor 2× zoom on the main (`EnableInsensorZoom` / `EnableSnapshotOnlyInsensorZoom` on camera 0) for 1.4–2.4×.
4. 25 MP the GCam way (per-frame resample to 5792 × 4344, GCam merges; 8.3 did own merge + Lanczos-3 resample).
5. UW 50 MP frame interval 225–245 ms (others 50–100 ms).

Not wanted / rejected: own merge, DCG noise model, Ray's DR / neural pipeline (reviewed only as background; nothing
taken), `simultaneous_merge_and_finish` (lib `0x32AE88C` / eager `0x32AE8A8`, `E8079F1A`), LMC "Stitch all frames"
(`lib_unlimitedpayload_key`: NOPs `discardframeswithlowestscore`, bracketed sharpness threshold 0).
