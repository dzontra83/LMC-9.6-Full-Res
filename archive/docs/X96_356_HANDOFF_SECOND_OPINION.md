# X96_356 handoff — second opinion wanted: cold start and 50 MP frame handling

13 December 2026, current build **X96_356** (parent X96_355). Device: **vivo X300 Ultra** (X300U).
Repo: `dzontra83/LMC-9.6-Full-Res` (GCam LMC 9.6 port, 50 MP full-res through HDR+). Short build history:
[X96_323_HANDOFF.md](X96_323_HANDOFF.md) (top = newest). Each build: `rebuild/X96_NNN/READMENNN.md` + `buildNNN.py`.

This document is written for a reviewer who has not followed the project. It explains how a 50 MP shot flows through
the app today, what goes wrong on the first shot after a start ("cold start"), what was tried, the measured
results, and the open questions.

---

## 0. Ground rules (owner's, keep them)

- Builds are **unsigned**; the owner signs. Each build is made from the **exact previous APK** (SHA-checked). Failed
  builds are archived, not deleted.
- **No warm-up capture** without the owner's agreement (no throw-away 50 MP frame at camera open).
- No change to native / noise / merge / shutter plan without a separate, justified test.
- New behaviour = opt-in switch (Experimental menu item or `Download/x96_<name>_on.txt`), unless the owner asks for a default.
- Logging goes to `Download/x96.txt` (`acquire.lg`). Every startup prints the `X96_305 exact …` marker listing builds.
- Repo hygiene: no vivo / SCAMERA files, no J0qZ / LMC XML files, no APKs, no third-party code (MSL was studied for
  ideas only). Credit Ed (RawR) for anything from his work. Ray patches are private.

## 1. How builds are made (so suggestions are actionable)

- Only small `classes5.dex` (our helper dex: `acquire`, `X96*` classes, `TemporalBinning$N` natives) and sometimes
  `classes4.dex` change. Patching is done at bytecode level with `rebuild/*/reloc306.py`:
  insert blocks at an old instruction (`IN`), replace instructions (`REPL`), add strings / fields.
  **Method ids cannot be added** (no new methods, no new classes with methods). Only API methods already referenced
  in classes5 can be called. Native code: `libtbin` (sources in `rebuild/X96_281/tbin/`).
- Checkers: `tools/dex/{tyck,outsck,dexlayck,refck}.py` + reading the disassembly (`tools/dex/dex.py`).
- So "redesign the frame path" is expensive; "change a decision in an existing method" is cheap.

## 2. The 50 MP pipeline today (frame handling)

GCam itself only knows a 12 MP HDR+ burst. We replace each 12 MP payload frame it receives with a 50 MP frame.

```
GCam HDR+ (12 MP plan, N payload frames)
   │  acquire.apply "max_hdr_plus_burst_frame_count"  → N (LMC HDR+e frames; 50 MP: max 25 ER / 30 GR3·GR1)
   ▼
fire150  ── captureBurst on our own RAW50 ImageReader
   │        ImageReader.newInstance(8192, 6144, RAW_SENSOR, maxImages 32, usage 1<<24)
   │        "at once" requests (default 20) + "paced" rest (one new request per RAW that arrives)
   │        cold rules: 329 first HDR+e of a session = 1 request, rest after its result
   │                    341 first burst of the process = 6 at once, rest paced
   │                    347 low MemAvailable → at-once cut to (avail−300)/96 MB (min 6), rest paced
   ▼
receive150 (onImageAvailable) → drain150: match RAW timestamp to capture results (X96C.meta)
   ▼
accept150: wrap Image in GCam's png, queue "X96Q" (ConcurrentLinkedQueue, drop if ≥ 28), send next paced request
   ▼
acquire.apply "hdr+ frame" (GCam delivers its 12 MP frame): close it, next150/take150 → 50 MP png from X96Q
   │        (waits up to 3 s; 4 s on the "payload frame" path; else the 12 MP frame is kept)
   ▼
mg → mg160: per-mode prep on the frame (quick_save: 0 ER, 1 SR, 2 GR3, 3 GR1)
   │   ER : bin into a libtbin pool buffer (N.a, 8192×6144×2), worker threads, X96R/X96F wrapper
   │   GR3: hot pixels / stripes / highlights in place, pack RAW16→RAW10 in place (N.k), X96R wrapper
   │   GR1: same prep in place, RAW16 quad CFA to GCam's Sabre merge (X96F wrapper on main / tele)
   ▼
GCam holds every frame until its merge (Sabre on GPU) finishes → JPEG. Frame close → Image.close (or N.r pool release)
```

Size: one 50 MP RAW16 frame ≈ **96 MB**. A 30-frame burst ≈ **2.9 GB** held until the merge ends.
The camera Images themselves are what GCam holds (GR1 / GR3), so a 30-frame burst keeps ~30 of the reader's 32
buffers busy until the JPEG is done.

Key methods (classes5): `fire150`, `X96C` (capture callbacks, `result150`), `receive150`, `drain150`, `accept150`,
`next150` / `take150` / `takeInner150`, `apply` (all GCam hooks, keyed by string), `mg160`, `clear150`, `spare264`,
`keep223` / `prevTakeInner223` (previous-shot "Bento" frames). Native pool: `libtbin` `q_acquire` / `q_release_lazy`
(40 slots, mmap, MADV_FREE on release).

## 3. Cold start: the problem and its history

"Cold" = first 50 MP shot after the app process starts. **Every XML switch, 50 MP mode change (ER/GR3/GR1) and
Experimental change restarts the process**, so in practice the owner hits cold shots very often.

Symptoms seen over time:

| Symptom | Where seen | Status |
|---|---|---|
| HAL silent: no RAW, no failure, preview stops, until leaving the app | ~2 of 9 first long HDR+e bursts (313/315/323 logs) | 329 (first request alone) → 0 stalls in tests |
| BUFFER_LOST + CAPTURE_FAILED for 22 of 28 frames, rescued by retries, JPEG ~19 s | first burst after start (340 log) | 341 (6 at once) → 0 lost, 14.3 s |
| LOW_MEMORY kill: 2nd shot 8.6 s after a cold 1st; MemAvailable 3703 → 1028 MB, `maxImages (32) has already been acquired` | 341 log | 347 cuts at-once frames when memory is short |
| 15 s memory wait → GCam timeout, 272 retries, ~35 BUFFER_LOST, JPEG ~26 s | 342 | 342 FAILED, replaced by 347 |
| Stall watchdog (324, restart after 5 s silence) fired falsely after DCG → 50 MP XML switch | 340 log | watchdog off by default (340) |
| First 50 MP preview AF spikes | fixed in 323 (stock Photo session keys) | done |

Builds involved: 305 (opt-in warm-up gate, not used: owner rule), 313 (retry 12), 324 / 340 (watchdog),
329 (gentle first HDR+e), 341 (cold 6 at once), 342 (failed), 347 (memory-aware at-once cut).

### Today's numbers (X96_356, tele ID5, HDR+e, every shot cold = first after a restart)

| Log time | Mode | Frames | Staging (356) | Tap → all frames to GCam | Tap → JPEG | Loss |
|---|---|---|---|---|---|---|
| 21:01:08 | GR1 | 20 | on | 3.4 s | 13.9 s | 0 |
| 21:01:38 | GR3 | 30 | on | 4.0 s | 15.0 s | 0 |
| 21:02:05 | GR3 | 30 | off | 3.2 s | 13.6 s | 0 |
| 21:02:23 | GR1 | 30 | off | 3.1 s | 18.2 s | 0 |
| 21:08:42 | GR1 | 30 | on | 5.3 s | 42.0 s* | 0 |

\* a second shot was taken 13 s later while this one was still merging (see §4).
Earlier today (18:40 / 18:41, main and tele GR1 HDR+e 30 f): ~17 s and ~21 s tap → JPEG.
Historic warm shots (340 log): 8–11 s. So **the merge after the last frame (10–15 s) dominates**, and cold shots are
still noticeably slower than warm ones. 341 / 329 removed the losses; the remaining cold cost is not yet explained.

MSL (Shimae's GCam fork, 3.19) notes, ideas only: it avoids queuing a burst before native setup is ready,
uses separate per-stage timers instead of one timeout, and its author claims his M1 (GR1-like) is faster than M3.

## 4. Experiment: X96_356 staging stage 1 (frame handling)

Idea taken from MSL: MSL borrows at most 2 camera Images, copies RAW out, stages in RAM or app storage, and feeds
GCam serially → 40 frames possible.

356 (opt-in, Experimental item 7, `x96_stage356_on.txt`): in `mg160`, GR1 / GR3 only, copy plane 0 into a libtbin
pool buffer, `png.close()` the camera Image at once, give GCam an `X96F` on the copy (GR3: unwrap to `X96R` after the
in-place RAW10 pack). Same 30-frame cap, same native code. Verified beforehand: the native pre-merge that would keep
camera pointers (`N.p` / `pm_register`) is never armed (`reg=-1` in every log); GCam's `h(prs)` close listeners are
only used by reprocessing.

Results (two logs, 21:01–21:02 and 21:08–21:09):
- Works: 88 frames staged, 0 fallbacks, no crash, no leak (pool back to 1 at the next shot), JPEGs saved.
- Copy: typically 20–35 ms per 96 MB; spikes 150–720 ms (≈ 10 of 88), likely reclaim under memory pressure.
- Speed: no gain. GR3 +1.4 s vs off. Burst hand-over 1–2 s slower.
- Memory: copies add ~2.9 GB per 30-frame shot **on top of** the camera buffers (the BufferQueue keeps its
  allocations). Back-to-back test: 2nd shot 13 s after the 1st → MemAvailable 768 MB, 347 cut it to 8 frames,
  38 of 40 pool slots used, both merges shared the GPU (JPEGs 42 s and 35.6 s after their taps).
- Only real benefit: the camera is free while the previous shot merges (shooting while processing).
- Current recommendation: leave it off; stage 2 (spill to storage, ~2.9 GB written per shot) and stage 3 (> 30 frames)
  not started.

## 5. Questions for the second opinion

Cold start
1. Where does the remaining cold cost come from (cold ~14–18 s vs warm 8–11 s with the same frame count)? Candidates:
   GCam / Sabre shader compile and GPU warm-up on the first merge, libgcastartup init, first-touch of 2.9 GB of
   buffers (page faults / zeroing), sensor-mode switch 12 MP → 50 MP, HAL first-burst setup. The log has
   `X96_161 PREP_MS`, `X96_217 SABRE_QUAD … compiledOK=…`, `X96_240 SABRE_CAPTURE … draws=N`, `X96_162 JPEG_EXIF`.
   What extra timestamps would split it best?
2. Is there a non-capturing way to pre-warm (no warm-up frame, per owner rule): e.g. compile Sabre shaders / create
   the GL context at camera open, pre-fault the libtbin pool, pre-allocate the ImageReader buffers?
3. Because every mode / XML switch restarts the process, could the restart itself be avoided (apply ER/GR3/GR1 or XML
   without killing the process), so most shots are warm?
4. Is a single 5 s watchdog the wrong shape? (MSL: per-stage timers.) Should 324 come back with stage-aware timeouts?

Frame handling
5. Better than 356: keep camera Images (no copy) but return them earlier, e.g. GCam releases frames after it has
   uploaded them to the GPU? Is there a point in GCam's HDR+ / Sabre path after which the CPU-side frame is no longer
   read, where we could close the Image?
6. Is maxImages 32 + 30-frame cap the right balance (MemAvailable at shot is typically 3–4.8 GB)? Would a lower reader size (fewer gralloc
   buffers) plus staging reduce total memory, or does the HAL need the depth for the 6-at-once start?
7. Copy cost: 20–35 ms per frame normally, spikes to 0.7 s. Would RAW16 → RAW10 packing on copy (MSL packs) be worth
   it for GR1 (Sabre wants RAW16 quad, so it would need unpacking again)?
8. 347's memory rule uses (at-once × 96 MB + 300 MB). With a previous shot still merging, is it better to refuse /
   delay the new burst, cut frames (current), or switch that shot to 12 MP?

## 6. Where to look

- Frame path: [X96_152_HANDOFF.md](X96_152_HANDOFF.md) (burst / pacing / matching), [X96_311_HANDOFF.md](X96_311_HANDOFF.md),
  `rebuild/X96_306` (RAW16 wrapper), `rebuild/X96_356/build356.py` (staging; shows how mg160 / X96F / X96R fit together).
- Cold start: `rebuild/X96_329`, `X96_341`, `X96_342` (failed), `X96_347`, `X96_324` / `X96_340` READMEs.
- MSL observations: [MSL_2.36_TRACE.md](MSL_2.36_TRACE.md) (older version) and the notes in §3 / §4 above.
- Logs: the owner can provide `Download/x96.txt`. Useful greps: `X96_341|X96_329|X96_347|X96_356|PREP_MS|
  SABRE_CAPTURE|JPEG_EXIF|MEM at shot|BUFFER_LOST|LAST EXIT`.
