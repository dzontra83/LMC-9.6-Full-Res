# AF under heavy lights / lamps — analysis and plan (16 Dec 2026, not built yet)

Owner: "AF on main under heavy lights and lamps is f***ed — even in portrait". Same in RawR (video from RawR, mall,
15:17) and in our app (X96_382). Owner earlier saw "focus switched to infinity during capture". **Nothing built yet —
the owner asked for this plan only.** Next build number: **X96_383**, parent **X96_382**
(`4adc21c9a9f386e741ace80757b9c7efa43d53daee108348921d9bf4c0c05cc0`). Read [X96_382_HANDOFF](X96_382_HANDOFF.md) and
[X96_378_HANDOFF](X96_378_HANDOFF.md) first (process, checkers, commit rules).

## Evidence (log d4124305, 57k lines, X96_382 running)
- **Viewfinder AF wanders while claiming focus.** `X96_152 AF_FRAME` lines (viewfinder results): `CONTROL_AF_STATE=2`
  (PASSIVE_FOCUSED) the whole time while `LENS_STATE=1` (moving) and `LENS_FOCUS_DISTANCE` jumps every 1–2 s, even at a
  flicker-safe 10 ms exposure, e.g. 0.93 → 4.05 → 5.44 → 2.31 → 0.64 → 4.64 → 0.56 diopters (≈1 m ↔ 18 cm).
  7,640 distance changes in 17,244 viewfinder frames. AF_STATE counts: 2 = 15,968, 0 = 814, 4 = 362, 1 = 252, 3 = 232.
- **50 MP capture locks whatever the lens is at.** `fire150` sends the 50 MP frames with AF OFF and
  `LENS_FOCUS_DISTANCE = X96FD` (log: `X96_208 TELE_AF_LOCK AF OFF, focus distance 0.7709607 (viewfinder focus at
  shutter)` / `X96_212 MAIN_AF_LOCK …`; `X96_151 AF_RAW req_CONTROL_AF_MODE=0 req_LENS_FOCUS_DISTANCE=…`). X96FD is the
  **last** viewfinder result's distance, stored in `acquire.apply` (X96_382 pc 3031–3041, zsl-exposure branch:
  `sget LENS_FOCUS_DISTANCE; pro.a(); put 'X96FD'`). Mid-hunt → wrong focus for the whole burst.
- **No infinity lock in this log.** `LENS_FOCUS_DISTANCE=0.0` (= infinity) appears only in requests with continuous AF
  (`CONTROL_AF_MODE=4/3`, value ignored by the HAL) — 17,261 `req_` lines. The AF-OFF 50 MP frames all had real
  distances. If X96FD were ever null/0 at the shutter, the burst WOULD go to infinity → guard it (step 1).
- RawR's video: viewfinder shutter 1/28–1/33 s under 50 Hz mall lighting (not multiples of 10 ms) — lamp flicker makes
  contrast/PDAF unstable. Our viewfinder showed 10 ms in the hunting stretch, so flicker is a contributor, not the cause.

## Plan for X96_383 (three parts, each with an off file, on by default)

### 1. Stable focus for the 50 MP lock — `x96_afstable383_off.txt`  (most important, smallest)
In `acquire.apply`, at the X96FD store (X96_382 pc 3031): also read `CONTROL_AF_STATE` and `LENS_STATE` from the same
result (`pro.a(key)`; field ids exist: check `CaptureResult.LENS_STATE` / `CONTROL_AF_STATE` in classes5 oldfields —
if a field id is missing, use the X96_152 AF_FRAME code path that already logs them).
- Keep `X96FD` as now (other code uses it), and add `X96FDS` = **stable distance**: only update when `LENS_STATE == 0`
  and AF_STATE ∈ {2 PASSIVE_FOCUSED, 4 FOCUSED_LOCKED}. Better: a small ring (8 Floats in a property `Float[]`, or 3
  properties) and take the median.
- Also store `X96FDT` = nanoTime of the last stable update.
- In `fire150` (3 places read `X96FD`: pcs 1576, 1711, 1786 in X96_382): use `X96FDS` when present and younger than
  ~1.5 s, else X96FD. **Guard:** if the chosen value is null or ≤ 0.0, keep AF on (X96_076 path "AF left on") instead
  of locking at 0 (infinity).
- Log: `X96_383 AF_STABLE lock d=… (last d=…, age … ms)`.

### 2. Viewfinder hold (anti-hunt) — `x96_afhold383_off.txt`
In the viewfinder request path (where `X96_152 AF_REQ` requests are built — find the method that sets
`CONTROL_AF_MODE` on the repeating request; X96_136's "tap focus: dark AF / hold released" in `X96V.pv` shows an
existing hold mechanism to reuse): once the result stream has shown `LENS_STATE=0` with AF_STATE 2/4 for ≥ 500 ms,
switch the repeating request to `CONTROL_AF_MODE=OFF` + `LENS_FOCUS_DISTANCE = X96FDS` (hold). Release (back to
continuous) on: a tap (GCam's AF trigger / X96_136 path), lens switch, or a scene change — e.g. mean viewfinder ISO×ET
changes by > 1 EV, or the gyro/OIS shows a pan (if no motion data is reachable, use the AE change only). Re-hold after the
next stable 500 ms. Main lens first (X96ID 3); tele / TC later if the owner wants.
Risk: GCam's own AF UI state — test that tap-to-focus and the focus indicator still behave.

### 3. Anti-flicker viewfinder exposure — `x96_antiflicker383_off.txt`
Set `CONTROL_AE_ANTIBANDING_MODE = 50HZ` (value 1) on the viewfinder repeating request (check what GCam/LMC sends now —
the AF_REQ log line can be extended to print it). If the driver ignores it (results still show ET not a multiple of
10 ms under lamps), the stronger version: in the ZSL viewfinder exposure path round ET to 10 / 20 / 30 / 40 ms and scale
ISO to keep ET×ISO (like X96_378 does for the motion cap). Do only main viewfinder; 50 MP / HDR+e exposure unchanged.

## Test the owner should do (after building)
Mall / lamps, main lens, phone upright: 10 s pointing at a subject, one tap, then 3 × 50 MP shots and 3 × DCG shots.
Send x96.txt + photos. Expect: `X96_383 AF_STABLE` lines with the lock distance equal to the stable one; far fewer
distance changes per second in AF_FRAME; sharp photos. Count changes with:
`grep "X96_152 AF_FRAME" x96.txt | grep -o "LENS_FOCUS_DISTANCE=[0-9.E-]*" | uniq | wc -l`

## Notes
- Units: LENS_FOCUS_DISTANCE is diopters (1/m); 0.0 = infinity; larger = closer.
- 12 MP / DCG stills are GCam's own requests with continuous AF (mode 4) — parts 2 and 3 help them too; part 1 is 50 MP only.
- Do not touch the X96_323 stock Photo session keys (landscape AF fix) — still needed.
