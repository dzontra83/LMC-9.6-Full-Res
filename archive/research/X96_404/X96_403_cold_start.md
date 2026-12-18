# Xenius X96 403 · ID3 cold-start crash, 17 December 2026

## Finding

The provider deliberately aborted after a nonzero, non-1 return from ScBufferManager::createRdiMap for VCF request 79. The exact upstream condition remains unknown. Qualcomm CHI was recovering. No 50 MP frame reached the app before the crash. Searching for an initial trigger in GR1 wrapper retirement or the later retry would miss this incident.

## Event order (phone wall clock, UTC+1)

|19:04:ss.sss|Evidence|
|---|---|
|03.185 / 03.474|Open / session event. First preview result logged at 03.897.|
|06.175 / 06.176|Click and pass. The click was accepted immediately.|
|06.216–06.263|Merge 3, Bento forced, ZSL, 17 frames, 6 up front + 11 paced.|
|06.298 / 06.299|Burst armed / initial submitted message. The latter occurs when the delayed work is queued.|
|06.304 / 06.307 / 06.310|GCam intent 2 requests tags 2 and 3, then repeating tag 4. These are request logs, not completion acknowledgements.|
|06.359|Order$1 logs after the reflective captureBurst invocation returned.|
|06.477|Last AF result from older preview tag 1.|
|06.602 / 06.843|First dump directory label / filename timestamp, not exact failure times.|
|06.728–06.799|ISP CDM_DONE, two SOFs and an EOF. CRM includes SEND_REQ for IMX09E 81, IFE2 81 and IMX09E 82.|
|07.408 / 07.578|CamX crash stack log / tombstone timestamp for the same PID, TID and abort site. These are separate records of one crash.|
|07.944|Second KMD filename, TID 7037. Tombstone shows this thread inside CHI RecoveryThread → TriggerRecovery → TeardownOverrideUsecase → DestroyObject.|
|08.259 / 09.636|App replay / observed driver death. Replay is 681 ms after the tombstone timestamp.|
|10.253 / 12.303 / 12.762–766|No match / stall reset / failed Camera2 frames 86–91. No proven correspondence to KMD or VCF IDs.|
|15.396|App reports driver back and reopens.|

The saved cold_driver_log begins at 19:04:25.977. It cannot identify the first kernel error. The earlier PID 7063 dump and later recovery dump are not independent trials.

## Native decision

Tombstone 27 and vendor/lib64/libvcf_session.so in X300U_camera_research_02.tar.gz share ELF build ID 2cc38b556205711773c822a3952418ae. ARM64 virtual addresses below are relative to the ELF. PLT names were resolved from .rela.plt using the 24-byte entries.

- olProcessExecutor → dealOLRequests → buildOLInfo (0x1909b8).
- 0x190e54 calls createRdiMap, 0x190e5c preserves its result in w22. 0x190e74 branches to 0x191040 for zero. 0x190e80 reads flushState from [x21+0xbc] under a shared lock. 0x190e90 compares the return with 1. At 0x190e94 a different value branches to 0x191810.
- 0x19194c loads the builder, 0x191950 obtains its request ID, 0x19196c formats the message, 0x191974 sets the abort message and 0x191978 calls abort. The alternative createInputMap at 0x190ca0 reaches a different abort PC, 0x191900. The message alone cannot separate these. flushState 0 is printed and is not the branch predicate.
- createRdiMap (0x1e4838) can return 4 for a missing RDI input node (0x1e5288, 0x1e52e8). It also propagates errors from getPastAndNextBuffers (0x1e54c4), getPastBuffers (0x1e5600), or getNextBuffers (0x1e5768) through w20 → w26 at 0x1e56f4 and w0 at 0x1e7484. The tombstone cannot recover the exact return. The abort path reuses x22 at 0x19183c. The libc register snapshot is not a queue error code. The queue methods are imported.
- This identifies the fatal consumer of the error. It cannot decide whether the RDI queue failed before or because of CHI recovery.

## KMD decoding

The two files are 324972 and 311396 bytes. The records used here have a 128-byte NUL-padded tag, little-endian uint64 byte count and item size, then payload. Offsets refer to the start of each tag. Checked the low 32 bits of each active output address against all 24 text tags and the active request number against their 8-byte payloads.

First file, 0x4c7f4 / 0x4c88c / 0x4c924 give pending 82, applied 81, active 80. Second file, 0x495d4 / 0x49664 / 0x496f4 give empty, empty, active 1. Old RUP and BUFDONE ring entries have incompatible epochs and request numbers. No fresh BUFDONE for 80 is visible. This is a snapshot during transition, not proof of a missed deadline.

First monitor at 0x4c1b4 contains 50 little-endian uint64 values. Header 81, 6 precedes twelve groups of resource ID, field, address divided by 256, and zero. All twelve resource IDs line up with the active config's output order. The 6 is not a count of these groups. Its meaning is unverified. The RDI monitor address matches the last VFE RDI word and memory record 157 after scaling. The active address instead matches the other VFE address and memory record 145. The decimal string component in each active tag is the low address word. Neither the final tag number nor monitor field 8/9 is decoded as a success/error flag. CAF alone has 9. No evidence identifies a CAF fault.

**Size discrepancy.** At 0x4d174 the active RDI config gives handle 16908433 and address 68383932416. MEM_MGR_BUF.145 at 0xb070 matches both. End minus base is 68408938496 − 68383932416 = 25006080. VFE_BUS_CLIENT.RDI_0.2 at 0x4ec94 repeats 8160 × 6128 and stride 16320. That would take 100008960 bytes for a linear full-height write. The mapped span matches 4080 × 3064 × 2 rounded to 4096 bytes. Monitor 81 points to another 25006080-byte span. Recovery request 1 repeats the discrepancy. The app's padded 8192 × 6144 stream is a separate layer. This comparison alone cannot establish an overrun, packing, active write height, a wrong app buffer, or an IOMMU fault. Verify effective format, plane mapping and kernel fault address before changing dimensions.

### KMDSessionDumpData_20261217_190406_842744.bin

|Output|Resource|Active handle|Active address|Tag suffix|Monitor field|Monitor address ×256|
|---|---:|---:|---:|---:|---:|---:|
| IFE_RDI_0 | 12294 | 16908433 | 68383932416 | 1 | 8 | 66907537408 |
| IFE_STATS_AWB_BG | 12302 | 19267730 | 68382883840 | -1 | 8 | 66906488832 |
| IFE_AWB_BFW | 12315 | 19333267 | 66839367680 | -1 | 8 | 66906484736 |
| IFE_STATS_AEC_BE | 12316 | 19398804 | 68381835264 | -1 | 8 | 66905440256 |
| IFE_STATS_AEC_BHIST | 12330 | 19595413 | 68173684736 | -1 | 8 | 67677044736 |
| IFE_STATS_BAYER_RS | 12322 | 19660950 | 68637425664 | -1 | 8 | 67812950016 |
| IFE_STATS_AF_BHIST | 12329 | 19726487 | 68173676544 | -1 | 8 | 67542835200 |
| IFE_STATS_CAF | 12321 | 19923096 | 68379344896 | -1 | 9 | 66905309184 |
| IFE_STATS_ALSC | 12324 | 19988633 | 68378689536 | -1 | 8 | 66904391680 |
| IFE_STATS_TL_BG | 12300 | 20054170 | 68377640960 | -1 | 8 | 66903343104 |
| IFE_STATS_TMC_BHIST | 12328 | 20119707 | 68650188800 | -1 | 8 | 68155326464 |
| IFE_FD | 12292 | 20316316 | 68376592384 | -1 | 8 | 66902818816 |

Active request 80, handle 16908433, base 68383932416, span 25006080, geometry 8160 × 6128, stride 16320.

### KMDSessionDumpData_20261217_190407_944213.bin

|Output|Resource|Active handle|Active address|Tag suffix|Monitor field|Monitor address ×256|
|---|---:|---:|---:|---:|---:|---:|
| IFE_RDI_0 | 12294 | 20971665 | 66605547520 | 5 | — | — |
| IFE_STATS_AWB_BG | 12302 | 10223762 | 66604498944 | -1 | — | — |
| IFE_AWB_BFW | 12315 | 18546835 | 66604494848 | -1 | — | — |
| IFE_STATS_AEC_BE | 12316 | 18612372 | 66603450368 | -1 | — | — |
| IFE_STATS_AEC_BHIST | 12330 | 18677909 | 66603442176 | -1 | — | — |
| IFE_STATS_BAYER_RS | 12322 | 18743446 | 68373086208 | -1 | — | — |
| IFE_STATS_AF_BHIST | 12329 | 18808983 | 66603433984 | -1 | — | — |
| IFE_STATS_CAF | 12321 | 18874520 | 68377378816 | -1 | — | — |
| IFE_STATS_ALSC | 12324 | 18940057 | 66602401792 | -1 | — | — |
| IFE_STATS_TL_BG | 12300 | 19005594 | 66601353216 | -1 | — | — |
| IFE_STATS_TMC_BHIST | 12328 | 19071131 | 66601345024 | -1 | — | — |
| IFE_FD | 12292 | 19136668 | 66600828928 | -1 | — | — |

Active request 1, handle 20971665, base 66605547520, span 25006080, geometry 8160 × 6128, stride 16320.

## Scheduling and historical comparison

Read [commit 2343c7a](https://github.com/dzontra83/LMC-9.6-Full-Res/commit/2343c7a3bfd999fc876b5b236cfc6388d87d4bf0), its 393 root handoff and rebuild/X96_390/af390.py, X96_391/af391.py and X96_393/af393.py. Checked the saved 403 source patch handoff and independently disassembled the existing unsigned APK classes5.dex and classes6.dex. APK SHA-256 2d09654be12335068ef6c9dfd0b1a91dd7e3181da034453e8f41e67355b22cd2 matches. No build performed.

- Standard ID3 GCam-first is selected through flag154, with x96_gfirst390_off.txt available for rollback. Order.take resolves captureBurst and posts a delayed runnable at DEX byte offsets 0xb8/0xbc (60 ms). Order$1.run invokes the captured method at 0x1c and logs at 0x22. It does not wait for a GCam result or check the current session generation inside run. The separate enhanced path uses 150 ms. The standard path was active here.
- fire150 checks ID3, X96UREQ189, generation and frame count before arming the 391 ordering logic. 15 buffered slots is 17 minus two, not proof that 15 RAW frames already exist. The 393 pressure gate estimates previous plan plus held wrappers for the same reader and delays above 30. This is distinct from the timer.
- In gr1_capture_v2.txt all five merge-1 shots log the Bento-off setter. Four also contain libgcam's ultrashort planning message, BENTO_ULTRA and X96_391. The fifth lacks these markers and still sends 6+11. This shows a difference between configured flags and observed planning. It does not establish the final merged contents. Preserve Bento as a GR3-only setting and inspect actual plan and payload slots before changing GR1.
- These are successful historical captures from the 393 investigation. They are not matched build-403 cold trials. Separate shots at each X96_358 burst line. All ten show 17 RAW frame logs, 17 WRAP and 17 CLOSE events. Times below in milliseconds. Delay runs from X96_155 to the successful send log. First RAW is relative to send. Hold runs from last WRAP to first CLOSE. Close span is first to last CLOSE.

|Mode/shot|Delay|First RAW|LAST_PICK_MS|Hold|Close span|
|---|---:|---:|---:|---:|---:|
|GR1 1|63|431|1516|7170|13|
|GR1 2|63|474|1686|6920|12|
|GR1 3|60|452|1638|6815|20|
|GR1 4|61|469|1724|6751|9|
|GR1 5|63|457|1616|6845|11|
|GR1 mean|62|456.6|1636|6900.2|13|
|GR3 1|61|429|1666|4190|13|
|GR3 2|61|461|1662|3880|8|
|GR3 3|59|423|1612|3787|15|
|GR3 4|60|441|1644|3826|13|
|GR3 5|62|427|1627|3813|15|
|GR3 mean|60.6|436.2|1642.2|3899.2|12.8|

GR1 has a queued press at 11:51:55.107 with held=17, then held=0 at 55.597 and guard release at 55.611. This 504 ms wait is direct evidence of repeated-shot pressure. The 3001 ms average retention difference is neither a measured GPU cost nor a fixed click delay.

## Proposed controlled change, untested

First capture kernel evidence without changing behavior. Look for matching camera context faults, IOVA, IFE bus violations, CSID errors and CHI recovery timing. Missing or rotated logs are inconclusive. If a fault address is consistent with the small mapping boundary, first isolate the stream transition and validate the buffer format. Do not assume request IDs share a namespace.

If evidence supports a transition issue, test only the first standard ID3 50 MP ZSL shot per session. Keep the original 60 ms ordering and all 17 planned frames. Submit the first original RAW request alone. Release the next five in order only when its matching RAW result and image arrive, then pace the remaining eleven. Count that first arrival once, suppress the existing automatic refill for it, preserve ultrashort slot assignment, and correlate by session, generation, sequence and sensor timestamp. Use a nonblocking handler and reject stale work. Avoid waiting for all GCam payloads, which may themselves depend on RAW delivery. The change tests initial queue depth. It cannot fix an already failing first request.

Independently, invalidate pending sends and block blind replay when progress stops or a session is invalidated. Log and fail a timed-out generation once. Keep this recovery change separate from the timing experiment. Do not change stream sizes, keys, merge, GPU priority, or wrapper ownership. Compare matched baseline and trial cold starts by mode and actual ultrashort plan. Record provider PID changes, first RAW latency, first request failure, number of frames, payload order, full-size JPEG completion, and repeated-shot regressions. A successful single capture cannot establish a fix.
