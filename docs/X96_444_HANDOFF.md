# X96 444 handoff — Vivo X300 Ultra (V2562), 2026-12-19

**Current owner-confirmed baseline: 444.** Owner: “Works great” after the 444 test.
Daylight and extended multi-shot stress testing remain open. Do not roll back
working fixes or introduce speculative APK changes.

## Start here

- Prior context: [442 handoff](X96_442_HANDOFF.md), [423 handoff](X96_423_HANDOFF.md),
  [noise plan](X96_NOISE_PLAN.md). The 442 handoff's proposed 443 implementation
  is superseded by the actual [443 implementation notes](../rebuild/X96_443/README.md).
- Source: [443](../rebuild/X96_443/) and [444](../rebuild/X96_444/). Both are
  self-contained patch builders, not APKs. Sign the output with the owner's usual workflow.
- Keep X300U separate from X200U. Root via KernelSU/LADB is for measurement only.
  Keep SELinux enforcing, no vendor/APK changes on device beyond installing the
  owner-signed test app; normal operation is rootless.
- Preserve the 404 AF temperature correction, 390 GCam-first OFF, 420 manual
  exposure override fix (auto-only limits), cold-start improvements, GR1/GR3,
  12 MP/DCG and 50 MP FullRes paths. Preserve all other experimental defaults.

## Exact build chain and state

| Build | Exact unsigned APK SHA-256 |
|---|---|
| 442 | `48d57898324366c5d0ca8739a71b470eabb4bb1d977a6c97245085a26725b59a` |
| 443 | `e9a5dcb8e5e62fb3ae0775dd3a73fd24e66d58601658f240470f7f952ac47a24` |
| 444 | `dacc23f4446199d3c6eb367b0e6ceeecb72227d3bf525688c3f7ef8368fe70c9` |

From the repository root, with the exact unsigned 442 APK:
```sh
python3 rebuild/X96_443/build443.py XENIUS_X96_442_UNSIGNED.apk XENIUS_X96_443_UNSIGNED.apk
python3 rebuild/X96_444/build444.py XENIUS_X96_443_UNSIGNED.apk XENIUS_X96_444_UNSIGNED.apk
```
Python 3.11+; do not use -O (assertions are verification). Do not apply to a
signed, renamed-but-different, or other build. No APKs in Git.

### 443 — per-shot full-resolution NIGHT_RGB snapshot

Actual code (not the 442 proposed ArrayList plan): fire150 reserves the
snapshot after bracket149 (CU2263); after successful submission or deferred
scheduling (CU3788) it publishes one entry per generation. Uses existing
ConcurrentLinkedQueue methods and Properties.putIfAbsent; per-shot ISO, ET,
lens, generation and elapsedRealtime. crg212 only consumes for >20 MP RGB.
Uses local snapshot values, not overwritten global freeze slots; legacy slots
remain unchanged for other consumers.

Max four pending entries, max age 60 s; duplicate-generation guard.
Overflow/stale or non-full-res RGB while pending quarantines the queue until
process restart rather than silently dropping oldest. No clear150 reset
because BEGIN calls it before every shot. Off marker:
`x96_nightsnap443_off.txt` (force-stop after changing). No noise coefficients changed.

Limits: FIFO, not an independently identified RGB result. An aborted shot or
out-of-order completion can still mispair. A scheduled burst is not proof of
HAL submission. Pending count assumes serialized producer. Test these before
claiming fully robust identity matching. Owner tested 443 and reported good
low noise; isolated missed JPEG when opening settings before processing,
and an occasional suspected frame mismatch were not reproducible/established.
Pink/green chroma in extremely dark flat walls was also seen in RawR; do not
assume it is introduced by this queue. 212 stays on, 213 shadow tint stays
off; avoid more coefficient tuning without controlled comparisons. Old banner
text is historical; runtime flags are more authoritative.

### 444 — two permanent defaults

No new algorithms, no native changes. Exactly nine gate sites change:
- classes7 camera_fast_restart.getCameraIdList CU65 and onRestart CU0:
  `x96_lens430_on.txt` check always true (430 ON). Existing soft-switch fallback
  behavior remains; activity recreation does not restart the process.
- classes5 LX96V.pv CU501, LX96V.vf CU776, acquire.balET254 CU58/203,
  balISO254 CU58/159, fire150 CU1781:
  `x96_motion378_off.txt` check always true (378 OFF).
  The two-gate exposure paths are important: disable both preview and burst
  short-shutter behavior, not just one. Earlier testing found excessive
  underexposure with 378 ON in low-light tele HDR+ with 2 frames (reported
  1/100 ISO1600 vs off around 1/15 ISO3200). Do not re-enable by accident.
- In-place const/4 true + NOP padding replaces the 6-code-unit marker-check
  sequence, preserving branch offsets; old implementation and unused marker
  strings remain. New banner: X96_444 430 ON; 378 OFF; 443 retained.
- No changes to 443 queue, noise defaults, manual exposure or libs.
  Remove both obsolete markers from Download; other flags remain unchanged.

Static verification: SHA-256 exact parents, exact opcode matches and branch
targets, identical method/type/field/proto tables, all 249 classes5 and 11
classes7 method bodies checked, DEX SHA1/Adler32, all 2566 ZIP entries
CRC/alignment/equality. Only classes5.dex and classes7.dex differ from 443.
444 classes5 SHA256
`395b1b9503ff6e54ecd4034b4d2b4139080542ee948aa47daaeb9da7fb08490b`;
classes7
`49aaa8885d77a7563913ac4fac31f058ff11d9fa168207838cd0bed21e3f6ba1`.

## 444 runtime result (owner log, 2026-12-19 23:16 local)

Source: x96.txt from the owner (1.3 MB); selected sanitized lines in
[evidence](X96_444_TEST_EVIDENCE.txt). No raw log or APK uploaded.

Six successful soft switches, all idle (processing=0). Correct relist, gidx
and per-lens LMC patch suffix in every event.

| Lens ID | Lens suffix | gidx | Switch hook duration |
|---|---|---|---|
| 9 | _4 | 3 | 19 ms |
| 5 | _3 | 0 | 9 ms |
| 3 | empty | 1 | 7 ms |
| 4 | _2 | 2 | 8 ms |
| 3 | empty | 1 | 13 ms |
| 5 | _3 | 0 | 8 ms |

These durations are hook timings, not displayed viewfinder latency.

Three tele 50MP night snapshots; each push matched its pop and NIGHT_RGB ISO.
All pops left=0; these are serial shots, so do not treat as an overlapping
FIFO stress test.

| Generation | Preview ISO | Preview ET | Pop age | Final NIGHT_RGB ISO |
|---|---|---|---|---|
| 162103830 | 12800 | 79.99994 ms | 4746 ms | 12800 |
| 51265346 | 11269 | 69.999945 ms | 4919 ms | 11269 |
| 138066382 | 12772 | 59.999965 ms | 4276 ms | 12772 |

Each shot logged X96_421b tele ZSL 50 MP ceiling: 50 ms ISO3200 ->
66.666667 ms ISO3200 (1/15 s), consistent with disabled motion profile.
NIGHT_RGB s=256, flags=32795 (bit 4 shadow tint not set), neutral tint
diagnostic zero. No fatal crash, VerifyError or HDR+ processing failure
found in the supplied log. Some unrelated Android/Google services warnings
appear; not a completely error-free log. Manual exposure was not directly
established by this specific trace; code unchanged. Owner visual verdict
“Works great.”

## Next steps (no build needed)

1. Daylight: main/tele/UW/200 mm, 12MP and 50MP, HDR+ and HDR+e. Check colour,
   highlights, fine detail, lens suffixes and actual JPEG resolution.
2. Test 2-frame tele HDR+ in dim light; verify no 1/100 motion cap. Compare
   same scene/brightness, keep frame count and exposure controls fixed.
3. Two quick fullres night shots, change lighting or lens between them;
   compare push A, push B, pop A/NIGHT_RGB A, pop B/NIGHT_RGB B and JPEG order.
   Test cancellation/settings only separately; do not conflate with successful shots.
4. Manual ISO and shutter at several values, confirm actual capture values,
   not just preview. Leave the auto-only 420 limits in place.
5. Keep 444 as baseline if these pass. No noise changes solely to remove
   slight extreme-shadow chroma also present in RawR. For controlled NR
   comparisons isolate one variable at a time.
6. Carry over unresolved 442 issues: EXIF 35mm equivalent focal length;
   429 highlight AE cap -12 steps = -1.2 EV versus intended -2 EV; more than
   one prior-lens photo in flight can still present deferred libgcam patch
   timing risk. No fix claimed here.

## 444 owner test round 2 (2026-12-19 23:30 – 2026-12-20 08:06, x96.txt only)

Verdict: **444 is the daily baseline.** Every test below passed; nothing needs a build.

| Test | Result |
|---|---|
| Night snapshot, two overlapping 85 mm 50 MP shots (dark, then lamp) | `push … size=2`; A popped its own ISO 10459 (s=256), B its own 527 (s=0) ✓ |
| Overlap across a lens switch (85 mm B in flight, then 35 mm) | queue size=2 across the switch; each photo popped its own value ✓ |
| Lens switch while previous photo processes | frame data at next shutter, libgcam patches at previous photo's final RGB, every time ✓ |
| Morning daylight round 35 → 85 → 14 → 35 → 35 | libpatch `''` / `_3` / `_2` / `''` / `''`; gidx 0 / 2 / 1 (start lens 35 mm); sensor sizes 8160×6128 / 8160×6144 / 8192×6144; no HDR+ errors ✓ |
| 35 mm overblown once | not a switch fault: shot before viewfinder AE settled. Fresh-start 35 mm and switched 35 mm plan identically (GCam plans main ~2 EV under VF: 1/125 s ISO ~97, p99.9 243–248) ✓ |
| Manual exposure | 35 mm 1/60 ISO 800 ✓; 85 mm 1/30 ISO 1600 ✓; 35 mm 1/15 ISO 3200 → sensor 1600 (known 50 MP HAL cap main 1600 / tele 3200) with `postRawBoost=200` (×2) restoring brightness ✓ |
| 444 motion off, 85 mm dim 12 MP | DCG night 6 frames at 1/15 s (ISO 799 + 5100), no 1/100 s ✓ |

Notes from the round:
- `SENSOR_RESULT` requested ≠ delivered when GCam plans two different frames (UW daylight: 1.76 ms ISO 72 short frame +
  8 ms ISO 130). The line compares against the short frame; the burst follows the plan. Not a fault.
- UW 50 MP `X96_283 RAW_COLUMN v285 result=255` (main / tele return 0). Already present in the 19:12 log on 2026-12-19
  with LMC app-restart switching, so not from the soft switch. Meaning of 255 in `LX96Cfa187.z` not checked; look only
  if UW 50 MP shows vertical stripes.
- One native crash, 2026-12-19 23:46:10, first 12 MP DCG night shot (85 mm) after a cold start: `GcamTasks:2` in
  `files/libgcastartup.so`, abort "stack corruption detected (-fstack-protector)", ~0.25 s after shutter while the 6
  ZSL frames were handed to HDR+. No Xenius native lib in the thread, no lens switch before it. Not symbolizable: the
  loaded copy is not the APK's libgcastartup.so (rel pc 0xa193dc falls in the APK copy's .rodata). Same mode worked on
  the next shots. Not reproduced since. If it repeats: tombstone `.pb` + x96.txt + logcat, note lens / mode /
  first-shot-after-start.

Still untested (rare): a lens switch while **two** old-lens photos are both still before final RGB. In low light the
50 MP shutter stays blocked ~10 s, so the second shot arrives only ~1 s before the first finishes; four attempts
missed. If it happens, the second old photo finishes with the new lens's libgcam patches (it still saves). Fix if seen:
make the deferred re-patch wait until the night queue (`X96SQ443`, `left=`) holds no old-lens entries.

Open, low priority: EXIF ISO shows 1600 for manual 3200 on main 50 MP (could write the requested value); EXIF 35 mm
equivalent focal length wrong; 429 cap −12 steps = −1.2 EV (−20 for −2 EV).

## Credits

Soft lens switch (430–442) is built on the "lens restart mode" idea from the **MSL** GCam mod by **Juhana**.

## Reproducible logs with root (optional)

Use LADB and KernelSU root for capture, not camera operation. Before test:
```sh
su -c 'id; getenforce'
su -c 'logcat -b all -c'
```
After test (avoid Ctrl+C in LADB):
```sh
su -c 'logcat -b all -d -v epoch > /sdcard/Download/x96switch_logcat.txt'
su -c 'getenforce; cat /sys/kernel/tracing/uprobe_events; ls /sys/kernel/tracing/instances'
```
Upload x96.txt, x96switch_logcat.txt and matching JPEGs, with lens/shot order,
frame count, app mode, manual values and any flags. Redact unrelated private
log data before sharing. No permanent vendor edits, no SELinux changes.
For native crash: preserve corresponding tombstone and KMD coredump;
do not guess crash cause from directory timestamps alone.
