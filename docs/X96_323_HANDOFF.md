# X96_323 / 324 handoff — 11 December 2026 (current)

> ## ✅ LANDSCAPE AUTOFOCUS FIXED (323)
> The 50 MP preview AF "spiking" (mostly in landscape) is solved: the session and preview no longer send
> `vivo.control.scenery.subfunction` and send `vivo.control.session.uiSwitch_state = 0` — the stock **Photo** values
> instead of the copied **Landscape/Pro** values. Owner: *"perfect now, not a single spike"*.
> Full write-up, evidence and the fix for RawR/Ray: **[LANDSCAPE_AF_FIX.md](LANDSCAPE_AF_FIX.md)**.

## Current build
- **X9U handoff (23:35): X9U_001 saved no 50 MP picture; causes + X9U_002 plan in [X9U_HANDOFF.md](X9U_HANDOFF.md)**
- **X9U_001 (test, OPPO Find X9 Ultra only): from X96_356**: qti full-res mode 13/5/8/25 on cameras 2/3/4/5, camera→lens-role map, vivo keys removed, plan ISO limit 12800 (fixes the +2 EV night HDR+e). See `rebuild/X9U_001/READMEX9U_001.md`.
- **X96_358 (test, on 356): taking 50 MP pictures** — burst sized to what GCam merges (6 at once + paced, first frame alone), progress on GCam's ring in HDR+ and HDR+e, right colours for the stand-in, viewfinder reopens by itself after a driver crash. Measurements, what did not work and next steps: [X96_358_HANDOFF.md](X96_358_HANDOFF.md); build: `rebuild/X96_358/README358.md`.
- **Second-opinion handoff (cold start, frame handling): [X96_356_HANDOFF_SECOND_OPINION.md](X96_356_HANDOFF_SECOND_OPINION.md)**
- **X96_356 (tested 21:01–21:09: works, no speed gain, +2.9 GB RAM per shot; leave OFF): 50 MP staging stage 1, opt-in (Experimental item 7)**: GR1 / GR3 frames copied into libtbin pool buffers when GCam takes them, camera Image closed at once, GCam gets an X96F on the copy. Off = 355. See `rebuild/X96_356/README356.md`.
- **X96_355 (test): 12 MP HDR+e = LMC HDR+e frame count, no limit** (GCam's own -1 plan gave 11). 12 MP ZSL / 50 MP unchanged. See `rebuild/X96_355/README355.md`.
- **X96_354 (test): 339 DCG night 6 frames only for ZSL** — 339 also turned HDR+e's `-1` into 6 (owner: DCG HDR+e only 6 frames). Now GCam values ≤ 0 are left alone. See `rebuild/X96_354/README354.md`.
- **X96_353 (test): DCG defringe** — acquire.rg passes strength 2 (X96_117 defringe) to libtbin rgb_run when X96DCG339 is a camera id. Non-DCG unchanged. See `rebuild/X96_353/README353.md`.
- **X96_352 (CONFIRMED 12:06: +0/+4/+3/+8 written, read back, no crash): 351 SIGILL fix** — the word is `fmov s3,#1.0` = 03 10 2E 1E; LMC readRegion prints bytes `%X` right-padded (03 → "30"). Check unchanged, write byte 0 = 0x03 (llvm-mc verified 1.0 / 1.25 / 1.5). See `rebuild/X96_352/README352.md`.
- **X96_351 (FAILED: SIGILL, fixed in 352): 350 fix** — readRegion returns the word before + the word at the address; the patched word is `fmov s16` (30102E1E = 1.0). Check found[8..9]=30 / [14..15]=1E, write byte 0 = 0x30. See `rebuild/X96_351/README351.md`.
- **X96_350 (FAILED check, fixed in 351): DCG Sabre Brightness by light** — DCG still requests: viewfinder ISO ≤1600 → 1.0, ramps in 1/16 steps to 1.25 (main) / 1.5 (tele, TC) at ISO ≥3200; UW 1.0. Written via RamPatcher.setBytes (blank instance, as dg), after checking the fmov s3 at adr_SabreBrightness. DCG XML Sabre Brightness = 1.0. Main DCG digital gain: LMC "Disable Digital ISO Gain" on main (owner set it, 11:37 shots good). See `rebuild/X96_350/README350.md`.
- **X96_349 (test): XML load keeps the selected lens (`pref_aux_key`) too.** 348 result: driver ignores the boost request (refBoost still 200); fix = LMC per-lens "Disable Digital ISO Gain" ON for main in the DCG XML (GCam tbt.w then uses digital gain 1.0). See `rebuild/X96_349/README349.md`.
- **X96_348 (test): main DCG overexposure** — main DCG results report post-RAW boost 200 (tele / non-DCG 100), GCam applies it → +1 EV. pv now requests `postRawSensitivityBoost = 100` on main DCG requests. Pending after it: DCG Sabre Brightness per lens in low light (main 1.25, tele 1.5), DCG main defringe. See `rebuild/X96_348/README348.md`.
- **X96_347 (test): 342 memory wait removed** — it held the first 50 MP ZSL shot 15 s (counted paced frames; need 2988 vs 2939 MB) and GCam timed out. Now need = at-once × 96 + 300 MB; if short, at-once frames are cut to fit (min 6) and moved to paced, no waiting. See `rebuild/X96_347/README347.md`.
- **X96_346 (test): 345 GR1 fixes ON by default, main camera only** (tele/TC/UW as before). Experimental 5/6 are OFF switches: `x96_gr1sharp346_off.txt`, `x96_gr1noise346_off.txt`. Owner tests: main better (HDR+e −17 % grain, ZSL +9 % detail), tele worse. See `rebuild/X96_346/README346.md`.
- **X96_345 (test): Experimental items 5/6 — GR1 sharpening ×1.05 (`x96_gr1sharp345_on.txt`), GR1 higher noise estimate ZSL 0.65/0.60, HDR+e 0.75 (`x96_gr1noise345_on.txt`)**. User daylight series: GR1 ~75 % more grain than GR3 with the same 17 frames. See `rebuild/X96_345/README345.md`.
- **X96_344 (test): no double restart on XML load** — 343 log: each 12↔50 MP XML load restarted twice (X96_076 saw the reloaded Resolution in the exiting process). classes4 signals `acquire.apply("installed_config")` by reflection before the reload; `acquire.chk` skips while System property `installed_config` is set. See `rebuild/X96_344/README344.md`.
- **X96_343 (test): XML load keeps stream + HDR mode; 235/239 off by default** — the viewfinder XML switcher now keeps the current `quick_save` (ER/GR3/GR1) and `pref_camera_hdr_plus_key` (HDR+/HDR+e), everything else from the XML (classes4 `ModeButton.applyConfigFromPath`). 235 and 239 now opt-in: `x96_gpulow235_on.txt`, `x96_gpusplit239_on.txt`. See `rebuild/X96_343/README343.md`.
- **X96_342 (FAILED, replaced by 347): wait up to 15 s for memory before a 50 MP burst** — 341 log: a quick 2nd HDR+e shot after a cold 1st
  hit 1.0 GB free → maxImages 32 → LOW_MEMORY kill. 341 itself confirmed (0 lost frames, 14.3 s). See README342.
- **X96_341 (CONFIRMED 2026-12-13): cold first 50 MP HDR+e burst 6 at once, rest paced** — 340 log: first burst after a start lost 22/28
  frames twice (HAL BUFFER_LOST, rescued by retries, JPEG ~19 s). See README341.
- **X96_340: 324 stall watchdog OFF by default** (`x96_wd324_on.txt` turns it on; a stall is still logged). Owner saw two
  false restarts after DCG → 50 MP XML switch with processing already started. See README340.
- **Owner 2026-12-13 01:15:** night ZSL darkness is GCam's tone (339's 6 fresh frames did not change brightness). LMC
  Exposure → Sabre Brightness 1.5 (`lib_SabreBrightness_key`, RamPatcher patch at 0x3883958, stock `fmov s3,#1.0`)
  suits both ZSL and HDR+e — no per-mode build (340 idea dropped).
- **X96_339 (test): DCG night ZSL — GCam max payload frames 2 → 6** (12 MP, DCG camera, viewfinder ISO ≥ 3200; default
  on). 338 did nothing (GCam already asks [5, 30]); its fps code is skipped. See README339.
- **X96_338 (NO EFFECT, superseded by 339): DCG night ZSL — viewfinder AE fps range [7, 30]** (default on, DCG + 12 MP + rear, preview/ZSL
  requests). Tele DCG ZSL was 20 ms @ ~5000 per frame. 337 confirmed (531 / 367 ms @ 3200, sharp, clean). See README338.
- **X96_337 (CONFIRMED 2026-12-13): DCG ISO handling default ON (no txt)**; DCG top 3200 (night 336 log: asked 637 → ISO 3200 + boost 3.46);
  plan > 3200 → ask 400 + ET × plan/3200 (≤ 2× ET). 336 floor confirmed (40.9 ms @ 230 → 23.5 ms @ 400). See README337.
- **X96_336 (test): opt-in DCG ISO range 50–800** (`x96_dcgrange336_on.txt` + the 335 switch): plan < 400 → ISO 400 with
  shorter ET (same ET × ISO); plan > 6400 → 6400. GCam's own range left alone (would shift its AE calibration 8×). See
  `rebuild/X96_336/README336.md`.
- **X96_335 (CONFIRMED by owner 2026-12-12 20:10, "much better"): opt-in DCG HDR+e ISO ÷8** — driver multiplies by 8 in DCG
  (asked 287 → sent 50 → delivered 400; 732 → 91 → 727); HDR+e lamps keep their gradient. ZSL unchanged.
  Details: (`Download/x96_dcgiso335_on.txt`) on exact 334: 12 MP DCG HDR+e frames came back at
  8.0× GCam's planned ISO (3 stops over → lamps clip; 50 MP GR3 at the plan keeps them). `X96V.pv` divides SENSOR_SENSITIVITY of
  still-capture requests by 8 when the request carries forceSensorMode; logs requested vs new. APK
  `45fb64aa3f4e776f7aceef4f014ecb1fad1c36e35d330021f7db3ce93dd3a179`, [README335](../rebuild/X96_335/README335.md).
- 333/334 verdict: recolours lamp spots to white (works on 3/4–4/4), cannot shrink clipped spots; keep optional, stop tuning.
- Tooling note: tyck / refck do not type-check invoke-interface receivers (335 rev 1 register clash found by reading).
- **X96_334 (test): 333 with the lamp detector widened (bump or spike)** — 333 worked on main ZSL / HDR+e and tele HDR+e
  (18–21 ms on the phone), missed tele ZSL (small core on a big halo). Same switch `x96_lamp333_on.txt`. APK
  `8dbea843d5d5a05f6bf788b513ebb5e11ec7e553227cfac83eee592a27215413`, [README334](../rebuild/X96_334/README334.md).
- **X96_333 (test): opt-in lamp plateau fix in 12 MP** (`Download/x96_lamp333_on.txt`) on exact 332: native pass on GCam's
  final RGB (libx96cfa187 patched in place, `Java_X96Cfa187_c` → `wrap333`, flag bit 24) finds the clipped flat lamp patch
  and renders it neutral white with a soft edge. Bit-exact host test on 59 owner JPEGs. APK
  `82381f3e2749a618c8fd103377f400f4326f33d455d7444cb5edf5dcda1befd7`, [README333](../rebuild/X96_333/README333.md).
- 332 result: AE comp only trades the driver's boost / ISO; keep `x96_hlev332_on.txt` off. HDR+e (GCam plan) did not help lamps.
- **X96_332 (test): opt-in lamp highlight AE for 12 MP DCG** (`Download/x96_hlev332_on.txt`) on exact 331: clipped share of
  12 MP RAW (thresholds 8600 / 16300) drives `aeExposureCompensation` (0 … −10, 0.2-EV-ish steps) on GCam requests.
  12 MP ZSL = viewfinder frames at the driver's exposure; X96 EV offsets 230/231/278/291 are 50 MP-only. APK
  `34b8a73a515ef4497d215855dbf8fa1f051f8ab660f22bf6efaf4cbde04f15b4`, [README332](../rebuild/X96_332/README332.md).
- DCG XML now (owner): white main / UW 8300, tele / TC 15700 (below the clip → lamp spots white, not lavender);
  black mode 1 (driver per frame).
- **X96_331 (test, logging only): RAW level logging** (`Download/x96_levels331_on.txt`) on exact 329: driver per-frame
  dynBlack / dynWhite / post-RAW boost on the zsl line; sampled per-CFA max, n@max, min of 12 MP RAW frames
  (`X96_331 RAW_LEVELS`). Purpose: real DCG white / black for the XML. APK
  `14f112b8e936560e414ed6f65859a9a917e588c7b26d2ac0d198c058be048d76`, [README331](../rebuild/X96_331/README331.md).
- DCG now runs from 329 + an LMC XML (owner's XML switcher): sensor mode via LMC custom key (`pref_c2a_custom_key_*`,
  main 17 / UW 23 / tele 19 / TC 19), white manual 16383, black manual 1024. Confirmed in session dumps. Magenta lamps =
  white too high; 331 measures the real value. 330's in-app hooks are superseded by the XML route.
- **X96_330 (test): opt-in 12 MP DCG for main / tele** (`Download/x96_dcg330_on.txt`): 12 MP requests of camera 3 / 5 get
  `forceSensorMode` 17 / 19; StaticMetadata white level 16383 for them (black stays 64 x4 from LMC); 50 MP untouched.
  Owner recipe from 8.3 P24. Needs LMC raw format RAW_SENSOR for those lenses. APK
  `38d1f5dba68274926275cdcf17722ac59f92a1782221f4e9fb437c14723e4332`, [README330](../rebuild/X96_330/README330.md).
- **X96_329 (CONFIRMED by owner 2026-12-12 — "going strong"): gentle first HDR+e burst per camera session, by default** (328 result: 0 stalls in 6 split
  bursts, 5 of them first shots; +1.1 s only on that first burst). Off: `Download/x96_gentle329_off.txt`. APK
  `acb48d2a3f8525f96752982438a667dc4073c3e0b387f71d23b489331cfdb366`, [README329](../rebuild/X96_329/README329.md).
- **X96_328 (test build, on 326): Experimental item 5 "Gentle HDR+e burst"** — first request alone, rest after its result;
  tests the first-shot HDR+e stall. APK `3eb52ceb9a26549b43edf7c408f561506dddaca652cbba38b37659c25eedadfe`, [README328](../rebuild/X96_328/README328.md).
  327 FAILED (VerifyError: result150 outs 3 < 4 args → no 50 MP bursts); run `tools/dex/outsck.py` on every build.
  Owner 2026-12-12: no ZSL work (true full-res ZSL not pursued); warm-up rejected (froze the viewfinder earlier).
- **X96_326 (logging only, on 324):** UI-build stack, quick re-create detection with logcat dump, logcat dump at onStop —
  to find why the window sometimes closes on entry (log 5f503b5b). APK `9f54b792c5964965feec47948a86c531d68cd80d8a5b852a329f6726d5e8d07b`, [README326](../rebuild/X96_326/README326.md).
- **X96_325 (test build): Experimental items 5 (watchdog off) and 6 (stock Photo keys on 50 MP stills, opt-in)** —
  tests whether the Landscape keys on still requests cause the first-shot stall. APK `45a74815d45b29a23e6a30c2e978648dea1540925fa000cc546d133a407e44ea`, details [README325](../rebuild/X96_325/README325.md).
- **X96_324 (test build): burst stall watchdog** — 323 + automatic camera restart when a burst gets no answer for 5 s. APK `ddc91de42dfc824e2b3866ef0b4e140b7805afdf15f0c44c608d000e6169fac3`, details [README324](../rebuild/X96_324/README324.md).
- **X96_323** (unsigned) `3dcb293579afbab2608f83b52cc08ebd773fae32c1cf78554c6b5229062942ea`,
  classes5 `d42dc408664a3bd76d93e24cb6a94bb9716cad28a6371dbf0a8ec2c062bfccc5`. Parent: exact X96_322.
  Build: `python3 rebuild/X96_323/build323.py XENIUS_X96_322_UNSIGNED.apk XENIUS_X96_323_UNSIGNED.apk`
  (each build script checks its exact parent APK hash; chain 311 → 312 → … → 323).
- Startup marker ends: `X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); NO WARMUP`.
  Session log line: `X96_323 session: stock Photo keys (no scenery.subfunction, uiSwitch_state 0)`.
- Experimental menu (4 items, as 315): long HDR+e frames 0.5 s (314), highlight priority (278), RAW dump (214),
  bright-area EV (291; owner 2026-12-12: it never kicked in in practice — no test needed, nothing pending). Test switches 316–322 are removed (code hard-disabled in place; Download txt files inert).

## What is in 323 (since 311)
| Build | Change | Status |
|---|---|---|
| 311 | UW stripe correction ~3× faster, bit-identical | device-checked |
| 312 | HDR+e keeps GCam's single-group plan when ISO ≤ 1600 | device-checked |
| 313 | burst retry limit 3 → 12 (first-shot magenta fix) | device-checked |
| 314/315 | opt-in 500 ms HDR+e frames (tripod), Experimental item | in menu |
| 316–322 | landscape AF tests (see LANDSCAPE_AF_FIX.md) | removed |
| **323** | **landscape AF fix permanent** | **owner: perfect** |
Details per build: `rebuild/X96_3xx/README3xx.md`; earlier context: [X96_311_HANDOFF.md](X96_311_HANDOFF.md),
[X96_310_HANDOFF.md](X96_310_HANDOFF.md).

## Verified on device (323, log 96e0b382)
- 2 ZSL 50 MP shots after the fix: 40 RAW50 frames 8192×6144, JPEG_EXIF written → full-size capture works without the
  Landscape key.

## Open issues / next steps
1. **Night HDR+e stall (pre-existing, not caused by 323).** Sometimes the first 200 ms HDR+e burst after the camera opens
   gets no answer at all from the HAL (no frames, no failures, preview results stop) until the app is left.
   Seen in 8771d236 (313/315) and 96e0b382 (323): 2 of 9 bursts at ~120–200 ms; no common factor found in our logs
   (time since open, memory, VF state, fallback reason all overlap with successful bursts).
   **324 built (owner OK):** watchdog — no answer within 5 s after the burst → log `X96_324 STALL` and restart the
   camera (LMC onRestart). Root cause still unknown; awaiting device test.
2. **Still-request keys — REJECTED in 325 (stock keys on stills → HAL never answers, 3/3 shots; keep 5/2):** `fire150` / `warmInner282` still send `scenery.subfunction 5` / `uiSwitch_state 2`. Proposed
   as an opt-in switch to match Photo values, then default if full-size stills stay fine.
3. Send the fix to RawR (Ed) and Ray — text in LANDSCAPE_AF_FIX.md.
4. Quality ideas list: [QUALITY_IDEAS.md](QUALITY_IDEAS.md); consistency results: [CONSISTENCY_RESULTS.md](CONSISTENCY_RESULTS.md).

## Rules carried over
Owner signs APKs (deliver unsigned) · Download/x96.txt logging · no warm-up without owner agreement · no native/noise/
merge/shutter-plan changes without a separately justified test · archive failed builds · build from the exact previous APK.

## Tools used for this fix
- `tools/dex/dex.py` (disassembler / xrefs) on VivoCamera.apk (`/system/app/VivoCamera/VivoCamera.apk`, owner-extracted,
  not committed).
- `dumpsys media.camera -m 3a,android.jpeg.orientation` started with `nohup sh -c 'sleep 20; …'` from LADB so the camera
  app stays in front (`cmd media.camera watch` fails with "Failed transaction" on this phone).
