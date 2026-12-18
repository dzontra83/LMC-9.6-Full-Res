# X96 405 — capture-crash investigation, failed 405 build, GCam-first A/B (18 Dec 2026)

Device vivo X300 Ultra V2562, firmware PD2547BF_EX_A_17.1.7.7.W20.V000L1, Android 17, kernel
6.12.58-android16-6. Temporary KernelSU root through LADB, SELinux enforcing throughout. App
org.codeaurora.snapcam (LMC 9.6 port).

Continues [X96_404_ROOT_CRASH_HANDOFF.md](X96_404_ROOT_CRASH_HANDOFF.md) (commit 45afe81).
**Daily build stays signed X96_404.** X96_405 failed twice on the device and is archived in
[rebuild/X96_405](../rebuild/X96_405/README405.md); do not install it.

## 1. Current state (as of 11:56, 18 Dec)

- Installed: **signed X96_404**.
- Markers in `Download/` that must stay:
  - `x96_temp404_on.txt` — the 404 AF temperature fix is **opt-in**, not default. Verified active at
    11:54: `X96_404 tz_shell Celsius=24` then `X96_404 temperature builder.set succeeded`.
  - `x96_gfirst390_off.txt` — **running A/B test** (section 6). Verified: `X96_390 ID3 GCam-first
    disabled by marker`.
- `x96_gfirst366_off.txt` was removed (it does nothing on main camera ID3, see 6.1).
- `x96.txt` was deleted around 11:54; the app recreated it. Shots before that are analysed below.

## 2. Verified static findings (exact-hash binaries)

Binaries pulled from the phone (`x96libs.tar.gz`), hashes match the 404 handoff:
`libvcf_session.so` 10414f78… (BuildId 2cc38b556205711773c822a3952418ae),
`libvcf_platform_utils.so` 4941755a… (BuildId de5a19efac7ffd7d5cc8dea04c65ddd8),
`libvcf_core_utils.so` 26e4c049… (BuildId 023042d3b29cd3f136be326e559de640).
Executable PT_LOAD file offset == vaddr in all three, so offsets below are usable as uprobes on this
firmware. Disassembly: llvm-objdump (aarch64). Vendor binaries are not committed.

### 2.1 Class B (NULL StreamInfo) chain — confirmed
- `ScBufferManager::createIOMap` 0x1d1d80; crash call 0x1d32e0 = +5472.
  `allocateTempBuffer` 0x1d482c; its call to `setImageInfo` at 0x1d4ae0 = +692.
  `ImageBufferBuilder::setImageInfo` 0x97228; fault 0x97260 = +56, `ldr w8, [x22, #0x78]!` with no
  null check. Matches tombstone_30 (fault addr 0x78, x1 = 0).
- `createIOMap` builds a working vector from `SessionRequestBuilder::getNodeInfo(id)` → node array at
  NodeInfo+0x20/+0x28 (16-byte shared_ptr entries), keeps entries whose first word ≠ 0, via an
  unnamed vector push helper at 0x8f900 (a `push_back`, it does not create nodes).
- Node descriptor (POD, no vtable): **NodeBufferType u32 at +0x0**, `shared_ptr<StreamInfo>` at
  **+0x18** (object) / **+0x20** (control block). The node objects pre-exist (built at request/DAG
  configuration); `createIOMap` only reads +0x18 — no store to +0x18/+0x20 anywhere in the function.
- **Guard that does not guard:** 0x1d2b68 `ldr x8,[x22,#0x18]; cbnz` → if NULL it logs
  `"[ERROR] ScBufferMgr.cpp:284 createIOMap() HAL buffer without streamInfo!!!"` (strings 0x58f12,
  0x51da1, 0x5ba9e, 0x56640; tag `vcf`) and then **falls through to the type dispatch at 0x1d2c4c
  anyway**. A null-StreamInfo node always continues.
- Dispatch on `[node+0]`: ≤3 → 0x1d2ddc (1 → 0x1d3188, 2 → 0x1d310c, 3 → 0x1d4588, 0 → error
  0x1d470c); 4 → 0x1d2ea8; 5 → 0x1d2c70 (`notifyRtReqSubmit`); 6 → 0x1d2f48 (StreamBufferBuilder);
  7 → 0x1d2e0c. **The crash site 0x1d32e0 is reached only from type 1.** Inside it, 0x1d3190
  (`[sp,#0x58]` > 0xc) jumps straight to the `allocateTempBuffer` call, skipping the
  `createStreamBuffer` + stream-match block.
- In `allocateTempBuffer`, if `[mgr+0x164] != 0` the code reads StreamInfo+0x80 itself (0x1d4970);
  the fault was at 0x78 inside `setImageInfo`, so that branch was not taken on the crashing call.
- Writers of a node's +0x18 are in DAG/config code (`DefaultPipeRequestConstructor::createPath`,
  `Dag::config`, `Dag::convertStream`, per-node `setStreamInfo`/`setConfigStreams`); not traced
  further.

### 2.2 Class A abort — confirmed again on a new crash
tombstone_31 (10:14:50, pid 623, tid 16356 `V_olReqExe`), SIGABRT, abort message
**`ol request(53) error from platform is notified, flushState:0`**. Stack: `abort` ←
`buildOLInfo+4032` (0x191978) ← `dealOLRequests` (0x18b5f4) ← `olProcessExecutor` (0x18a71c).
Same signature as tombstone_29 (23:10, 17 Dec). The platform (kernel/ISP) reported an error on the
offline request and `buildOLInfo` aborts instead of handling it.

## 3. Runtime traces this session

Scripts in [research/X96_405](../research/X96_405/). All read-only uprobes on `libvcf_session.so`
(hash-gated), private trace instance with cleanup trap, SELinux untouched, pointer values only.

| Run | Time | Provider | node_enter | types | null | Notes |
|---|---|---|---|---|---|---|
| x96sinfo_9940 | 09:16 | 22485 | 34 | 17×2, 17×3 | 0 | one shot, clean |
| x96sinfo_18626 | 09:24 | 22485 | 34 | 17×2, 17×3 | 0 | one shot, clean |
| x96sinfo_30140 | 09:33 | stopped | 0 | — | — | after `ctl.stop`, camera could not open |
| x96sinfo_5667 | 09:35 | 623 | 34 | 17×2, 17×3 | 0 | after `ctl.start`, clean |
| **x96watch_1458** | 10:11–10:14:51 | 623 → 16951 | 1164 | 249×1, 288×2, 383×3, 244×6 | **0** | caught **class A** (tombstone_31) |

- Probes: `node_enter` 0x1d2b68 (`node=%x22`, `stream=+u24(%x22)`, `ctrl=+u32(%x22)`,
  `type=+u0(%x22)`), `node_null` 0x1d2b70 (fires only on the null branch), `precrash_copy` 0x1d32a8
  (adds `reqid=%x0`).
- All 17 type-2 nodes in a shot share one StreamInfo (the reused realtime input); type-3 nodes each
  have their own.
- Queue403 trace x96queue_21569 (08:58) ran during the class-B crash (provider 3515 → 22485): both
  `createRdiMap` calls returned rc=0 (req 53 and 55) on thread `V_olReqExe-21834`; the crash thread
  is 21835 `equestSubmitter`. Class B therefore does not need a failed RDI map. Ordering against
  the exact fault instant is not proven (different clocks).
- tombstone_30 thread list: 29 `V_DagCfgNId` threads, all parked in `futex_wait` at the crash
  instant — a thread pool, not caught writing. No evidence of an active config race.

### Two class-B mechanisms (still open, the watch script tells them apart)
1. **Null at loop entry**: `node_null` fires and `node_enter` shows `stream=0x0`; the vendor guard
   logs `HAL buffer without streamInfo`.
2. **Cleared between check and use**: `node_null` does not fire, `node_enter` shows `stream≠0`,
   `precrash_copy` shows `stream=0x0` for the same node, no guard log.
Neither x96queue `camera.txt` nor the 23:10 app log can show the guard string (both are filtered
views without it). `X96_StreamInfo_Watch.sh` greps full logcat for it.

## 4. Corrections — conclusions from earlier today that were wrong

- **"Type-1 nodes only appear in crashing sessions."** Wrong: x96watch_1458 shows 249 type-1 and
  244 type-6 nodes, all with valid StreamInfo, in normal use. The single 50 MP ZSL shots of the first
  runs simply contain only types 2 and 3.
- **"Crashes happen on a freshly started provider (cold start)."** Wrong. It rested on the
  tombstone field `Process uptime: 0s`, which is **not reliable on this phone**: provider 623 was
  started by `ctl.start` around 09:34 and its tombstone at 10:14 still says `0s`.
- **"The first burst races a session that is not streaming yet."** Wrong. Before the 10:14:50
  crash, preview results (`X96_152 AF_FRAME tag=1`) arrived every ~50 ms for many seconds: CLICK
  10:14:48.770, BURST_ARMED 48.874, `50 MP burst sent after GCam's own stills` 48.935, abort
  50.418, `X96_272 RETRY` 50.827. The 23:10 log's "first preview frame 58 ms after the burst" was
  the re-issued repeating request #3, not the first frame of the session.
- Consequence: the readiness gate built as 405 addresses a cause the data does not support.
- `setprop ctl.stop vendor.camera-provider` does **not** give a cold start: the provider is not
  respawned on demand and the camera stays dead until `setprop ctl.start vendor.camera-provider`.
  A reboot followed by a first shot did not reproduce the crash either (owner, 17 Dec night).

## 5. X96_405 — failed, archived

Design: opt-in (then default-on) helper `gate405` called at `fire150` +24 that waits up to 400 ms
(20 ms poll) until `X96RDY150 == X96GEN150`; `result150` prepended with `X96RDY150 = X96GEN150`.
Built with the repo toolchain: `temp405.py`, `reloc306.py` re-pointed from the 403→404 insert slot
(index 144) to 145 for the 404 base, `build405.py` = `build404.py` with the 144→145 checks and the
404 parent hashes (APK 67f8f15a…, classes5 7b658bbe…). All of the build's static checks passed both
times; the device rejected both.

| Version | SHA-256 (unsigned APK) | Result on device | Cause |
|---|---|---|---|
| v1 (opt-in `x96_gate405_on.txt`) | f8c6ba09fd18e81e39489eb1d7f643b81c11279109209ab9708bd1e3accd0d94 | crash on opening: `ClassNotFoundException: acquire` from `com.RamPatcher.NoiseModelLock` | helper `code_item` declared `tries_size = 0` but carried a try item and handler list; dex2oat rejected `classes5.dex` |
| v2 (default ON, off: `x96_gate405_off.txt`) | bbeacea106fced8d4c892b3cc6c2d667f051914cbf54c3f0cbf0db36dc80d82d (classes5 9fe7b956…) | opens, takes no pictures | `VerifyError: X96V.ztemp405 [0x1A] tried to get class from non-reference register v1 (type=Conflict)` — the loop stored the `cmp-long` result in v1, which held the Properties map |

Effects of v2 while installed: ART rejected the whole `X96V` class, which also holds the AF code
(`af383*` fields, `ztemp404`, `trace152`), so the 404 AF fixes were inactive; every `fire150` call
threw and was retried (9,443 `FIRE_ENTRY` in one log vs ~100 per normal session). Reinstalling 404
restored everything; nothing persisted.

Lessons for the next bytecode patch:
- The build's re-disassembly check does not validate a new method's try/handler section or run the
  ART verifier. Check a new `code_item` header against its try data, and track register types across
  loop back-edges by hand.
- `fire150` runs for every GCam request (preview included), not only the shutter; code at its top
  runs on every request.
- Never stack a second helper on the 144/145 slot without re-reading the whole `reloc306.build()`.

## 6. Burst-load hypothesis and the running A/B test

### 6.1 How the 50 MP shot is sent (from the 404 dex)
- `fire150` (method 188 in 404 classes5): direct `captureBurst` calls at 3509 and 3599 (two
  request-list variants); the 366 path instead posts the burst with `postDelayed(150 ms)` (logs
  `X96_366 … held 150 ms`). `X96_396 BURST_ARMED` at 3626, `X96_155 RAW50 initial captureBurst
  submitted` at 3646. With ID3 GCam-first the log shows `X96_358 50 MP burst sent after GCam's own
  stills`.
- 23:10 log check: 46 preview results in the 8 s before that burst, the last 4 ms before it.
- **On main camera ID3, GCam-first is controlled by `x96_gfirst390_off.txt`**, not 366:
  `flag154("x96_gfirst358_on.txt")` returns true when `X96CAM == "3"` unless `x96_gfirst390_off.txt`
  exists (logs `X96_390 ID3 GCam-first enabled/disabled by marker`). `x96_gfirst366_off.txt` is
  checked only on the other path. `flag154` caches marker results per process: force-stop after
  changing a marker.
- Per shot: GCam's 2–3 stills, then `burst: total 17, at once 6, then one per frame: 11`. About 6
  of our still requests stay in flight, plus GCam's — roughly 8–9 at the peak.

### 6.2 Why this is the current suspect
RawR's `docs/vivo-fullres.md` (same phone, full-size stills queued to the same vivo pipeline):
6–7 queued completed; 8 needed a reader retry; 10 gave a capture failure; 16 crashed the camera
provider (SIGSEGV in `com.qti.stats.asd.so`); 16 sent one at a time completed. Every still request
becomes a vivo VCF offline (`ol`) job, and both crash classes are inside that offline job code
(`olSeqExecutor`/`createIOMap`, `olProcessExecutor`/`buildOLInfo`). Caveats: RawR measured 200 MP
(F85); 50 MP frames are a quarter of the size. Tombstones go back to 9 Dec, before GCam-first (366)
existed, so GCam-first can only be part of the in-flight load.

### 6.3 Test running
- Started **11:25:14** with `x96_gfirst390_off.txt`, 404 signed, `x96_temp404_on.txt` present.
- Results so far: 7 shots 11:25–11:39 and 1 at 11:54, all clean (17/17 RAW50 frames, 17
  `EXIF_INPUT`, JPEG written, no NO_MATCH/MISS/RETRY/STALL/driver died/CAPTURE_FAILED). Time to JPEG
  6.3–9.5 s, same range as GCam-first on (6.4–8.3 s).
- Baseline crash rate with GCam-first on: 17 Dec tombstones at 11:42, 11:49, 12:44, 14:48, 19:04,
  21:32, 23:10; 18 Dec at 08:58 (class B) and 10:14 (class A). The 10:11 watch session had 1 crash
  in about 24 shutter presses.
- Needed: about **40–50 shots** with no crash before calling it a difference. Count with
  `su -c 'ls -lt /data/tombstones | head -12'`. Also compare GR1/Bento image results.
- If crash rate drops: next change is the at-once count (6) or more sequential submission, a number
  in existing `fire150` logic. If it does not drop: the in-flight load from GCam's stills is not the
  cause; look at the 50 MP burst itself and section 7.

## 7. Other open leads

- **RDI buffer span vs geometry** (from the 404 handoff): `IFE_RDI_0` mapped span 25,006,080 bytes
  (= 4080×3064×2, page-rounded) while geometry says 8160×6128 stride 16320 (~100 MB).
  [X96_DmaBuf_Watch.sh](../research/X96_405/X96_DmaBuf_Watch.sh) samples the provider's dma-buf
  sizes (≥ 8 MB, deduplicated by inode) every 0.5 s and stops on a new tombstone. Look for
  25,006,080 (12 MP-sized RDI), 100,012,032 (full 8160×6128) and 100,663,296 (app 8192×6144 RAW50
  reader). Not yet run through a crash. It sees sizes, not which buffer is `IFE_RDI_0`.
- **Class B mechanism 1 vs 2**: needs one `X96_StreamInfo_Watch.sh` capture of a class-B crash.
- **EXIF exposure** (cosmetic, pre-existing in 404): sometimes the JPEG EXIF exposure is GCam's
  12 MP still exposure, not the 50 MP frames' (e.g. 1/125 s vs 1/30 s; 3 of 11 shots in the 10:11
  log, 2 of 4 at 11:18).

## 8. Scripts (research/X96_405)

| Script | What it does | Run |
|---|---|---|
| `X96_StreamInfo_Origin.sh` | 60 s uprobe trace of `createIOMap` nodes for one shot | `su -c 'sh /sdcard/Download/X96_StreamInfo_Origin.sh'` |
| `X96_StreamInfo_Watch.sh` | same probes, 4 MB buffer, runs while you shoot, dumps on a new tombstone (default 900 s) | `su -c 'sh /sdcard/Download/X96_StreamInfo_Watch.sh 1800'` |
| `X96_DmaBuf_Watch.sh` | read-only dma-buf size inventory of the provider, dumps on a new tombstone (default 600 s) | `su -c 'sh /sdcard/Download/X96_DmaBuf_Watch.sh 1800'` |

## 9. Guardrails (unchanged)

No firmware or vendor writes, no remount, no `setenforce`, keep SELinux enforcing. Do not change the
404 temperature handling, GPU priority, GR1/GR3, Bento or FullRes configuration. One controlled
change at a time. New behaviour ships as a marker switch. No new build until a test points at a
real cause.
