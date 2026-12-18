# X96 404 — native AF metadata correction validated on device
18 December 2026, Vivo X300 Ultra V2562, Android 17. Baseline: commit 2ca899ac4647eaa4af1f43055e9c31068922488a; unsigned APK SHA256 67f8f15adcefa854947171c62dc025bc931351573ada70fda81a7397eae00e4e. No new build here.

## Status and user observation
404 was installed and run with the opt-in temperature marker enabled and Smart AF OFF. After the second test (60-second trace window, ~57 seconds of camera activity), user confirmed: "No, it was perfect" in response to whether dramatic focus spikes occurred. This is the best tested AF candidate to date, not proof of a universal cure. Keep the installed 404 and marker enabled; do not change capture code, GPU, GR1/GR3, Bento, FullRes, or AF hold logic. Root is used for tracing only, not by 404's thermal read or metadata submission.

## Test 1: transport into native HAL — x96import_1455.txt
- App log build marker confirms 404. At timestamp 1797578069234 ms, app logged tz_shell Celsius=29 and builder.set succeeded. Later measured 30 and builder.set succeeded at 1797578114455 ms.
- 2674/2674 trace records retained. 6 framework_entry, 3 copy_inline, 0 copy_region; tag 0x811f003f, value 29, count1 / bytes4 respectively.
- 667 af_lookup and 667 af_value events, every pointer nonnull, every AF value 29. Zero af_missing.
- First inline copy at boot time 38482.354056; first valid lookup at 38482.398981 (44.925 ms after first inline copy; timing association, not pointer-identity proof).
- Previous 403 trace x96import_28468.txt: 0 framework entries, 0 native copies; 672/672 null lookups. 404 fixes this specific metadata transport defect on tested device.
- App source access is confirmed in practice: 404 reads thermal_zone95/type=tz_shell, temp in millidegrees and divides by 1000. No root or privileged API used by app. Active stock strategy sensor selection still unknown; no need to assume they are always identical.

## Test 2: native AF computation — x96temp_7690.txt
- 10268/10268 records retained.
- Main AF context 0xb400007759820b70 (session-local address, not fixed); second context had initialization only.
- 1712 param41 events all value29, 1712 set_temp events all new29, 1712 calc_input all temp29, base34, gap3, enabled1, ratio_bits=0xc0c00000 (-6.0f).
- All 1712 temp_write stores value -12 in ctx+0x7dfbc. All 1709 gate events use comp=-12. All 1709 limits events outside=0, hi4000, lo-2550; no reject events. Sag -9..9 gives calculated effective upper 3979..3997 (4000 - sag + comp).
- First gate boot 38699.742920, last 38756.705231: 56.962311 s. App log shows Celsius29/builder.set succeeded at 1797578286458 and 1797578349928 ms (the latter after the traced window).
- Timestamp-overlapped app log: 1708 AF_FRAME records; all mode4; AF state2 (passive focused) 1705, state0 3. Lens moving 1076 records, stationary 632. Full focus-distance range 0.0006710193..4.851733 D (startup included), median 0.24826232 D. After first 5 seconds no sample above 0.56638837 D. Therefore not a frozen lens, nor proof of absolutely invariant lens position; user observed no visible dramatic excursions. No Smart AF enable/hold/restore lines in uploaded log.
- Prior 403 x96temp_28325: 1626 calculations, all temp0, -186; 671/1623 rejects (41.34%). 404's 0/1709 is a strong improvement in this specific sample but scenes not strictly matched. x96tag_10594 showed lower 403 rejection (149/1704, 8.74%) in another scene; temperature correction alone cannot be assumed to explain every hunting condition.

| Metric | Xenius 403 | Xenius 404 |
|---|---:|---:|
| valid HAL metadata reads | 0/672 | 667/667 |
| AF temperature in native computation | 0°C | 29°C |
| AF temp compensation | -186 | -12 |
| outside-target PDAF rejections | 671/1623 (41.34%) | 0/1709 (0%) |
| visible hunting in 404 test | — | user reported perfect |

## Native root cause versus open questions
Verified chain: absent Camera2 vendor tag vivo.parameter.temperature (Integer) -> native null pointer at camera.qcom.core.so 0x1445180 -> explicit zero 0x14452e8 -> Vivo AF interface type16/tag41 -> AF9.7 ctx+0x3e84 -> compensation helper 0xb1000 -> store 0x9c87c -> sag/gate read 0x79764. At T<31, comp=6*(T-31). Stock values 29/30 yield -12/-6; missing 0 yields -186. 404 feeds actual temperature and all measured native stages now behave as predicted. Hypothesis supported: bad compensation can constrain target range and induce hunting; the 404 visual report is promising but additional matched A/B samples are required to establish causal contribution and durability across scenes, temperature, sensor modes, and orientations. Do not claim all AF problems solved or the independent cold-start provider abort repaired.

## Operational test and next build decision
Keep current 404, do not rebuild merely for documentation. For baseline test, remove marker and force-stop; for corrected trial, restore marker and force-stop:
```sh
rm -f /sdcard/Download/x96_temp404_on.txt && am force-stop org.codeaurora.snapcam
touch /sdcard/Download/x96_temp404_on.txt && am force-stop org.codeaurora.snapcam
```
Run the commands separately for the respective A/B sessions. Smart AF OFF and identical stationary centered 35mm camera scene; 30–60s each, compare bright blue sky and distant lights at landscape normal/reversed and portrait. Record excursions, native temperature, correction, limits/rejects, AF state and actual user experience. Repeat at different real thermal values. Existing X96_AF97_Temperature.sh / X96_AF97_MetadataImport.sh are the read-only trace scripts (the latter prompt says stock but can trace Xenius). Maintain SELinux enforcing. No permanent vendor changes.

If repeated controlled tests remain stable, propose 405 enabling correction by default with explicit opt-out; keep all other behavior unchanged. Approval needed for new APK. Consider portable type-based thermal-zone discovery (zone95 may change across devices/firmware), validation of actual selected source in stock, explicit handling of stale value on reused builder, actual refresh cadence (currently re-read only on next existing builder invocation after 20s, not timer), app access failures and unsupported tag. Do not substitute battery, fake 34°C, relax AF rejection, or modify HAL. Preserve 404 APK/source as known successful diagnostic.

## Private evidence inventory
Raw files remain in user's Library; no upload of proprietary binaries or raw logs to public repository.
- x96import_1455.txt, SHA256 f8a1e7509cbf415e4b1d53ce719a088d59f5e9a0dc0f90fc8a4c8bf227872464.
- x96temp_7690.txt, SHA256 4632ab56490f2e1ca3b83b31d85b291f1a48fcb0f008119dc8beef90bafde6e3.
- x96(20261218-071542).txt.
- x96(20261218-071929).txt, SHA256 70a76303f767f0f5a10176a1dd61d5a8715b6d5ea57dc13f6e1f4e7ffb2b5130.
- 404 APK and source patch in Library. Full prior binary disassembly, cold-start KMD research, experimental history and rebuild instructions in docs/X96_404_HANDOFF.md and research/X96_404/.
