# X96 446c handoff — vivo X300 Ultra (V2562), 2026-12-20

**Current build: X96_446c** (unsigned; owner signs). Parent chain: 444 → 445 (UW lens correction, final = 445d) →
446c (front camera mode switch). Plus a **patched GCam library** selected per profile in LMC (DCG brightness), see §3.
Everything in 444 (soft lens switch, 443 night snapshot queue, 444 defaults) is unchanged.

| Build | What | Status |
|---|---|---|
| 445 / 445b / 445c | UW correction on final RGB; b: load libx96hl382 ourselves; c: drop `/proc/self/maps` check (refused GCam's write view, rows=-5) | superseded |
| **445d** | UW correction with **vivo's factory calibration** | in 446c |
| 446 / 446b | front = 12 MP + main profile; b: restart relaunches on the front (`USE_FRONT_CAMERA`), restore only on front→rear | superseded |
| **446c** | + restart when the **profile** changes (DCG → front gave black frames) | **current** |
| 446d / 446e | tests: patched `libgcastartup.so` inside the APK | dead end: LMC loads the custom library from `/sdcard/LMC/9.6/LIB`, the APK copy is never used |

Hashes: `rebuild/X96_446/SHA256SUMS.txt` (APK bytes differ between zlib builds; dex / lib hashes are the check).

## 1. 445d — ultra-wide lens correction (12 MP / DCG and 50 MP)

- vivo reports `android.lens.distortion = 0` for every lens and has no `distortionCorrection` modes. The stock app
  corrects in VAS (vivo algorithm service) with `vivo.control.distortion_correction` and its own calibration.
- vivo calibration, from `/vendor/camera3rd/nti/LDC_packdata.dat` (doubles; read by `/odm/etc/vas/previewDistortion/
  previewDC_params.json`, woiRect 0,0,4096,3072): fx 1698.182744, fy 1696.500137, cx 2042.360233, cy 1548.313918,
  OpenCV **rational** model k1 −0.051307, k2 0.015171, p1 0.000123, p2 0.000357, k3 0, k4 0, k5 −0.023536, k6 0.014256,
  in **sensor orientation** (the landscape JPEG is the buffer rotated 180°). Checked on the owner's 10 checkerboard shots:
  RMS 2.21 px (own fit 2.45 px). g ≥ 0.918: corners cropped like stock, no empty borders.
- Where: `acquire.rg` (GCam's final RGB, before `crg212` / JPEG). Only when `X96ID == '4'`, 3 channels, width 8192 or 4096.
  Native mode 4 in `libx96hl382.so` (`rebuild/X96_445/native/hl445.c` = 382 modes 1–3 unchanged + `ldc445.h`), in place:
  rows above cy top-down, below bottom-up, ring of 8 original rows per pass + saved band cy±8 (max outward source shift
  0.49 px). Host test vs out-of-place remap: max diff 1 level. Time ~0.2 s (12 MP), ~0.8 s (50 MP).
- rg loads `libx96hl382` itself if nobody did (423 pinned the 382 RAW clip / RGB check off, hp278 never loads it).
- Log `X96_445 UW lens correction rows (<0 = refused)=3072|6144`. Off: `Download/x96_uwldc445_off.txt`.
- Known gap: X96ID is the camera open at final-RGB time; a UW photo still processing after a switch away stays
  uncorrected (a non-UW photo is never corrected: size check). DNG not corrected.
- Owner 21:29: "correction works". Comparison vs stock not yet done from the same spot.

## 2. 446c — front camera always on main profile, 12 MP

- Front works only on main profile + 12 MP. 50 MP: GCam's resolution flips after the switch and X96_076 restarts the
  app mid-shot. DCG: the front frames got DCG levels (black 1024, white 8650 on a 10-bit sensor, black 64) → black or
  ~3 stops dark (owner photos 22:11).
- `acquire.apply` camera-open hook: `X96OPEN445` = opened id, previous id → `X96PREV446`, then `pf()`.
- `acquire.pf()` new block: front open → P2 → P1 and 50 MP → 12 MP (remembered in `x96_front_prof446` /
  `x96_front_res446`), one commit; restart if the profile changed (`X96RST` set so chk does not restart twice).
  Rear open with `X96PREV446 == '1'` → restore + restart if the profile changed. 426/428 logic skipped while on front.
- `acquire.rst()`: when the front is open the relaunch intent gets `android.intent.extra.USE_FRONT_CAMERA = true`
  (reflection; field ids `Boolean.TYPE` / `Boolean.TRUE` added), the way LMC's own front restart does it.
- Logs `X96_446 front camera: …`, `X96_446 rear camera: …`, `X96_446 restart stays on the front camera`,
  `X96_446 profile changed -> restarting the camera app`. Off: `x96_front446_off.txt`.
- Tested: 50 MP → front → rear OK (22:05). DCG → front with 446c: owner installed, result not yet confirmed.
- Limit: closed on front, reopened on rear → stays 12 MP / P1 until the next front → rear switch.
- Facing is not stored in SharedPreferences (front / rear dumps identical), hence the open hook.

## 3. DCG brightness — patched GCam library (no APK change)

**Cause (GCam's own JPEG report, `tools/gcam_shotlog`):** `shot_max_tet = base frame ET × max_overall_gain`, and
`max_overall_gain = 102` (Pixel tuning, sensor ID 14). DCG ZSL frames are 1/25 s viewfinder frames at 64× (main) /
128× (tele) analog → "Desired short TET 9892 ms clamped to 4080 ms. Image may look 59% darker"; tele even ×0.58.
RawR captured the same light (1/22 s ISO 3200 / 6400) and simply brightens more.

**Where the 102 lives:** tuning constructor `0x54B68A0` loads the pair (16.6, 102.0) from `.rodata 0x6AB7D0` into
Tuning `+0x1F8` (max_post_capture_gain non-ZSL) / `+0x1FC` (max_overall_gain); caiman overrides the gains to 26.5,
keeps 102. **Patch: float at file offset `0x6AB7D4` `00 00 cc 42` → `00 00 00 44` (512).** (`0x54BBDD4` = an
unused default CaptureParams, wrong spot.) LMC HEX Manual does not work for this: it patches RAM after GCam built
its tuning.

**Which library is loaded:** LMC copies the profile's Custom Library `/sdcard/LMC/9.6/LIB/J0qZ96x.so` to
`files/libgcastartup.so` on every start (the APK's `lib/arm64-v8a/libgcastartup.so` is never used). So:
`tools/lib_patch/make_g512.sh` makes `J0qZ96x_g512.so`; select it in LMC **Settings → Photo Processing → Library
Settings → Custom Library** (per profile).

**Result (owner 22:54–22:57, DCG with g512):** report `max_overall_gain 512`, no "darker" warnings. Brightness (mean):
35 mm 19 → 67, 85 mm 23 → 45/47. 50 MP 85 mm (23:00): ×1.33 → ×1.72 digital, mean 75 → 82, no extra clipping.
Analog untouched (X96 DCG caps main 3200, tele / UW 6400). Owner uses g512 on DCG; fine on other profiles too.

**DCG noise model: closed.** Owner runs noise coefficient 0.01 and DCG stays clean → the frames really are clean;
GCam's flat DCG noise model does not matter in practice (supersedes the "next" list in `X96_DCG_FINDINGS.md`).

## 4. Next — "DCG logic in GCam" (owner: do all, in this order)

1. **Expose for DCG highlight room**: patch AE brightness tuning in the DCG library (shotlog shows
   `general_brightness_preference`, `long_ae_brightness_bias` = 0; short-TET target) e.g. short +1 EV. Find the
   tuning offsets the same way as `+0x1FC` (stores in the tuning constructor around `0x54B4000–0x54BC000`,
   caiman block near `0x54B8F70`). Deliver as `J0qZ96x_dcg.so` (512 + bias), compare with g512 on one scene.
2. **Longer DCG ZSL shutter** in dark scenes (1/15–1/10 s, analog caps unchanged): X96_374 stretch code exists,
   pinned off in 423 (`flag154`); unpin for DCG / rework. Costs viewfinder smoothness and motion blur.
3. **True analog ceiling to GCam** for DCG (main 3200, tele / UW 6400 instead of characteristics 1600 / 800):
   `tbt.B(pnu)` reads `SENSOR_MAX_ANALOG_SENSITIVITY` via `pnu.o` → LMC `mod/FixReso.getFixedObjectValue` (classes4)
   or an X96 override, DCG only. Bookkeeping only.
4. **One-frame HDR** (more frames at the same exposure instead of a dark short frame) — only after 1 and 2.

## Other findings this round
- UW 50 MP is slower to capture: frames arrive every ~225–245 ms (advertised 33 ms min frame duration), main / tele
  50–100 ms. Owner keeps 17 frames (no UW frame limit).
- Cold start fail 21:24: vivo camera provider abort (`tombstone_31`, `libvcf_session.so buildOLInfo`, "ol request(153)
  error from platform") on the first UW 50 MP burst after a crashed session; X96 stall recovery restarted the camera.
  Not X96 / GCam code. Watch only.
- `cmd media.camera watch` is refused on vivo ("Failed transaction").
- Credits: MSL GCam mod by Juhana (lens restart idea → soft lens switch), in README and 444 handoff.
