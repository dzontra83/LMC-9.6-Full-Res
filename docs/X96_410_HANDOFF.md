# Xenius X96 — 406–410 shutter, preview and acquisition handoff (2026-12-18)

## Resume here

Current device-tested candidate: **410**, main 35 mm (camera ID3), 50 MP GR1, 17 frames. Owner describes improvement as small; framing shift is now acceptable. Do not change AF/OIS/crop for this task without new evidence. 406 is the pre-performance baseline; 409 is the direct parent of 410. No 411 code or APK exists. Do not confuse host validation with ART or camera-runtime validation. Roll back to signed 410/409/406 if a new experiment regresses.

Goal: fast response to shutter; shorter actual viewfinder freeze; live correctly positioned preview during Sabre; earlier next shot without losing frames, quality or stability. No permanent vendor changes; preserve SELinux enforcing. Do not change thermal correction, raw processing, AF, GCam-first, or frame total as collateral changes.

## Earlier groundwork

See [404 runtime validation](../archive/docs/X96_404_RUNTIME_VALIDATED.md), [404 root crash handoff](../archive/docs/X96_404_ROOT_CRASH_HANDOFF.md), [404 handoff](../archive/docs/X96_404_HANDOFF.md). The AF temperature correction is separate from performance scheduling. Historical 23:10 crash at libvcf_session.so buildOLInfo+4032 (tombstone 29), StreamInfo null documented in prior handoff, must not be treated as resolved by a preview timing change. Earlier cold-start failures mean the first-frame guard is important. Repository has no docs/X96_405_HANDOFF.md at parent commit; 406 was built directly from exact 404, not an assumed 405.

## Builds and exact ancestry

All are unsigned APK patches; user signs using the same existing key (MT Manager/normal signing workflow). Rebuild sources, per-build original notes, method listings and root trace scripts are under [rebuild/X96_406_410](../rebuild/X96_406_410/). No full APKs committed, by owner request. Use exact unsigned parent bytes; a signed APK is not a substitute. Host scripts assert parent SHA256, DEX hash, changed bytes, methods/tables and preserve non-target APK entries, CRC and alignment. No ART runtime verifier on host. Do not silently substitute other parents.

| Build | Parent | Change / status |
|---|---|---|
| 406 | 404 | 404 temperature ON; ID3 390 GCam-first OFF; removed 346 OFF-override options (unchecked behavior retained), 356 staging UI removed and default OFF; Smart AF button removed and disabled; four remaining Experimental switches preserved. No vendor/native changes. |
| 407 | 406 | Restores optional 356 marker gate only; stage OFF equivalent to 406. Stage ON failed to execute expected RAW corrections; do not use. |
| 408 | 406 | Initial active 358 group 6->3, paced remainder; worse aggregate freeze and latency. Rejected. |
| 409 | 406 | Initial group 9, remaining paced (9+8 at 17); shared scheduler, not main-only. Improved single long freeze vs 407 in one sample, but not controlled. |
| 410 | 409 | Main-ID3 AE guard accepts SEARCHING/CONVERGED/LOCKED (1/2/3) if consecutive ET*ISO stable within 92–108%; previous 85–115% only states 2/3. Two samples, same session and fresh <=550 ms, previous sample <=650 ms, deadline 2500 ms / pressure 8500 ms and 100 ms poll unchanged. No scheduler, AF or processing change. Runtime candidate accepted for next iteration. |

Original README timing descriptions sometimes say "after arm"; FIRST_PICK_MS/LAST_PICK_MS and the EXIF figures in the comparison below are app burst-BEGIN-relative where aligned to wall logs, not necessarily BURST_ARMED-relative. Treat 407–409 earlier figures as approximate logged timers, not a controlled benchmark.

### Reproduce
From the source folder, place exact XENIUS_X96_404_UNSIGNED.apk (SHA256 in SHA256SUMS.txt) alongside scripts. Python 3 stdlib. Never run python -O (assertions are integral).
```sh
python3 build406.py XENIUS_X96_404_UNSIGNED.apk XENIUS_X96_406_UNSIGNED.apk
python3 build407.py XENIUS_X96_406_UNSIGNED.apk XENIUS_X96_407_UNSIGNED.apk
python3 build408.py XENIUS_X96_406_UNSIGNED.apk XENIUS_X96_408_UNSIGNED.apk
python3 build409.py XENIUS_X96_406_UNSIGNED.apk XENIUS_X96_409_UNSIGNED.apk
python3 build410.py XENIUS_X96_409_UNSIGNED.apk XENIUS_X96_410_UNSIGNED.apk
sha256sum -c SHA256SUMS.txt
```
Use saved original APKs in owner Library if necessary (filenames in manifest). All hashes refer to unsigned artifacts. The source patch zips are provided separately from editable scripts.

## Results (not a controlled A/B)

| Build/shot | Group | Sensor span s | Last pick s | SF largest gap s | EXIF entry s |
|---|---|---:|---:|---:|---:|
| 407 stage OFF | 6+11 | 1.801 | 2.607 | 2.812 | 8.989 |
| 408 | 3+14 | 3.870 | 4.368 | 1.253 | 10.546 |
| 409 first run | 9+8 | 1.388 | 2.407 | 2.389 | 9.829 |
| 409 repeat 1 | 9+8 | 1.223 | 2.222 | unreported | unreported |
| 409 repeat 2 | 9+8 | 1.046 | 1.849 | unreported | unreported |
| 410 shot 1 | 9+8 | 2.044 | 2.647 | 2.854 | 9.381 |
| 410 shot 2 | 9+8 | 1.064 | 1.754 | 2.605 | 8.642 |

408 had ~4.587 s combined long presentation gaps (6 gaps); more short groups do not necessarily improve the experience. 406 five shots with 329 ON: mean first pick ~1.06 s, last pick ~2.12 s; largest preview result gap ~1.71 s; held=0 ~9.0 s. 329 OFF three shots ~0.60/2.32/2.11/9.34 s. Not matched exposures. Do not disable 329 globally. 409 repeat showed actual AE-related 1506 ms shutter deferral in one scene. 410's exposure guard passes both shots in ~1 ms; replay of second shot samples predicts old 409 would defer. Does not establish exact saved latency, or that 410 improves freeze. 410 min MemAvailable ~1.215 GiB; prior 409 ~1.36 GiB. 952 distinct SF present timestamps, median 33.18 ms (~30 FPS), two capture gaps above plus 0.564 s outside captures. SF presents are not AF metadata; deduplicate the second column and exclude zero/sentinel timestamps. SF uptime clock and app timestamp use different basis; estimate offset from timestamped blocks and do not report false precision.

### 410 verified details

- Click->PASS: 0.894/1.010 ms; click->BEGIN 67.8/26.7 ms; click->BURST_ARMED 130.2/62.5 ms.
- First pick 1117/1095 ms; last pick 2647/1754 ms (app timer relative to BEGIN).
- 17/17 picks, 17/17 RAW hot/column corrections, 17/17 Sabre draws each; wrappers zero at 8.106/7.509 s after BEGIN. EXIF entry 9.381/8.642 s; EXIF entry is NOT JPEG saved or next-shot-ready.
- Exposure: shot 1 = 16 frames ISO223, 33.333 ms + short ISO157 8 ms; shot 2 = 16 frames ISO50, 28.841 ms + short ISO50 6.3667 ms. No visual JPEG test from logs alone.
- 404 builder.set succeeded; four override markers absent; SELinux Enforcing.
- Both shots use 329 first-frame guard: 553/600 ms from gentle log to rest-of-burst submission. Earliest sensor interval ~536/531 ms. No additional OPEN/SESSION_OUTPUTS/SESSION_EVENT logged between captures, but this alone does not prove camera session object identity.
- Source raw logs: owner Library x96(20261218-123540).txt, x96render410_22330.txt (and older traces). Public repo contains selected technical events, not full raw device dumps or recording.

## Next implementation target: 411 (NOT BUILT)

Confirmed bytecode path in classes5.dex Lacquire.fire150(Object,Object) method ID188, same in 409/410. Code-unit offsets, not ELF byte offsets:
- 3220 removes X96R329; 3225 checks x96_gentle329_off.txt; 3233 checks HDR+e.
- 3237 gets X96M358, then 3245 gets X96P358. Missing/invalid map or null previous value from map.put("burst", list) routes to 3354.
- 3354 forces v3=1; 3355..3357 removes X96G329. 3362..3368 retrieves that session sentinel and compares identity to v10 (session). If identical, bypass gentle path to 3514. Otherwise 3370..3416 constructs first-only and rest lists, stores X96R329 and session X96G329. 3419 logs "first of this session". The removal makes sentinel test fail on this fallback each time. Only references to X96G329 in this DEX are in fire150. Do not assume which of the three fallback conditions hit without instrumentation.
- Both runtime shots emitted 329 log although no intervening logged session event; likely same-session redundant wait. This is a candidate improvement, not proof removing it is safe.
- Inspect X96P358 creation/cleanup, actual session identity, generation invalidation/reset150 and completion/error paths. Verify prior full RAW burst completed successfully and no outstanding wrappers/errors, then permit bypass ONLY with proven same warm session and valid prior successful capture. Cold session, changed lens, camera reopen, failure, timeout, session identity mismatch => retain protection. A conservative opt-in test with explicit logs is preferable to global removal. Do not use an unconditional skip or remove the fallback branch without understanding its state.
- Preserve existing 9+8, 410 AE guard, 356 OFF, native thermal 404 ON, 390 OFF on ID3, 393 pressure safeguards and processing graph. No change to shutter animation, AF, OIS, standby surface until measurements justify.
- Expected possible savings on warm shots ~0.55 s, not guaranteed; first shot should remain unchanged. Measure actual SF, first/last picks and cold-start crash incidence.

## Root test workflow and acceptance

Vivo X300 Ultra V2562, KernelSU, shell/LADB. Root is optional for app operation; diagnostic scripts only read SF/proc/properties, no tracefs modifications, setprop, policy edits, vendor writes or camera-service restarts. Keep SELinux enforcing. If su missing, confirm KernelSU grants LADB shell root; do not disable enforcing. Check:
```sh
su -c 'id; getenforce; cat /proc/uptime; getprop init.svc_debug_pid.vendor.camera-provider'
su -c 'cat /sys/kernel/tracing/uprobe_events; ls /sys/kernel/tracing/instances'
```
Use scripts from rebuild folder; save to Download. Remove old test marker overrides and restart process. 406+ no longer needs temp404_on or gfirst390_off.
```sh
rm -f /sdcard/Download/x96_stage356_on.txt /sdcard/Download/x96_gentle329_off.txt /sdcard/Download/x96_burst358_off.txt /sdcard/Download/x96_vfpause191_on.txt
am force-stop org.codeaurora.snapcam
su -c 'sh /sdcard/Download/X96_410_RenderTrace.sh'
```
READY: open Xenius, select main 35mm GR1 50MP 17 frames, take first shot about 12 s into trace. Keep camera open, wait for JPEG and processing completion; take second shot same session in trace window, stable scene. For exposure guard separately swing darker-to-brighter and press once while settling. Repeat cold starts and warm shots separately, fixed scene/lighting/subject; at least 5 per condition initially, then compare distributions, not isolated best cases. Repeat GR3 and other lenses for regression, especially because scheduler is shared. Keep original RAW correction count and Sabre draw count; verify output dimensions and visual integrity, no provider restart or tombstone. Capture actual next shutter acceptance (not just EXIF or wrapper release). If crash, stop testing, collect x96.txt, tombstone, KMD/OfflineLog and provider PID; follow prior root crash handoff. Never delete existing diagnostic evidence. Upload x96.txt and x96render410_PID.txt. Read-only trace exits automatically; no firmware changes. 407 memory script in earlier test returned status 1 / too short a log; do not infer its missing data.

Future work after 411: profile actual UI shutter/overlay and preview render path vs independent camera request scheduling, and next-shot readiness / wrapper ownership. Avoid speculative cosmetic fixes that conceal a frozen preview. User prioritized real frame continuity, accurate framing, and next-photo speed over merely shortening animation.
