# X9U handoff — OPPO Find X9 Ultra

> **State 29 Dec 2026: X9U_029**, sent, not tested yet (028 neither). On X96_499 since 016, 50 MP only, no DCG. Confirmed on the phone: 022 (colours, 12 MP, 3x / 10x steady) and 025 ("Works fine, great"). Everything below the line is older (001 to 015).
>
> | Build | What | Off file |
> |---|---|---|
> | [016](../rebuild/X9U_016/READMEX9U_016.md) | the whole X300 Ultra build 499; only the way this phone gives its 50 MP frames is its own | |
> | [017](../rebuild/X9U_017/READMEX9U_017.md) | GCam's normal viewfinder session (clear, but 3x / 10x not steady: taken back in 019) | |
> | [018](../rebuild/X9U_018/READMEX9U_018.md) | 14 and 230 mm: the real ISO, photos as bright as 1x and 3x | `x9u_realiso018_off.txt` |
> | [019](../rebuild/X9U_019/READMEX9U_019.md) | steady session of 016 back, brighter shadows by day, still lens on 3x / 10x, no fine lines | `x9u_ses019_off.txt`, `x9u_shade019_off.txt`, `x9u_focus019_off.txt`, `x9u_lines019_off.txt` |
> | [020](../rebuild/X9U_020/READMEX9U_020.md) | 10x without grid and with more detail, clean ultrawide, brighter corners | `x9u_grid020_off.txt`, `x9u_edges020_off.txt`, `x9u_even020_off.txt`, `x9u_merge020_off.txt`, `x9u_sharp020_off.txt`, `x9u_corner020_off.txt` |
> | [021](../rebuild/X9U_021/READMEX9U_021.md) | 10x: right colours, darker blacks | `x9u_color021_off.txt`, `x9u_tone021_off.txt` |
> | [022](../rebuild/X9U_022/READMEX9U_022.md) | 12 MP photos no longer white | `x9u_12mp022_off.txt` |
> | [023](../rebuild/X9U_023/READMEX9U_023.md) | 3x / 10x viewfinder without the grey veil | `x9u_view023_off.txt` |
> | [024](../rebuild/X9U_024/READMEX9U_024.md) | no 50 MP frame under ISO 100: no patches beside strong lights with a LUT | `x9u_iso100_024_off.txt` |
> | [025](../rebuild/X9U_025/READMEX9U_025.md) | 3x / 10x viewfinder in session kind 32943, back to 32777 by itself | `x9u_vfmode025_off.txt` |
> | [026](../rebuild/X9U_026/READMEX9U_026.md) | exposure bar after a tap to focus (as X96_504) | `x96_tapev504_off.txt` |
> | [027](../rebuild/X9U_027/READMEX9U_027.md) | ultrawide: no blue night sky | `x9u_uwsky027_off.txt` |
> | [028](../rebuild/X9U_028/READMEX9U_028.md) | photos with a LUT stay UHDR (as X96_506) | `x96_lutuhdr506_off.txt` |
> | [029](../rebuild/X9U_029/READMEX9U_029.md) | no spots of grain in the darkest places at night | `x9u_dark029_off.txt` |
>
> **Open:** the tester's word on 028 and 029; ultrawide corners a little green at night; ultrawide under lamps (a shutter of 10 ms and more would help, the owner has not said yes); 500, 501, 505, 507, 514 and 515 (outdoors at dusk) of the X300 Ultra are not in this line; the last two need this phone's own values of light, colour and focus first, see [X96_515](X96_515_HANDOFF.md).

---

## Older: port investigation, X9U_001 test result and next changes (13 Dec 2026, 23:35)

Read first: `archive/rebuild/X9U_001/READMEX9U_001.md` (what X9U_001 does, lens table, build script) and
[X96_356_HANDOFF_SECOND_OPINION.md](../archive/docs/X96_356_HANDOFF_SECOND_OPINION.md) (pipeline overview, rules).
X9U_001 = exact X96_356 + Oppo changes, classes5 only. Build: `archive/rebuild/X9U_001/build_x9u_001.py`.
X300U line: owner says another AI made X96_357 and will push it; when it lands, rebuild the X9U line on it (X9U_002).
Tester XML (LMC_9.6_FullRes_X9U.xml) was sent to the owner only (J0qZ-related, never commit).

## Result of X9U_001 (tester log x96_3.txt, 23:18–23:28): no 50 MP picture saved

What works:
- qti mode works: `X9U_001 full-res com.qti.sensorbps.mode_index=13 camera 2` (also 8 / cam 4, 25 / cam 5),
  frames arrive: 146 × `RAW50 frame 8160x6128` (main), 80 × `8192x6144` (teles). No crash from vivo keys.
- Exposure fix works for HDR+e: `X96_151 SINGLE_GROUP ET=80000000 ISO=2039` (GCam plan kept, no invalid_vf).
- 12 MP shots saved.

Why nothing saved (three separate causes):

1. **Main camera static metadata not set for 50 MP.** GCam log:
   `CheckFrameDimensions: Raw image dimensions (8160x6128) diverge from both the pixel array size (4081x3065) and the
   sensor active area (4080x3064). Old burst?` (49×). The X96_306 static-metadata hook in `acquire.apply` ("sensor"
   key, ~pc 2342–2600 in X96_356) keys on `X96SM` = REAL camera id from `Lpnu.j().toString()`, checks '3'/'4'/'5'/'9'
   and sets 8160×6128 for '3', 8160 wide for '5'/'9', else 8192×6144. On X9U: camera 2 gets nothing; camera 3 (UW)
   would get main's 8160×6128; camera 4 gets 8192×6144 although frames are cropped to 8160×6144 (tele role).
   **Fix:** apply the same role map (2→3, 3→4, 4→5) to `v2` before `put('X96SM', v2)` (pc 2364–2370; `role(2, 1)`
   helper in build_x9u_001.py). `X96SM` is also read in `acquire.hashCode()`.

2. **ZSL shots: GCam rejects every frame as base frame.** `FilterBaseFrameCandidates: No candidates remaining while
   applying required filters` → `Base frame index -1 … Aborting capture processing` on every 50 MP ZSL shot (main ER,
   main GR1, 230 mm GR1). Main is explained by cause 1 ("Old burst?"); the 230 mm had matching metadata (8160×6144)
   and still failed, so a second filter is involved. Candidates to check:
   - exposure: ZSL uses the viewfinder policy (`X96_186 ZSL_PLAN not used reason=long_et; 174 viewfinder policy kept`).
     X9U viewfinder ISO is 9 000–16 000; policy caps ISO at 3200 (fire150 ~pc 1296/1373 `const/16 v8, 3200`) and
     X96_209 caps main ≤1600 / tele ≤800 (balET209) → frames 2.8× (main) to 5× (230 mm) darker than GCam's ZSL frames
     (e.g. VF 40 ms × 16000 vs delivered 66.7 ms × 1919). Suggest for X9U: ISO caps 3200→12800 in the VF policy and
     X96_209 off (`x96_iso_cap209_off.txt` already turns it off — quick test without a build).
   - black level: `X96_213 RAW_PROBE` darkest blocks and p0.5 are **0 0 0 0** on X9U (vivo: ~64). The qti full-res
     RAW_SENSOR seems to have no pedestal (black 0) while GCam is told 64 → shadows clipped. MSL's agingtest RAW10 path
     has black 64. Either tell GCam black 0 for 50 MP frames or add +64 in prep (needs a native helper).
   - `CheckLscMap: SpatialGainMap … likely incorrect` warnings on the 230 mm (probably harmless).

3. **HDR+e: GCam's own 12 MP payload requests fail.** After our full-res burst starts:
   `X96 failed | reason=0 captured=true frame=97..100` (CAPTURE_FAILED ERROR), GCam never asks for a frame
   (0 × `hdr+ frame`), shot dies. RAW50 frames also came slowly (3 s gap). The old X9U port (x96_2.txt) printed
   `X96_OPPO still sensor-mode id=…mode_index mode=13` right after `X96 gcam still request` — it set the qti mode on
   **GCam's still requests too** (same sensor mode for all still requests, no HAL mode conflict).
   **Fix:** in `fire150` at the "gcam still request" path (intent 2, ~pc 75–160; Builder in v4) also set
   `com.qti.sensorbps.mode_index` by real camera id (13/5/8/25), same code as the X9U_001 burst block.
   The old port still logged `X96_OPPO payload miss: no stand-in, original frame kept` 334× — expect misses.

4. **Every lens switch restarts the app** (`X96_305 exact` startup marker after each lens change, EXIT_SELF); a shot
   still merging is lost. Tester must wait for the JPEG before switching lens. Cause not found yet (X96_076
   resolution-toggle restart `acquire.chk` is the suspect; per-lens static metadata differs).

Also seen (harmless): `X96_076 probe … id=9 EX` (vivo id), `key40=ClassNotFoundException` (vivo gate, graceful),
GCam `TetModel overall_gain (0.3) must be >= 1` (LMC tuning, also in the old port).

## Suggested X9U_002 (from X9U_001, or from X96_357 + X9U changes)
1. Role map on `X96SM` (cause 1).
2. qti `mode_index` also on GCam's intent-2 still requests in fire150 (cause 3).
3. VF-policy ISO caps 3200→12800 and X96_209 cap off for X9U (cause 2, exposure part).
4. Log: add `X9U_002` lines for (1) and (2). Ask tester for: one main ZSL + one main HDR+e shot, waiting for the
   JPEG, then the same on 230 mm; send x96.txt.
5. If base frames are still rejected: black level (pedestal 0) is the next suspect; compare with MSL RAW10 path.

Checks as usual: tyck/outsck/dexlayck/refck, read disassembly, unsigned APK, README in `archive/rebuild/X9U_002/`.

## X9U_002 built (14 Dec 2026) — see `archive/rebuild/X9U_002/READMEX9U_002.md`

Parent X96_357 (noise fix). Adds: role map on `X96SM` (static metadata), qti `mode_index` on GCam's intent-2 still
requests, VF-policy ISO caps 3200 → 12800, X96_209 caps off. Lens-switch restarts: `EXIT_SELF` without any X96 restart
line, so not our code (suspect LMC per-lens config). Black level left for the next log. Awaiting tester log.

## X9U_002 test (14 Dec 09:23) and X9U_003

X9U_002: role map works (no "Old burst?"), 50 MP frames reach GCam, no capture failures; but no thumbnail / JPEG.
Jacob's working Oppo port (our older X96 + his changes, APK not committed) sets `com.oplus.engineercamera.agingtest.mode.select`
(int[]) **and** `mode_index` on the burst, and never touches GCam's still requests (the X9U_001 reading of
"still sensor-mode" was wrong). X9U_003 = X9U_002 − mode key on GCam's requests + agingtest key on the burst.
See `archive/rebuild/X9U_003/READMEX9U_003.md`. Test GR3 first; one shot, wait 30 s.

## X9U_003 test (tester DB, 14 Dec 11:42–11:50): **50 MP works**

- 13 × `X9U_003 full-res agingtest.mode.select + mode_index` bursts (main 13, UW 5, teles), every one ended in a JPEG
  (29 JPEGs in the log incl. 12 MP). 0 "Old burst?", 0 "Base frame index -1", 0 stand-ins, 0 NO_MATCH.
- First 50 MP shot after start (UW, 11:42:35): 3 CAPTURE_FAILED + 3 failed frames, recovered by the retries; JPEG 26 s.
  Later shots: shutter → JPEG 13–17 s (frames handed to GCam at ~0.5–0.6 s each after our prep, then GCam's merge).
- Tester's comment (GR1 HDR+e): capture spinner ends quickly, thumbnail appears late, then the red processing ring;
  10–12 s total, unclear when capture ends and processing begins. → that is the per-frame prep + merge; X96_358's
  progress ring would show it. Next: **X9U_004 on X96_360** (358 capture work: burst pacing, shutter wait, ring,
  stand-in colours, viewfinder recovery; 360 noise). Lens-switch restarts (`EXIT_SELF`) still present (39 exits).

## X9U_004 (14 Dec) — on X96_362, burst 32 + 8
X9U_003 changes re-mapped onto 362 (358 capture work + noise + tele shutter); 230 mm shutter cap 1/125 s, 70 mm 1/50 s;
burst 32 at once + 8 paced as in Jacob's port (358's 6-at-once sizing is vivo-measured; opt-in `x96_burst358_on.txt`).
No lib bundling (owner: not wanted; first attempt of 004 had it, replaced). See `archive/rebuild/X9U_004/READMEX9U_004.md`.

## X9U_005 (14 Dec) — skip moving-lens frames
X9U_004 night shot soft: last 6 of 20 merged frames had LENS_STATE=1 (AF hunting, mode 3). X9U_005 skips frames with the
lens moving or focus > 0.05 dpt from the shot's first frame (max 8 per shot; off `x9u_lensskip005_off.txt`), no focus lock.
See `archive/rebuild/X9U_005/READMEX9U_005.md`.

## X9U_006 (14 Dec) — done toast
X9U_005 + the X96_365 toast (toast365.py). See rebuild/X9U_006/READMEX9U_006.md.

## X9U_007 (22 Dec) — rebased on X96_451, no DCG
X9U_001–006 changes re-mapped onto X96_451 (soft lens switch, 448d with LMC lens slots, 448b, progress ring, zoom chain
with OPPO ratios), vivo-only parts off (DCG, vivo keys, 413, 418c, 445). New: viewfinder OIS on (10x jitter; off
`x9u_vfois007_off.txt`), 230 mm preview EIS opt-in (`x9u_vfeis007_on.txt`). 70 mm blotchy low light: try LMC white
level 1023 (MSL uses 1023, RAW is 10-bit). See `rebuild/X9U_007/READMEX9U_007.md`. Awaiting DB's log.

## X9U_008 (22 Dec) — EIS on 70 / 230 mm, no vivo column fix
DB (x96_7.txt): 230 mm much more stable with 007's EIS opt-in → EIS on by default for 70 mm and 230 mm
(`x9u_vfeis008_off.txt`). UW toast 4–5 s late: X96_283 column-stripe fix took ~245 ms per UW 50 MP frame → opt-in on
OPPO (`x9u_stripe283_on.txt`). 448d LMC slots and burst mode keys confirmed in the log. See `rebuild/X9U_008/READMEX9U_008.md`.

## X9U_009 (22 Dec) — night HDR+e exposure
DB's foggy-night set vs MSL 3.61: the 10x burst ran on GCam's short frame only (long 330 ms frame rejected by the 200 ms
limit → product_order fallback; 28x less light). 009 shoots plan frames > 200 ms at 200 ms with ISO raised (max 12800),
removes the vivo tele ISO limits (159 clamp 3200, 367 max 800) and the 312 ISO 1600 rule. 3x blotches: not exposure;
pending DB's GR1 / GR3 / ER and white level 1023 tests. See `rebuild/X9U_009/READMEX9U_009.md`.

## X9U_010 (23 Dec) — long frames used, tele gain trick off
009's 200 ms long frame was still rejected (`long_above_max`: limit 2× viewfinder) → 8× on OPPO. X96_379 (vivo tele: GCam told
frames are 0.55× as bright → stronger lift and denoise on 3x / 10x) off. EIS viewfinder crop on 10x = preview stabilisation
margin; photos are full frame.

## X9U_011 (23 Dec) — test: no VF EIS, MSL's OPPO session params
EIS crop on 3x / 10x removed; `com.oplus.is.sdk.camera.package=1` (Byte) + `com.oplus.is.from.extension=[1]` sent like MSL
(off: x9u_oplusis011_off.txt). If the VF still shakes: keep the 50 MP stream out of the preview session (MSL's RAW session 32777).

## X9U_012 (23 Dec) — test: OPPO keys as session parameters only
011 froze the VF after ~1 s: HAL fatal error (CAMERA_ERROR 3, device error 4) with the OPPO keys on every request.
012 sends them only in `SessionConfiguration.setSessionParameters` (new call in classes2 `Lpmz;->d` → acquire.apply,
pc 30 dispatch → pc 6215 inside the catch-all). Off: `x9u_oplusis012_off.txt`. Still frozen → the 50 MP stream has to
leave the preview session (MSL's separate RAW session).

### Dark frames 23 Dec (X9U_011, covered lens, HDR+e 1/3 s): 3x noise model far too low
- Black: merged-DNG residual vs the fixed 64 is < 0.2 DN on every channel (3x and 10x) → no black fix needed.
- GCam's per-frame model (noise_vs_gain.py): 3x gain 102, S 1.18e-3, O 1.0e-5 (S/g 1.2e-5, O/g² 9.7e-10);
  10x gain 77, S 1.46e-2, O 1.19e-3 (S/g 1.9e-4, O/g² 2.0e-7). Matches OPPO's HAL profile (X96_266), so the HAL's
  3x profile is ~16× (S) / 40–200× (O) too low. The 3x merged dark frame is still ~6× noisier than the 10x one →
  red/magenta chroma blotches. Planned (after the 012 VF test): 3x-only (camera 4) noise model S ×8–16, O ×40,
  with an off switch. Quick LMC test: 3x noise model 76 (as 10x) instead of 31.

## X9U_013 (23 Dec) — OPPO keys merged into GCam's session parameters + 3x noise ×8 / ×40
012 log: GCam always sets its own session parameters → keys never added. 013 copies GCam's keys into a new request
and adds the OPPO keys. 3x (camera 4) noise model S × 8, O × 40 (`x9u_3xnoise013_off.txt`). Open: our 10x HDR+e frames
1/5 s vs MSL 1/8 s.

## X9U_014 (23 Dec) — 013 crash fix
013: VerifyError at start (3x noise block used pre-remap field ids for Pair.first/second). 014 = 013 with p.FREMAP ids.
**Toolchain lesson:** when a build adds FIELDS, raw field ids from `ops()` must go through `p.FREMAP` in inserted code.

## X9U_015 (23 Dec) — session mode 32777 + MSL-like quad merge
014: keys accepted, VF not steadier. MSL also uses session type 32777 → 015 sets it (x9u_ses32777_015_off.txt). Quad merge 3x3/no fit/no stretch (x9u_quadmsl015_off.txt). XML with MSL 3x/10x sharpening: rebuild/X9U_015/x9u0.74.24_msl-sharp.ark. Analysis: docs/MSL_X9_ANALYSIS.md.
