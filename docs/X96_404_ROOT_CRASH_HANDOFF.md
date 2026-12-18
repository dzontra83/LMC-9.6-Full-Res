# X96 404 — root-assisted cold-start crash handoff (18 Dec 2026)

> **Superseded in part (18 Dec, later):** read [X96_405_HANDOFF.md](X96_405_HANDOFF.md) first. It confirms the class-B chain, catches a new class-A crash, retracts the cold-start reading of `Process uptime: 0s`, archives the failed 405 build, and describes the running GCam-first A/B test.

## Start here
Device Vivo X300 Ultra V2562, global firmware PD2547BF_EX_A_17.1.7.7.W20.V000L1, Android 17, ARM64, kernel 6.12.58-android16-6-ga0924fec0959-ab16880834-4k. Temporary KernelSU root via LADB. Keep SELinux enforcing. App org.codeaurora.snapcam. Current installed experiment 404 with temperature marker enabled, Smart AF off in AF validation. No new APK or firmware changes in this cold-start investigation.

Read [404 handoff](X96_404_HANDOFF.md), [runtime AF validation](X96_404_RUNTIME_VALIDATED.md), [403 cold-start analysis](../research/X96_404/X96_403_cold_start.md), [403 handoff](X96_403_HANDOFF.md). Prior commits 2343c7a3bfd999fc876b5b236cfc6388d87d4bf0, 2ca899ac4647eaa4af1f43055e9c31068922488a, bc91f3540df6b3aef6a9c3b25f34c58de6ca2708. Source and scripts already in repo. Unsigned APKs and vendor binaries are private evidence, not committed.

**Separate AF and capture issues.** 404 experimentally supplies actual shell temperature through vendor key vivo.parameter.temperature (Integer), tag 0x811f003f. Root traces verified transport (667/667 valid reads), AF calculation 29°C -> -12 vs missing 0°C -> -186, and 0/1709 rejection events vs 671/1623 in one 403 scene. User reported no AF spikes in the tested 404 session. Not universal proof. Don't change 404 temperature handling, GPU priority, GR1/GR3, FullRes stream configuration, or Bento (GR3 only). The capture crash below occurred with temperature correction active; these are separate investigations.

## Verified crash classes
### A. Explicit RDI mapping abort (17 Dec 19:04 and 23:10)
19:04 GR3 Bento on, VCF req79, tombstone27; 23:10 GR1 Bento off, VCF req52, tombstone29. Both signal SIGABRT, libvcf_session.so +0x191978 (buildOLInfo), same binary build ID 2cc38b556205711773c822a3952418ae, printed flushState=0. The instruction path calls createRdiMap at 0x190e54, retains result w22, tests zero then 1 at 0x190e90; other return reaches fatal abort. Exact upstream return absent from both tombstones; x22 in abort register dump is overwritten and is NOT the return code. Possible missing RDI node or error propagated from past/next buffer retrieval. CHI recovery threads were active at crash time; causal direction unresolved.

23:10 timeline: app sent 17-frame plan (6+11) at 23:10:38.361; KMD directory 38.753, file 39.137009; offline native abort stack timestamp 39.681847852; tombstone 39.850365352; app retry 40.258, provider death detected 41.619. Retry cannot initiate this event. Bento is not necessary for the event. The 2.7K offline log only repeats native stack, does not include upstream failure.

KMD format independently decoded: 128-byte NUL-padded tag, little-endian uint64 payload length and item size, then payload. Old 19:04 active ISP request80; new 23:10 active53. Both +1 versus VCF failed request but namespace relationship NOT proven. All 12 active output fence tags match active config request and low 32 bits of addresses. 23:10 IFE_RDI_0 (resource12294), handle16973969, address68451041280, mapped span25006080, width8160 height6128 stride16320; tag suffix1. Second recovery file active1, RDI handle20906129 address68048388096, same span/geometry, suffix5. Both new files lack the earlier fence-monitor record. Do not decode suffix1/5 or -1 as success/error without evidence. 25,006,080 span equals page-rounded 4080x3064x2; linear full-height 8160x6128 stride16320 would take100,008,960. Discrepancy recurs in recovery; not proof of overrun or IOMMU fault, actual effective write geometry/packing unknown. Do not change dimensions on this evidence.

### B. New confirmed NULL StreamInfo dereference (18 Dec 08:58)
Files x96queue_21569.tar.gz, x96(20261218-080020).txt and X96_StreamInfo_crash.txt. Provider old PID3515, new22485, TID21835 equestSubmitter. Tombstone timestamp 08:58:48.011985558 +0100. Signal11 SIGSEGV, SEGV_MAPERR, read at 0x78, cause null pointer dereference. x1=0, x20=0, x22=0. The fault is in libvcf_platform_utils.so +0x97260 (BuildId de5a19efac7ffd7d5cc8dea04c65ddd8), ImageBufferBuilder::setImageInfo(StreamInfo const&)+56. Not an allocation-size failure established; null input is established.

Stack:
- 0x97260 libvcf_platform_utils.so setImageInfo
- 0x1d4ae0 libvcf_session.so ScBufferManager::allocateTempBuffer(unsigned int, shared_ptr<StreamInfo>, NodeBufferType, bool)+692
- 0x1d32e0 libvcf_session.so ScBufferManager::createIOMap(...)+5472
- 0x1a7480 libvcf_session.so SessionControllerImp::olSeqExecutor()+5700.

Verified disassembly on extracted exact BuildId binaries (both executable PT_LOAD file offset == virtual address; these offsets can be used as uprobes on this firmware only):
```asm
# platform_utils
97228  function start
9724c  mov x22, x1
97258  mov x20, x1
97260  ldr w8, [x22, #120]!   # fails at NULL+0x78
# session allocateTempBuffer entry (1d482c)
1d4860 mov x19, x2            # address of passed shared_ptr
...
1d4ad8 ldr x1, [x19]         # raw object pointer
1d4adc add x0, sp, #208
1d4ae0 bl setImageInfo
# createIOMap caller
1d32a4 bl <request-id helper>
1d32a8 ldr x8, [x22, #32]    # second word of shared_ptr
1d32ac ldur q0, [x22, #24]   # 16-byte shared_ptr copy
1d32b0 mov w20, w0
1d32b4 str q0, [sp, #352]
1d32b8 cbz x8, ...
...
1d32c8 ldr w3, [x22]
1d32d0 add x2, sp, #352
1d32d4 mov x0, x27
1d32d8 mov w1, w20
1d32dc mov w4, wzr
1d32e0 bl allocateTempBuffer
```
Conclusion: caller copies shared pointer from entry+24/+32 and passes it to allocateTempBuffer, which extracts a NULL object pointer and passes it by reference to setImageInfo without a guard on this path. Need determine whether descriptor absent at IO-map entry creation, later cleared, or graph/session configuration mismatch. Do NOT claim a race or same underlying cause as class A until proven. Do not patch vendor libraries.

Capture settings: 404 real temp30 and builder.set succeeded (08:58:44.151), GR1 merge1 Sabre, Bento off, ID3 main, standard ZSL 50MP, Smart AF observed portrait, shutter actual preview60ms ISO4551, requested RAW 100ms ISO1600, avail3439MB. Click46.970; 2 GCam stills tags2/3 and repeat tag4 at 47.140–145; RAW plan17 (6+11); GCam-first arms at47.125; burst invoker returns47.187. No full RAW50 image logged before crash. Native crash timestamp48.012 (~825ms after send). Camera service provider death48.558; app detected49.573; stale retry failed53.275 (closed session), recovery/reopen55.592. GCam no-match, base index -1 and invalid AddPayloadFrame/EndPayloadFrames errors are later consequences, not initiating failure.

Native trace retained 20/20 events, no registration errors, SELinux enforcing before/after. At trace boot41140.574739 map_begin, demand past0 future1, wait217.618ms; next_check rt54 buf1 meta1, next_ret=0 mapped_id53 map_ret=0. Second demand at41140.792512, wait199.079ms; rt56 buf1 meta1, next_ret=0 mapped_id55 map_ret=0. Then next_check rt58,60,62,64 each buf1/meta1 through41141.388224. No map_error, abort_id, no_node, queue_error, or failed probe hits. Therefore the two observed RDI calls succeeded; cannot infer all stages succeeded. Thread activity is concurrent; boot/wall timestamps are different clocks (approx anchor from app tNs=41140.078522 at08:58:47.145); do not claim both RDI calls precede exact fault timestamp. Provider teardown sync errors were logged around wall08:58:48.560, after tombstone time, not proof of initiating kernel error. Dmesg leading monotonic timestamp differs from boot because of suspend; use embedded hardware boot timestamps/explicit wall anchors, not direct subtraction.

## Root workflow for another AI client
One controlled test at a time. User manually pastes commands into LADB, uploads resulting files. No need for PC ADB. Avoid asking to re-extract existing private evidence unless inaccessible. No permanent changes, no remount, no setenforce, no disabling verified boot, no vendor writes or process injection. A uprobe temporarily instruments userspace instructions through kernel tracefs; observational only, can perturb timing. Record SELinux, firmware, library hashes and provider PID before/after. Only enable custom group in private trace instance, always remove events and instance via trap; don't clear global trace or other investigators' instances. Don't blindly kill camera provider. No continuous high-frequency collection without bounded timeout.

Check root and tracefs:
```sh
su -c 'id; getenforce; uname -r; ls -l /sys/kernel/tracing/uprobe_events; ls /sys/kernel/tracing/instances; getprop init.svc_debug_pid.vendor.camera-provider'
```
Expected uid0 context u:r:ksu:s0 and Enforcing. If su unavailable after reboot, user can restore their own temporary root; don't try bypasses. Native provider libraries listed with /proc/PID/maps (stock and Xenius may use same process). Dynamic probes accepted on this kernel: p:group/event /vendor/...so:0xFILEOFFSET arg=%x0:u64; userspace scalar dereference syntax +uOFFSET(%xN):u32 or :x64. Read tracefs error_log for failed registration, check actual event format and return codes; a zero-entry trace does not establish function unused. ARM64 registers x0-x7 args, LR x30, indirect large-return storage often x8. At internal instruction probes, register lifetimes determined from disassembly; not assume function-entry ABI. Prefer file offset from executable PT_LOAD, confirm exact matching hashes/build IDs. Existing scripts use per-CPU buffers, boot clock, bounded sleep, cleanup traps, record errors and metadata. Do not disable SELinux if a probe fails.

**Existing reusable tests** in [research/X96_404](../research/X96_404/):
- [X96_Queue403.sh](../research/X96_404/X96_Queue403.sh): 60s, RDI map call/return, queue wait/wake, result checks, failure branches, kernel snapshots and camera log. Tested on device; same binaries on 404. Save script in Download, run `su -c 'sh /sdcard/Download/X96_Queue403.sh'` then open app/take one shot at READY, wait 60s and upload generated x96queue_*.tar.gz and x96.txt. Never mistake a normal shot for a fixed bug. Compare PID, exact traces, app logs.
- X96_RDI403.sh earlier minimal variant. Native AF scripts X96_AF97_Temperature.sh, X96_AF97_MetadataImport.sh etc. already validated; read 404 docs for their meaning.
- Before next tests, keep same 404 settings. Capture cold session first shot vs warmed session. Record actual merge, Bento, exposure, raw frame count, first RAW latency, provider death, session generation, physical camera, app/user observation. Don't vary multiple factors in a single experiment.
- Read fresh tombstone listing `su -c 'ls -lt /data/tombstones | head -8'`. For specific PID/TID use `su -c 'head -n 25 /data/tombstones/tombstone_NN'` to verify header before copying via cat to Download. Collect matching CamX OfflineLog_CrashLog_* and KMD dirs only; keep private. Full logcat sometimes rotated before capture; native stack and dmesg cannot be assumed to include initiating event.

## Suggested next test: identify StreamInfo origin (not yet run)
Use new targeted probes with existing Queue script's isolated-instance/cleanup/hash-check scaffold, or a separate trace instance. Static offsets verified above; runtime probe registration not tested. Capture scalar pointers only, do NOT dereference NULL object at +120. At pre-call, capture:
| library | offset | fields (tracefs syntax) |
|---|---|---|
| session | 0x1d32a8 | entry=%x22:x64 stream=+u24(%x22):x64 ctrl=+u32(%x22):x64 node=+u0(%x22):u32 req=%x0:u32 |
| session | 0x1d32e0 | req=%x1:u32 node=%x3:u32 ref=%x2:x64 stream=+u0(%x2):x64 ctrl=+u8(%x2):x64 mgr=%x0:x64 |
| session | 0x1d482c | req=%x1:u32 node=%x3:u32 ref=%x2:x64 stream=+u0(%x2):x64 ctrl=+u8(%x2):x64 |
| session | 0x1d4ae0 | stream=%x1:x64 ref=%x19:x64 |
| platform_utils | 0x97228 | builder=%x0:x64 stream=%x1:x64 |
At 0x1d32a8 x0 is helper return, identified by use in w20; semantics request ID should be cross-checked. Label node reflects first word passed as NodeBufferType, not a decoded enum. Trace all successful calls too, correlate threads and manager/entry/pointer. If pointer zero at 1d32a8, trace writers/constructors of entry+24; if nonzero there but zero later, examine pointer lifetime and concurrent changes with timestamps. A new failure may instead be class A, retain original queue probes for comparison. Consider static reverse search of stores to the descriptor pair using alias tracking and enclosing function boundaries, not naive grep for immediate 24. Also locate graph/session stream selection in configureStreams/createIOMap. No need to guess a missing vendor tag until actual affected node and writer are identified.

Exact firmware binary hashes:
- libvcf_session.so SHA256 10414f78418dc6200d48336bf44a53a701af34430645b755fa654894ab20be24
- libvcf_core_utils.so SHA256 26e4c049e9c8c8e3e18722e5d927aebe869dc10ac1d8e3010a0d902c397a3c77
- libvcf_platform_utils.so SHA256 4941755a760f223d3f149ed4998b86578149db25c5e1c8f1a3abbd0575144b06

## Fix direction (not implemented)
A single app-side experiment after identifying causal trigger: first-shot GCam-first sequencing based on actual matched capture result/image instead of blind fixed delay/initial burst concurrency, or ensure relevant stream descriptor exists before offline transition, depending on proven origin. Existing earlier proposed 1+5+11 gated RAW plan preserves total17 and existing 60ms ordering; it tests queue depth, cannot guarantee it fixes NULL StreamInfo. Avoid treating delay as confirmed cure. Separate recovery guard: invalidate pending work on session death, prevent blind stale replay and invalid HDR payload completion. This limits secondary failures, not native initiating fault. No new build until user approves. Don't alter AF temp, GR/Bento/GPU/FullRes, or firmware.

## Private file inventory for transferring to another client
Public repo contains only analysis/source/scripts, not raw device logs or proprietary vendor binaries. Retrieve from user's ChatGPT Library or phone and upload privately to subsequent client:
- X96_StreamInfo_crash.txt SHA256 4607bbee9ea18777e64af4f4e5559a607984fbfec267f795e720222403480d77
- x96queue_21569.tar.gz SHA256 ba262b54d176ae6e7be511ac118f34be9ebebc12c2fa7fcdbb411a3b908a9453
- x96(20261218-080020).txt SHA256 70a1884bebe7a6716a76634dff3cbdee5f28d59ef9fd61a9866ab153f70b23df
- X300U_GR1_2310_crash.tar.gz (original and duplicate upload; matching contents checked)
- x96 with crash.txt (23:10 app logs)
- cold_tombstone_27.txt, cold_kmd_dumps.tar.gz, cold_camx_crash.txt, cold_driver_log.txt, cold_kernel_full.txt
- X300U_camera_research_01.tar.gz, X300U_camera_research_02.tar.gz (contains session and platform_utils), vivo_af_provider.tar.gz, vivo_af_research.tar.gz, X300U_camera_core.tar.gz, X300U_AF_metadata.tar.gz; reuse AF files listed in 404 handoff.
- XENIUS_X96_404_UNSIGNED.apk and XENIUS_X96_404_SOURCE_PATCH.zip retained privately; GitHub has rebuild sources.
- Earlier x96queue_*.tar.gz successful comparators (3701, 12806, 18487, 22285, 23187, 27007), x96rdi_12029.tar.gz. Check actual app profile and settings in each before comparison.
For local disassembly use readelf -n/-l/-Ws, aarch64 llvm-objdump or Capstone; match build IDs and executable segment offsets. If unavailable, LLVM C disassembler with ARM64 target can decode raw instruction bytes; verify branch PC-relative target calculation. Actual source is stripped vendor ELF, symbol names may remain in dynsym. Do not claim a verified runtime result from disassembly alone.

Resume prompt: Read this handoff and 404 docs. Continue class B StreamInfo provenance, then compare to class A. One root-assisted read-only test at a time, exact LADB commands and explain what will be proved. No APK/firmware modification, SELinux enforcing. User already captured class B; don't ask to repeat before exhausting existing evidence. Report verified observations separately from hypotheses.
