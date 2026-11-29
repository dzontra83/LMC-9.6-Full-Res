
## X96_052 (black level)
- Zip 6 night shot: 9.6 blacks lifted and purple (sky RGB 5/4/11 vs 8.3 2/2/2) - pedestal above the 64 GCam
  assumes, coloured by WB gains (as P336 on 8.3). N.f now estimates the pedestal per RGGB channel from the darkest
  1 % of 64x64 tiles and subtracts it (dithered) when every offset is -1..+3 DN and the tiles are within 8 DN of
  black (-DBLFIX=0 off). Host test: offsets 1.5/0.2/0.2/2.0 -> residual ~0.1 each; bright scene kept. Per-frame log
  "in-place ... | bl R/Gr/Gb/B x100=... fixed|kept". Based on 051A (tone x2.4, no WB bias).

## X96_053 (stale frames)
- Log 11f07eba: 3 of 13 shots (all tele) got one 50 MP frame from the PREVIOUS shot (17-18 s old) as their first
  HDR+ frame: paced captures GCam did not take stay in X96Q, and the next shot polled the queue before our fire
  cleared it. A stale (different-moment) first/base frame makes GCam reject the rest -> looks single-frame. Fix: at
  hgot, compare the 50 MP frame timestamp with the HDR+ frame it replaces (same sensor clock); > 1 s older -> close,
  log "dropped a stale 50 MP frame", wait for a fresh one. Also: bl_fix now runs after nz_measure (052 lost its log).
- Shot at 1795883238556: session InterruptedException after 6 frames, 2 x 12 MP kept (camera closed / switched mid-shot).
- 053/053B VerifyError: my new label "hok" already existed in apply() (X96H handler branch) -> jump into the wrong code. 053C: label renamed "hfresh"; dexgen_base A.L() now asserts on duplicate labels.
- 053C log: bl estimate -22 DN on every tele frame = padding columns (x>=8160, ~20 DN) in the darkest tiles -> always "kept". 053D: tiles limited to qj.w x qj.h.

## X96_054
- 053D + tone x2.4 -> x3.0 (zip 8fc1cd: 9.6 midtones 20-55% brighter than 8.3; user: brightness is the only thing left).

## X96_055 (shot EV)
- 054 (tone x3.0) = same brightness as 053: the gain lever is saturated. Owner: 9.6 median 103, 8.3 57, viewfinder EV -1 -> 82 = reality.
- AeShotParams.g(F)V (classes3) now calls helper.apply(this, Float ev); helper adds -1.0 EV on rear cameras (X96ID not 1/6),
  viewfinder + shot, logged once (X96EVL). Tone back to x2.4.
- Region check (054 / 8.3 / EV-1): lit wall 156/106/132, floor 63/42/52. Owner: bottom of 054 fine, lit areas overdone.
  055B = 055 + HDR ratio cap 1.5 -> 2.5 (GCam may lift shadows more while EV -1 holds the lit areas).
- Tele contrast (zip 44034318): owner had HDR Strength 0.5 + Contrast Tonemap On on _3 -> crushed shadows / hot highlights with EV -1. Both back to Default = fixed (owner 2026-11-28). Keep them Default.

## X96_056 (burst gap)
- 055B = base (EV -1, HDR cap 2.5). Log 3794e72e, tele night ISO 3200 80 ms: frames 1-6 (in flight) then a 1.6 s gap before the
  first paced frame (requests reach the sensor late) -> hand moved -> ghost antenna / blocky sky. Other shots gap ~0.8 s.
  056: 12 in flight + 12 paced (24 total as before) so GCam's ~12 tele frames are one continuous run.

## X96_057 / 057T
- Log 211fdd79: HDR+e shot - the 053 stale rule (vs GCam frame ts) dropped 4 FRESH frames (HDR+e GCam frames are captured
  after ours) -> gap again. ZSL shot: 13 contiguous frames 80 ms apart, GCam orig frames descending (pre-shutter) - ghosting
  not from a gap; hypothesis: ZSL expects frames going back in time / gyro order. 057: stale = ts <= newest 50 MP ts seen
  at fire (X96LTS -> X96FTS). 057T: + tele EV 0 and HDR cap 1.5 (owner idea).
- 057/057T VerifyError: hgot kept the frame ts in v4/v5 and then wrote the props map to v5 (high half). 057B/057TB: ts in v2/v3, X96FTS in v10/v11.
- 057B VerifyError: v10/v11 wide clobbered v11 = the StringBuilder the apply() exception handler uses -> never write v11 in apply(). 057C/057TC: X96FTS in v6/v7.

## X96_058 (queue holes)
- Log a7c36430 (ZSL, 057 and 057T): even with 12 in flight the frames GCam got had 0.5-1 s holes. Cause: our 50 MP queue
  trims at 16 by closing the OLDEST frame; 12 in flight + paced arrive faster than GCam takes them (0.3 s each), so the
  frames GCam needed next were thrown away. 058 (based on 057, tele EV/HDR change dropped): full queue -> drop the new frame.

## X96_059 (in-flight leftovers)
- 058: burst contiguous (log b40a543e) but ghosts remain; orchid crops show LARGE-offset ghost petals = frames from another
  framing. Stale rule X96FTS only covers frames already received at fire; captures of the previous shot still in flight
  (paced, ~3 s tail) arrive after the fire and pass. 059: X96OUT = outstanding captures (+12 at fire, +1 per paced, -1 per
  arrival); at fire X96SKIP = min(X96OUT, 12) if the previous fire was < 6 s ago; the next SKIP arrivals are dropped and logged.

## ZSL ghosting research (2026-11-28)
- 059 log e7021780: ZSL bursts contiguous (0.4-0.7 s), no leftovers -> still ghosts; HDR+e clean. Not a delivery problem.
- LMC "Stitching Method" pref_merge_key (values -1 Default, 0 Wiener, 1 Sabre, 2 Spatial Bayer, 3 Spatial RGB, 4 Auto):
  owner has 1 = Sabre forced on all lenses. Next test: ZSL with Default / Spatial Bayer / Wiener. Fallback: ZSL -> our merge.

## X96_060 (Sabre robustness test)
- Owner: J0qZ lib is tuned for merge 1 (Sabre); merge 3 (Spatial RGB) stops the ZSL ghosting. Sabre/MFSR robustness compares
  frame differences with the noise model (open implementation corrects the robustness ratio with the EXIF affine noise
  coefficients); our gain reports (tone x2.4, ISO-cap lift) and the ER remosaic inflate / reshape noise -> too lenient.
  060: noise hook active in per-frame mode (gate X96T), S x0.5 O x0.5. Note: X96T is never cleared, so 12 MP shots after a
  50 MP shot also get it (fine for the test, fix in the UI step).
- Zip 676cf8 (orchid vs curtain, tele): 9.6 shows the curtain mesh texture printed onto the petals (8.3 clean) = same merge
  ghosting: alignment locks on the high-contrast curtain, the nearer flower is offset by parallax/hand motion, and Sabre blends
  the curtain into the petals. Same fix path as ZSL ghosting (060 noise / robustness test).
- 060 result (zip 741b8e, log bf92d05d, merge 1, ZSL tele x3): orchid petals clean (no curtain texture); night sky at 4x
  brightness shows only a faint trace of the antenna ghost. Owner: fixed. 060 = new base.

## GCam HDR+ makernote decoder (tools/hdrp_decode.py)
- JPEG extended XMP GCamera:HdrPlusMakernote = HDRP+ver, LE u64 XOR xorshift64* stream (state 0x2515606b4a7791cd,
  state = output each word), gzip, protobuf; field 3 = GCam summary text. 060 shots: "Merge frame count: 12", "Merge method:
  sabre", "Merged 12 frames", avg merge factor 0.998 (night) / 0.921 (orchid), SNR x3.5.
- Same logs show: "Payload frame N had too much gain (307.2) ... beyond max 102" and "overall gain for the base frame
  (279x) will exceed the maximum (102x)" = our gain reports (tone x2.4 + ISO-cap lift) exceed the tuning cap; frames 10-11
  (post-shutter) reported gain 122 vs 307 (TET ratio 3.0 inside one burst) and "unknown sharpness score". Follow-up.
- Zip 750440 (main, ISO ~450): HDR+e plan "minfrms 6 maxfrms 11 nframes 11", Max shot capture time inf -> 11 is GCam's maxfrms
  (LMC HDR+e frames = 15), probably a payload limit for 50 MP. ZSL: 10 ZSL (LMC 10) + 2 PSL = 12.
  HDR+e also: "Desired short TET 97.07ms outside of the achievable shot range, clamped to 204.55ms. Image may look 111%
  lighter than intended" + "Desired AE HDR ratio (3.02) exceeds the max HDR ratio (2.50)" -> our inflated gain report sets a TET
  floor that keeps GCam from darkening highlights = the overdone lit areas. Next: stop inflating gain, brightness via EV.

## X96_061 (real gain + 12/50 toggle)
- Toggle = GCam Resolution (Photo settings > Pro, badge top-left), pref_capture_resolution "1" = 50 MP. GCam's pref key
  Llyr.aN (Llzf), observable Ljqb.a, "high-res active" Ljqb.c()Z (callers in capture code) -> patched to return false, so
  GCam never starts its own 50 MP mode (crash). acquire.on() reads the pref (ActivityThread.currentApplication ->
  default SharedPreferences). Gated on on(): createHdrPlusFrame fire, shot EV -1, noise x0.5, HDR cap (now 3.0),
  main static metadata 8192x6144 (open-time: a toggle may need a lens switch / reopen to refresh - check log).
- Scaler gain inflation (tone x2.4, ISO-cap lift) off (behind X96GAIN, never set). Session still always carries the
  50 MP RAW16 reader + vivo high-res keys (as before).

## X96_062 (2026-11-28)
061 test (log fe93ff47): 12 MP works. Toggle 12 -> 50 without restart: our 50 MP frames went to GCam while its static
metadata was still stock 12 MP (GCam reads/caches all cameras' characteristics once per process) -> shots not saved.
062: on() = effective mode = X96RES ("1"/"0", recorded from the toggle at the first StaticMetadata, i.e. what GCam has
cached); pf() = live toggle. run() (camera open + per request): pf() != X96RES -> log, rst() once (X96RST): launch
intent NEW_TASK|CLEAR_TASK + Process.killProcess. Until the restart everything stays in the old mode, so photos save.

## X96_063 (2026-11-28)
062 test (log b38bee4b): restart on toggle works (one restart, then main metadata 8192x6144). Bug: fi() still fired the
50 MP burst in 12 MP mode (fire is in fi, not in createHdrPlusFrame). 063: fi gated on on() at 'fire'.
Open: user says 062 50 MP shots "not processed the same way" (darker / contrasty); needs original JPEGs for makernote.

## X96_064 (2026-11-28)
User: toggling 12<->50 restarts only on the next shutter press (run() = open + capture requests, not preview).
064: reg() (from run(), once per process) registers a helper instance as SharedPreferences listener (held in props
X96L; prefs hold listeners weakly); onSharedPreferenceChanged -> chk() (the X96RES vs pf() compare, moved out of run()).

## X96_065 (2026-11-28)
064: listener restart came before GCam's apply() reached disk -> restarted app read "1" again (50 -> 12 impossible).
065: rst() does prefs.edit().commit() (sync, waits for the queued apply write) + 300 ms sleep before relaunch/kill.

## X96_066 (2026-11-28)
065 test: 12/50 toggle restarts fine both ways. 066: HDR+e in 50 MP mode uses GCam's planned exposure.
- GCam's payload requests are built in Lldp.d (classes2): AE off, SENSOR_EXPOSURE_TIME = Ltbt.f(FrameRequest.a()),
  ISO = analog*digital*Ltbt.u(pnu)[0]; Lldp.b(.., FrameRequestVector, Lpro, int count) loops over the frames
  (identical consecutive frames reuse one Lldp.d result). Our "gcam still request ae=1" log (Lpmz.i builder) does NOT
  show these values - the params live in Lqgk, not the builder.
- Hooks: Lldp.b entry apply(vector, pro) -> X96PSZ = vector.a() (size), X96PT = now, plan cleared; Lldp.d pc 123
  apply(Integer ISO, FrameRequest) -> first frame X96PISO / X96PET.
- fi before reading X96ET: plan < 1.5 s old and >= 3 frames -> X96ET/X96ISO = plan, log "X96_066 HDR+e: 50 MP burst
  at GCam planned exposure". ZSL (PSL x2 or none) unchanged.
- Untested assumption: Lldp.b runs before fi's fire in HDR+e, and ZSL's PSL burst has < 3 frames.

## X96_067 (2026-11-28)
066 test (log 343028c4, zip 220319): HDR+e plan picked up (12.3 ms / ISO 170 vs viewfinder 20 ms / 315, 11 payload
frames = GCam's own cap, "SSSSSSSSSSS"), ZSL untouched (12 merged). HDR+e came out darker. User: drop -1 EV and the
other restrictions for HDR+e.
067: he() = pref_camera_hdr_plus_key == "on" (assumed: "auto" = HDR+ On/ZSL, "on" = Enhanced). In HDR+e: no EV
offset, no HDR ratio cap (GCam default 9.8), stock noise model. ZSL keeps EV -1 / cap 3 / noise x0.5.

## X96_068 (2026-11-28)
HDR+e frame cap trace: makernote (zip 220319) "Final burst configuration: short TET 41.9 ET 12.32 minfrms 6 maxfrms 11
nframes 11", max shot capture time inf -> not a time cap. Java: Liim.a builds BuildPayloadBurstSpecOptions;
max_frame_count = camera.cuttle.max_burst_size (Lhmu.f, default 15) or other config keys, then min(Liim.m Optional
from Lila.B arg). LMC's pref_frames_hdr_key goes to max_hdr_plus_burst_frame_count (Lhne.c), a different key.
068: Liim.a pc 264 hook apply("max_hdr_plus_burst_frame_count", Integer) -> logs GCam's value every shot; 50 MP HDR+e
-> Lmod/add.setHDRFcount() capped 15. If GCam already passes 15 and still plans 11, the cap is native (tuning table).

## X96_069 (2026-11-28)
068 test (log bea2fddb, zip 221901): GCam passes max_frame_count = -1 (no Java limit; native then picks 11); with our
15 GCam planned and merged 15 (minfrms 6 maxfrms 15, SSSSSSSSSSSSSSS, merge factor 0.997, HDR cap override 0, no EV
note -> he() mapping "on" = HDR+e confirmed). Queue cap 16 dropped 3 new frames mid-burst.
069: HDR+e cap 21 (user set LMC HDR+e frames 21); arrival queue cap 16 -> 24 (= 12 in flight + 12 paced), so no drops.
Memory: up to ~24 x 100 MB gralloc RAW16 buffers (ImageReader maxImages 32).

## X96_070 (2026-11-28)
069 test (log 44d6e52c): 4 HDR+e shots asked 21/21/19/20; queue never dropped (peaks 17-19). Shots 1, 2 and 4 got only
17/18/19 of ours: the frames GCam asked for more than 8 s after the fire took the "X96T >= 8 s: no wait -> hret"
path = GCam's own 12 MP frame mixed into the 50 MP burst (raw | pol{...w4080h3064} lines). GCam consumes ~0.33 s per
50 MP frame, so 21 frames end ~8.3 s after the fire. 070: both 8 s windows -> 20 s.

## X96_071 (2026-11-28)
070: 21 frames clean ("easy 21"). User: 25 and stop there. 071: HDR+e cap 25, paced captures 12 -> 14 (26 total),
arrival queue cap 26 (ImageReader maxImages 32). ZSL unchanged (GCam asks 12).

## X96_072 (2026-11-28)
071 test (log 27f57dcc): shots asked 25/23/24/25. Shots 2-4 clean (all frames 50 MP, queue peak ~18, 25-frame shot
~8.3 s). Shot 1 failed: only 24 of 26 captures ever arrived (12 + 14 paced issued; the last 2 stuck in the HAL and
came back as CaptureFailure reason 1 when the session closed), so the 25th request hit "no 50 MP frame in 3 s" ->
GCam's own 12 MP frame mixed in -> save failed. 072: 16 paced (28 captures, 3 spare), queue cap 28. Leftovers are
closed at the next fire (queue drain).

## X96_073 (2026-11-28)
Zip 4 (ZSL / HDR+e / 12 MP HDR+e / 8.3, lamp on wall): 50 MP HDR+e best (25 merged, 0.98, no clamps). 50 MP ZSL blown
wall hotspot: makernote "Desired short TET 36.62ms ... clamped to 240.43ms, 557% lighter", base frame 264% overexposed,
"Desired AE HDR ratio 5.35 exceeds max 3.00". Cause: vivo HAL runs the viewfinder AE (GCam: viewfinder_short_tet 0),
ZSL frames are at full viewfinder TET; our 50 MP ZSL frames copied it.
073: ZSL in 50 MP shoots our burst at GCam's PSL plan (Lldp.b count >= 1 when !he()), X96ZM/X96ZET/X96ZISO recorded.
Ltbt.w scaler hook now passes (Lpro v8, float[] v1); helper: X96ZM -> r = (ZET x DISO|ZISO) / (frame ET x ISO),
analog x r (analog < 1 -> 1, digital x rest), skip within 3 %, logged once per shot. EV -1 and HDR cap 3 removed in
50 MP for both modes (go 'aer' / 'hcr'); ZSL keeps noise x0.5. Untested: whether Lldp.b runs before fi in ZSL.

## X96_074 (2026-11-28)
073 test (log a2480cd2, zip 5): metadata fix WORKS when the plan is there - ZSL shots 2/3 "Actual TET ratio 1.000",
shot_min_tet from base frame = PSL plan TET (gain x 0.55 / 0.74 logged). Shot 1 (lamp) missed the plan: GCam started
the ZSL shot from its buffer (createHdrPlusFrame -> fire via fnul) ~10 ms before Lldp.b built the PSL requests ->
viewfinder exposure, blown spot again. 074: fi waits up to 300 ms (10 ms steps) for a fresh X96PT before the plan
check. Note shot 3: PSL plan TET 798 but GCam's final desired short TET 383 ("87% lighter") - PSL plan in ZSL is not
always the short TET; next step if needed: use the short AE TET instead.

## X96_075 (2026-11-28)
074 test (log e53fa932, tele dev 5): still no plan at fire - the wait ended as soon as X96PT was fresh (Lldp.b entry),
~20 ms after Liim, but X96PET is only written in the next Lldp.d call -> plan check saw PET null. 075: wait loop also
requires X96PET != null (still max 300 ms).

## X96_076 (2026-11-28)
075 test (log 56b691e2, zip 6, tele): plan now caught every shot. Lamp (r 0.32) good; 3 dark scenes horrible: PSL
plan TET 59/43/23 ms vs viewfinder ~3500 ms (gain x 0.016 / 0.011 / 0.022); after merge GCam wanted short TET ~3400 ms
(= viewfinder) -> "55-67% darker than intended", 6 stops under -> noise. The ZSL PSL plan is not GCam's merge intent
in dark scenes. 076: ZSL uses the plan only if plan TET / viewfinder TET >= 0.2, else viewfinder exposure (logged).

## X96_077 (2026-11-28)
User OK with 076. 077:
- Clean 12 MP mode: when on() is false, no RAW16 8192x6144 reader is added to the back session, no vivo high-res keys on
  GCam's main requests, and key40 is set to 0 at first open (gate0) instead of 1.
- First-frame gap: the 12 in-flight 50 MP captures were 12 separate capture() calls; the HAL slotted a repeating request
  between #1 and #2 (log 56b691e2: ts +66.3 ms = 2 frame periods, every shot). They now go as one captureBurst(list).
  Paced captures stay single capture() calls.

## X96_078 (2026-11-28)
077 test (log e6eeb695): 12 MP clean (no RAW16 stream, no vivo keys in the session, stock static metadata), 50 MP fine.
- gate0 threw "NoSuchMethodException: parameter type is null": v12 is both the key40 value and the param-array index 1,
  so kv=0 left param type [1] null. 078: value in v2.
- captureBurst did NOT remove the first-frame gap: 66.7 ms exposure shot, frame 1 -> 2 = 133.7 ms (2 periods), then
  66.9 ms steady. Not preview interleaving; the HAL skips one frame after the first manual frame. Also 334 ms gap after
  frame 9 and ~134 ms gaps among paced frames.

## X96_079 (2026-11-29)
078 test (log 19273e39): 12 MP key40=0 OK, toggle both ways OK, 50 MP 27/28 frames, 17 merged.
Zip IMG_20261128_230953241 (50 MP ZSL, oranges in a black basket, hot highlights): makernote PSL plan short TET 798 ms /
long 2396; base frame (our 50 MP) AE ideal short 383 ms -> "base frame overexposed 108%", "Desired short TET 383 ms
clamped to 718 ms, 87% lighter, highlights blown". 079: ZSL burst (when the plan is used, ratio >= 0.2) 1 stop under the
plan: ISO / 2, or ET / 2 when ISO < 200. Metadata gains follow (X96ZET/X96ZISO). HDR+e unchanged.

079b: shr-long opcode fix (0x99 = shr-int -> VerifyError at fi 0x359, crash on start).

## X96_080 (2026-11-29)
079 test (IMG_20261129_071637677, morning + lamps): overexposure warning gone, but plan 568 ms, base-frame AE wanted 516 ms,
we shot ~284 -> 1.82x digital gain + shadow matching gain -> noisy, soft orange texture vs 8.3. Wanted/plan varies per
scene (0.48 night lamps, 0.91 morning). 080: ZSL x0.7 of the plan (ISO*7/10, or ET*7/10 when ISO < 143).

## LMC 9.6 config tone (owner's XML, not in the build) - 2026-11-29
Owner approved "9.6_RawR_B_noCT.xml": RawR NTRL curve in 9.6's 17-point tone curve (lib_curve_key=1,
pref_tone_curve_mode_key=2 = "Points (manual)", pref_tonecurve_point_0..16, written plain and with _1.._5 suffixes):
0.01, .022, .047, .1048, .1737, .2581, .3477, .4307, .5055, .5744, .635, .69, .74, .785, .825, .86, .89.
Lens slot _3 = 85 mm TELE (not main; _1/base = 35 mm main, _2 = 14 mm UW, _4 = 200 mm, _5 = 5x): pref_satcct_key_3
0.97 -> 0.9, lib_contrast_tonemap_key_3 08008052 -> 0 (Contrast Tonemap off). All tuning shots so far were on the 85 mm.
Measured vs 8.3 (same scene): saturation 0.15 / 0.18, darkest 5% 0.021 / 0.012, local contrast 0.067 / 0.059
(was +50-65% before). 9.6 stays ~1.6x brighter overall; owner says that matches the scene.

9.6_RawR_B_wb.xml (APPROVED, current config): main-camera colour matrix R row x1.03, G row x0.97 (rr..rb, gr..gb) against a green cast
on neutrals in HDR+e window light (9.6 R/G 0.94 B/G 0.86 vs 8.3 1.07 / 0.89). Google AWB rejected by owner.

## X96_081 (2026-11-29)
Camera 9 (repeated 22.48 mm tele, used by the teleconverter / 200 mm button) added to rear(): 50 MP session (RAW16 +
key40), vivo high-res request keys + burst, static metadata 8192x6144. X96ID "9" is stored as "5" so forceSensorMode,
ER size 8160x6144 and tele QSC follow the tele path.

(WRONG LEAD, not the cause - see 083) Teleconverter (Button 4 = camera 9, lens slot _4): 8.3 config pref_ois_key=0 (OIS OFF), 9.6 had -1 (AUTO; values -1 AUTO / 0 OFF / 1 ON).
With the TC mounted the HAL wants the viewfinder unstabilised (8.3: shaky bare, stable with TC). Test XMLs: _TC (pref_ois_key_4=0 only), _OISoff (global 0).

## X96_082 (2026-11-29, test)
Teleconverter viewfinder: 8.3 shaky bare / stable with TC, 9.6 the reverse (owner: not OIS, session/request).
9.6 camera 9 session parameters carry the vivo photo keys (scenery.subfunction 5, uiSwitch_state 2, ai_highres 1 ...)
because the dev path puts them on every GCam request. 082: camera 9 GCam requests stay stock; burst keeps the keys.
082 result: no change (session params without vivo keys, 12 MP session identical for the preview keys). 082 dropped.

## X96_083 (2026-11-29)
Owner: teleconverter needs vivo.control.extLensInfo Int32[] {1, 200, 2} (session key) on session and requests.
Camera 9: added on every GCam request in the 50 MP path (so in the session parameters too) and on the 50 MP burst.
Vivo photo keys back as in 081.
083 confirmed working by owner (teleconverter viewfinder stable).

## X96_084 (2026-11-29)
12 MP mode: camera 9 GCam requests get only extLensInfo {1,200,2} (so the session parameters carry it); nothing else.
084 confirmed working by owner (12 MP teleconverter stable). Pushed.

9.6_RawR_B_wb_id9.xml (2026-11-29): all lens slot _3 (85 mm tele, ID 5) settings copied to _4 (200 mm, ID 9);
kept _4 identity keys (lens name 200mm, manual camera id 9, visible button, profile name/icon).

## Session 2026-11-29 — state for the next account (NOT pushed; last push d8f8d9b = X96_084)

### Builds (local only, in rebuild/)
- X96_085 (rebuild/X96_085, APK not built yet): HDR+e frame top-up. In the createHdrPlusFrame wait loop, if no
  50 MP frame arrives within 1 s, one extra 50 MP capture is fired (X96S session + X96REQ request), wait raised 3 s -> 4 s.
  Logs: 'X96_085 hdr+ frame: no 50 MP frame after 1 s -> top-up 50 MP capture' / '... no 50 MP frame in 4 s (after top-up), kept'.
- X96_085T_TEST (sent, dir deleted): same but 11 paced (12+11=23 < 25) to force top-ups. RESULT NOT YET REPORTED.
  Pass = every photo saved, log has "top-up" lines and no "kept" lines -> build real X96_085 and send.
- X96_086D_TEST (rebuild/X96_086D, APK /home/claude/work/X96_086D_TEST.apk, sent): 085 + diagnostic only.
  The ZSL frame result hook ('ISO', Lpro) log line now reads
  'X96 zsl exposure ns=.. iso=.. crop=<SCALER_CROP_REGION> aeReg=<CONTROL_AE_REGIONS> aeState=<CONTROL_AE_STATE>'.
  Build: cd rebuild/X96_086D; python3 build_x96_086D.py <LMC9_6 apk> <out.apk>   (must run inside rebuild/)

### Open problem: digital zoom overexposes in 50 MP (12 MP is fine — user confirmed)
- 4 zoomed ZSL shots (2x-3.6x): viewfinder TET 285-746 ms vs ~24-27 ms unzoomed in the same daylight.
  GCam meters the clipped viewfinder frame -> scene 8-14x too dark (e.g. 180 lux vs ~1500) -> plan 235-490 ms ->
  "Base frame overexposed by 365-770%". GCam's 2nd AE ideal_tet was sane (31-97 ms) but too late.
- Same mechanism as the earlier 200 mm-through-glass HDR+e shot (viewfinder 151.7 ms, metered 463 lux vs 1827,
  burst 238 ms, overexposed 738%). The 200 mm without glass and 85 mm were normal -> not the lib/config.
- Hypothesis: in the 50 MP session (vivo hi-res keys + forceSensorMode on every request) the HAL reads GCam's
  crop / AE regions in the wrong coordinate scale (12 MP 4096x3072 vs max-res 8192x6144), so vivo AE meters
  the wrong spot (dark window frame / outside the image) and brightens. Note: our StaticMetadata 8192x6144 patch
  is GCam-native only (HDR+), not the Java camera2 characteristics.
- NEXT: user runs 086D: 1x shot, zoom 2x, wait 2 s, 2x shot, send log (+JPG). Compare crop/aeReg at 1x vs 2x.
  If off-centre / wrong scale -> in the dev path (r50 branch, where VKEYS are put on the Lpic request) rescale
  SCALER_CROP_REGION / CONTROL_AE_REGIONS / CONTROL_AF_REGIONS to the max-res array (or strip AE regions).
  Backstop idea: ZSL plan capped at ~2x the viewfinder TET.

### Answered this session
- ZSL is 0.5 stop under GCam's plan (x0.7) since 080, not -1 EV (079's -1 EV gave 1.8x digital gain). User OK.
- Config: 9.6_RawR_B_wb_id9.xml = slot _3 (85 mm tele) settings copied to _4 (200 mm, camera 9), identity keys kept.
- 200 mm without glass "a bit overdone": exposure correct (1.3% clipped); flatness = haze + HDR. Optional:
  more contrast / less HDR strength in slot _4 only.

### Pending
- 085T result -> real 085. 086D log -> zoom fix (086). Push only when the user says "Push" (rules in the summary
  at the top: unsigned builds, credit Ed/RawR, no vivo/J0qZ files in repo, English replies).

### UPDATE 10:00 — X96_085 code FAILS TO VERIFY
- 086D (= 085 + diag) crashes: VerifyError acquire.apply [0x263] "type Conflict unexpected as arg to if-eqz/if-nez".
  Same offset with and without the diag branch -> the bug is in the X96_085 top-up block (createHdrPlusFrame wait
  loop, helper_gen.py ~lines 435-453: v8 flag / v9 / v10 reuse in the 'hw'/'hs'/'hs2' loop). 085T_TEST likely crashes too.
  TODO: find the if-eqz/nez at apply 0x263 (disassemble classes5 'acquire.apply'), fix register types, then redo 085.
- X96_086E_TEST = X96_084 + diag log only (rebuild/X96_086E). Use this for the zoom log.

### UPDATE 10:06 — 086E results (log 0a8f0e8d, 5 zoomed ZSL shots 2x-5x)
- 086E runs. Crop in results is centred and in 4080x3072 scale (e.g. 2x = Rect(1020,768-3060,2304)) -> the
  coordinate-scale hypothesis is WRONG. AE regions are empty (weight 0) except a tap spot.
- All 5 zoomed shots correctly exposed (no "overexposed" warnings; 3 are dark indoor scenes, high ISO is real).
  The earlier zoom overexposure (shots 0949-0950) was not reproduced. If it comes back: compare the 'X96 zsl exposure'
  lines right before the shutter (viewfinder TET jump) - it may be viewfinder AE not settled after zooming / glass.
- Small files when zoomed = GCam crops the 50 MP raw (2x -> 12.6 MP, 4.4x -> 2.6 MP). The user will turn on LMC's
  resampling (upscale) option; no code change.

### UPDATE 10:16 — zoomed shots stay small
- LMC per-lens "Upscale / Downscale" (lib_finishshot_resample_force, here x1.1) + "Resampling Method" (Raisr) did NOT
  bring zoomed 50 MP shots back to full size: it is a fixed factor, it doesn't follow the zoom ratio.
- TODO (code): make GCam's final resample target the full 50 MP size (8192x6144) when digitally zoomed, e.g. hook
  the finishshot resample factor and set it = digital zoom ratio (log line "Digital zoom: 2.00x (50.33MP to 12.58MP)"),
  only in 50 MP mode, capped (e.g. 2x) to keep memory/time sane. Check how stock GCam sets "Desired final" size.
