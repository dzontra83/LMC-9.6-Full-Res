# Xenius X96 404 — native AF temperature diagnostic and root investigation handoff
**18 December 2026 | Vivo X300 Ultra V2562 | Snapdragon | Android 17 | temporary KernelSU | SELinux enforcing**

## Latest status — runtime validation passed

**404 is the current successful diagnostic baseline.** See [X96_404_RUNTIME_VALIDATED.md](X96_404_RUNTIME_VALIDATED.md) for the 18 Dec device validation and user report. 667/667 native metadata reads valid at 29°C; 1712/1712 AF calculations at -12; 0/1709 PDAF target rejections; user reported no visible AF spikes. Root only required for traces, not 404 app. The result validates the metadata repair; broader hunting causality needs repeated matched testing. No new APK, firmware, or capture changes. Earlier sections below retain the original investigation and test procedures; statements about pre-device-validation status are historical, superseded by the linked runtime report.

## Executive result (pre-validation context)
Build 403's continuous AF hunting is associated with a **verified missing Camera2 vendor temperature value**, not simply a different tuning library. In the Vivo AF9.7 path examined, the missing value becomes 0°C, which produces a signed thermal position correction of -186. Stock sends realistic integer Celsius values and uses a much smaller correction. The resulting difference in AF target limits is verified. Whether it causes all observed hunting, or even a significant fraction, is still unproven. 404 tests this one difference; it is not a release fix.

## Build and immutables
- Baseline unsigned 403 APK SHA256: 2d09654be12335068ef6c9dfd0b1a91dd7e3181da034453e8f41e67355b22cd2
- Baseline classes5.dex SHA256: 315d15507805adbf08b15505414c8535dc5e83771b2418a8b3b2f0fb3a5e2890
- 404 unsigned APK SHA256: 67f8f15adcefa854947171c62dc025bc931351573ada70fda81a7397eae00e4e
- 404 classes5.dex SHA256: 7b658bbe1b7acc17089defb522524585aea6a97f79bd0a8ed433abd9a1ad71b9
- Reproduce from patch root: `python3 rebuild/X96_404/build404.py XENIUS_X96_403_UNSIGNED.apk XENIUS_X96_404_UNSIGNED.apk --listing changed404.txt`
- Source of truth is the saved 403 APK, not a reconstruction from the previously lagging GitHub commit 2343c7a3bfd999fc876b5b236cfc6388d87d4bf0.
- **Only classes5.dex differs**: 2565 APK entries checked for same order, exact uncompressed entry bytes except classes5, CRC and uncompressed native 16K alignment. Every pre-existing method disassembly compared after ID/string relocation; only LX96V.ov changes (plus one existing build marker string). One private-free public static helper LX96V.ztemp404(Object,Object)V added. DEX type/field/proto checks, layout, outs, register type-flow, and LX96V ref checks pass; existing 403 Smart AF simulated hold/release/cadence test passes. These are host approximations, not ART verification on the device. APK unsigned; sign with user's existing signing workflow. No install or live 404 test has been performed.
- No changes to GR1/GR3, Bento, GPU, merge, capture scheduling, FullRes keys, stream geometry, 50/200MP capture pipeline, AF modes/regions or hold logic. No firmware edits, properties, privileged APIs, SELinux changes, or root requirement in the app.

## 404 implementation
- Opt-in only: Download/x96_temp404_on.txt, then force-stop and reopen. Smart AF OFF for isolation. Existing marker cache is process-local.
- X96CAM must equal "3" (tested main camera path). In the existing preview builder method LX96V.ov, insert a call to helper before original code. Original callers include LX96V.pv at old PC1798 and LX96V.ri at old PC29. It never schedules a new request or changes burst builders.
- Read /sys/class/thermal/thermal_zone95/type and require exact tz_shell. Read temp and divide integer millidegrees by 1000, truncating just as stock FtDeviceInfo does. Diagnostic rejects <=0 or >100 Celsius. No battery or arbitrary fixed temperature fallback. This node index is specific to this tested phone/firmware and is checked before use.
- Cache a successful integer in process memory for 20 seconds using elapsedRealtime. Refresh only on the next existing preview-builder invocation; no independent repeating request timer. On refresh failure, no fresh value is set; an already-tagged reused builder is not explicitly cleared. Fresh builders get no value on failure. No attempt to change thermal policy.
- Construct CaptureRequest.Key<Integer>("vivo.parameter.temperature",Integer.class), set on existing builder. Log X96_404 tz_shell Celsius=N and X96_404 temperature builder.set succeeded at refresh; invalid source/value or exceptions log and return to original ov. Successful builder.set does NOT prove HAL import. If kernel permission denies access, do not change SELinux or use privilege bypass. Exact app permission is unverified.
- The chosen source is shell temperature, not proven to be the active stock strategy temperature_type. Board alternative quiet_therm is known; compare simultaneous stock and 404 native integer values before shipping. No claim that 404 is a full equivalent of stock broadcast refresh.

## Verified native chain (file offsets for exact extracted binaries)
See research/X96_404/ for detailed individual reports and trace scripts.
1. Stock request key in DEX: classes4 Lll/b;-><clinit> field y8 (Integer). classes3 Ld9/k;->s() code units125–135 initializes PreviewParam; Lc9/i;->o() units164–174 submits update. classes5 TemperatureUtil Lcom/strategy/v0; B() selects positive debug override or cached temperature; T() reads board if temperature_type==2, otherwise shell. Lcom/strategy/b0; b0 handles temperature/hull/board extras and refresh event.
2. app framework metadata integer tag 0x811f003f; input mask 0x08000000 => 0x891f003f. libcamxmetadata.so GetInput caller 0x3ab64 and native inline copy 0x5ec34. Stock imported value 29 then AF read 29 25.523 ms later; pointer identity not proven (intermediate copy).
3. camera.qcom.core.so GetAFVendorTagData name resolution 0x1438944, pool mask OR 0x1438a80, internal read 0x1438af0. Lookup at 0x144517c, branch on null 0x1445180; null fallback explicit mov w21,wzr at 0x14452e8. Valid path 0x1445184 ldr w21,[x0]; 0x14451fc payload, 0x144521c type16.
4. Vivo AF interface dispatcher 0x14260, type16 branch 0x1437c, payload read 0x1439c, tag41 output 0x143a0, data 0x143a8, common BLR 0x14b74. Unscaled integer.
5. com.vivo.stats.af_9.7.so context +0x3e84 initialized -1000 (0x44a30/0x44a58), tag41 setter 0x45df4/0x45e14. af_process_frame calls compensation at 0x9c878; 0x9c87c stores w0 at ctx+0x7dfbc. Static scan found direct store plus aliases in child link paths 0x44678 and 0xa10a0; cannot exclude indirect writes.
6. af_util_get_temperature_compensation implementation 0xb1000, tuned enable at tuning+0x15fc; base34/gap3/ratio -6.0 in active measured path. T<31 => 6*(T-31), 31–37 => 0, T>37 => 6*(T-37). Out-of-range [-100,100] and sentinel -1000 return zero; missing value 0 is *not* sentinel. No extrapolation into physical actuator units.
7. Lens sag output call 0x79754; signed temp correction load 0x79758–0x79760; subtract 0x79764; upper allowable target check 0x79778–0x79788. Measured upper 4000; effective Xenius 3812–3823 versus stock 3987–3995 in earlier paired traces.
8. Existing tuning libraries mapped and called by both apps (standard 1/1, thirdparty 3/4, engineer 0/0 stock/Xenius). Loaded library and entry counts alone cannot establish final selected object. Standard IMX09E profile at file offset 0xc000 has upper4000, lower-2550, defocus max4095, compensation enabled; thirdparty/engineer object at 0xc000 disabled. Runtime active compensation parameters match standard constants, not proof of full profile identity.

## Runtime evidence
| Trace | Observations |
|---|---|
| x96limit_32453.txt (Xenius) vs x96limit_4760.txt (stock) | 945 vs 951 gates; -186 in all Xenius; -12 (260) and -6 (691) stock. Rejections 382/945=40.42% vs 50/951=5.26%. |
| x96temp_28325.txt | 1626 AF tag41 inputs 0, 1626 calculations -186; 671/1623 rejections (41.34%). Main thermal node raw 32->36. |
| x96source_32063.txt (stock) | dominant context 1577 temp inputs 30–32; 918 corrections -6, 659 zero; 8/1574 rejections (0.508%). |
| x96tag_10594.txt (Xenius) | 1707/1707 null lookups, zero fallback and -186; 149/1704 rejects (8.74%). Lower rejection rate despite same bad temperature demonstrates other scene variables matter. |
| x96import_25965.txt (stock) | 200 framework entries, 100 inline native copies, 651 valid AF reads of 652 (one startup null); 29 or 31 C. |
| x96import_28468.txt (Xenius) | zero framework/copy events, 672/672 null AF reads. Board utility raw 296/297 vs stock 294/298 at comparable temperatures. |

This is a verified metadata defect and descriptive rejection association, not controlled proof of AF hunting causality. Blue sky, low texture, distant bright lights, orientation, motion/OIS, other AF inputs remain possible contributors.

## Thermal provenance and access
- Actual FtDeviceInfo defined in framework.jar classes4.dex SHA256 b654a7994185ebfa0c817daec320d52ded3947d5dc3d3d31c2b41116ec0ce943. getBoardTempure code 0x2f2278, getShellTempure 0x2f255c; init board 0x2f12d8, init shell 0x2f1554. Both read thermal-zone temp with FileReader and integer /1000, -1 on read failure. Board selector matches case_therm, board_therm, quiet_therm, mtktsAP, quiet-therm-adc, skin-therm, ap_ntc, board-thmzone; shell tz_shell.
- On phone both were readable without su in LADB on 18 Dec: thermal_zone66 quiet_therm 23789 (23.789°C), thermal_zone95 tz_shell 24803 (24.803°C). Root 23782 and 24803 respectively. **shell access does not prove untrusted app access.** At T=24 compensation predicts -42, vs missing -186; this is a prediction, not a measured 404 trace.
- /sys/class/cms_class/primary_board_temp and /sys/class/fuelsummary/tshell_shell inaccessible to nonroot LADB. VCF native platform board helper reads primary_board_temp /10; not shown to directly feed AF metadata. Battery 201=20.1°C not equivalent.
- Vivo PEM broadcast com.vivo.pem.temperature_has_changed explicitly targets package com.android.camera, requires com.vivo.pem.permission.BROADCAST; sender com.vivo.pem UID1000; broadcast extras stripped in dumpsys; occurrences 07:53:45.893 and 07:54:15.863 (~30s). No spoofing, permission changes or dependence on that broadcast for 404.

## First controlled run (one test at a time)
1. Sign and install 404 using same signing key as installed 403. Do not uninstall or clear app data just to install. Set Smart AF OFF, Full logging. Main 35mm ID3, same distant building/sky landscape, stationary, settings unchanged. Ensure root is only for observational tracing.
2. Enable marker and force-stop:
   ```sh
   touch /sdcard/Download/x96_temp404_on.txt && am force-stop org.codeaurora.snapcam
   ```
3. Start already saved X96_AF97_MetadataImport.sh (its prompt says stock; for this run open **404**, not stock):
   ```sh
   su -c 'sh /sdcard/Download/X96_AF97_MetadataImport.sh'
   ```
   Open camera at READY, hold preview 25s. Upload new x96import_*.txt and x96.txt. Pass gate A: app logs actual Celsius and builder.set success; gate B: framework/copy nonzero, AF value path valid (not null). If A fails, identify actual app permission or API exception. If B fails despite A, investigate metadata transport. Do not declare fix. Next run Temperature.sh for correction and rejection metrics.
4. A/B/A matched 30–60s sessions: remove marker + force-stop for control (`rm -f /sdcard/Download/x96_temp404_on.txt && am force-stop org.codeaurora.snapcam`), enable again + force-stop for B, then disable A. Record native compensation, effective limits, reject fraction, AF state, drop from infinity to near, episode count, orientation, temperature and scene. Repeat enough trials for intermittent issue, then stock comparator. Check no first-shot, GR1/GR3 or FullRes regressions before any release.
5. Cleanup of marker disables the experiment on next process restart, no reboot required. Reinstall signed 403 if needed. No firmware writes.

## Cold-start and burst track (independent)
Read research/X96_404/X96_403_cold_start.md for decoded KMD record layouts, fence caveats, native error path, scheduling comparison and candidate first-request gating. Key verified facts: provider abort (tombstone27, build ID 2cc38b556205711773c822a3952418ae), libvcf_session createRdiMap return !=0 and !=1, VCF request79, CHI recovery concurrently. Exact upstream queue error unknown. KMD active request80 span25,006,080 bytes vs register geometry 8160x6128 stride16320 (100,008,960 linear bytes). No proven overrun/IOMMU error; dmesg log rotated. GR1 past successful wrapper hold avg6900ms vs GR3 3899ms; not actual GPU timing. Bento GR3 only, user says GR1 worse. No cold-start change in 404. User observed 358 setting helped one trial; no causal proof. Queue scripts recorded 17 RDI returns in some trials; not guarantee of every capture or causal repair. Do not combine with temperature experiment.

## Earlier AF experiments and limits
AF modes 3/4, triggers, regions, disabling continuous RAW, camera IDs, orientation spoofing, vendor stream keys, custom active controller did not conclusively solve baseline. 403 Smart AF controller mechanically held 270 manual-focus frames across 10 successful holds, 0 excursions while held; 6 timeouts, 4 motion releases; one excursion to ~68cm after restore. No future workaround before correcting identified metadata path. Portrait and darker sky sometimes stable; intermittent conditions prevent inference from a single good run.

## Evidence inventory (keep proprietary binaries and full logs private)
- Library originals: vivo_af_research.tar.gz, vivo_af_provider.tar.gz, X300U_camera_research_01.tar.gz, X300U_camera_research_02.tar.gz; af396_stock.txt, af396_xenius.txt, af396_history.txt, x96_af_calls.sh; af_pointer/context/runtime/state stock/xenius traces.
- Native binaries: X300U_camera_core.tar.gz, X300U_AF_metadata.tar.gz, X300U_stock_camera_dex.tar.gz, X300U_thermal_framework.tar.gz, X300U_FtDeviceInfo.tar.gz. See individual reports for hashes, offsets and probe labels.
- Cold files: cold_kmd_dumps.tar.gz, cold_core_contents.txt, cold_tombstone_27.txt, cold_camx_crash.txt, cold_driver_log.txt, cold_driver_files.txt, cold_kernel_full.txt. Queue/RDI trace tarballs and historical GR1/GR3 logs. Sensor-gain archive X300U_sensor_gain.tar.gz is separate investigation; no numerical gain/DCG claim made here without validated output.
- Traces: x96temp_28325, x96source_32063, x96tag_10594, x96board_15742, x96writer_20456, x96caller_23459, x96import_25965/28468, x96limit_32453/4760, x96pd_18456/23095, x96stage_27531 (all .txt).
- GitHub baseline 2343c7a3bfd999fc876b5b236cfc6388d87d4bf0. This handoff includes source patches and scripts, not redistributing proprietary extracted libraries, stock DEX, raw dumps, full logs or APK publicly. Unsigned APK and standalone rebuild archive are delivered privately.
