# X96 413–418c — Type A crash after using the stock camera: root cause and fix

**Current baseline: 418c** = 410 + 411/412 warm skip (default ON) + 413 YUV companion + 418c decision frame.
All builds are generated from the 410 APK (classes5 `99d83d04…`); only classes5.dex changes.

```
python3 build418c.py XENIUS_X96_410_UNSIGNED.apk XENIUS_X96_418c_UNSIGNED.apk
```
Uses `../X96_406_410/build404.py` (repack). Every unchanged method is compared with the parent; listings of the
changed methods are in `X96_<n>_changed_methods.txt`.

## Off switches (Download/, force-stop the app after creating/deleting)
| File | Effect |
|---|---|
| `x96_warm411_off.txt` | no warm same-session 329 skip (410 behaviour) |
| `x96_yuv413_off.txt` | no YUV companion output |
| `x96_dec418_off.txt` | no decision frame |

## Root cause (verified on device, 2026-12-18)
* Type A = `libvcf_session.so` aborts in `buildOLInfo+4032` when `ScBufferManager::createRdiMap` returns
  neither 0 nor 1 (`cmp w22,#1; b.ne → 0x191810 … abort`). Probe (`research/X96_418/X96_Rdi_Probe.sh`) caught
  `createRdiMap rc=2` on both crashes (results/x96rdi_29770_createRdiMap_rc.txt).
* rc=2 comes from the future-frames path: `BufferQueue::getNextBuffers` (libvcf_core_utils 0x52010) returns 2 after
  logging "BUFFER_ERROR/META_ERROR occured while receiving buffers" — the first 50 MP RDI frames came back as errors.
* Trigger: **only after the stock vivo camera was used** (Xenius→Xenius and RawR→Xenius never crash; state persists
  until the provider restarts). Stock opens logical camera 2 with processed 50 MP YUV; Xenius opens physical 3/5 with
  raw streams. Event log of `dumpsys media.camera` showed every crash right after stock.
* RawR source (`CameraDeviceSession::repeatFullSizeDecision`, comment: *"The HAL keeps its last full-size/binned choice
  until a decision frame"*): before a full-size still RawR sends a **decision** frame — the viewfinder request
  re-targeted to the YUV companion (not RAW) with `com.vivo.current_ui_module = 74` — waits for its result, then
  sends the still. Xenius never sent one, so its first 50 MP request after stock ran on stock's leftover choice.
  Confirmed by Ed (RawR): "You need the UI module keys. The 74", one decision frame.

## Builds
| Build | Change | Result |
|---|---|---|
| 413 | idle 320×240 YUV_420_888 companion in the 50 MP session (RawR rule: smallest 4:3 ≥ 320×240) | session OK; still crashed after stock (needed by 418) |
| 414 | RawR session+viewfinder keys `ai_highresolution 1, is_ProRaw_on 2, is_pro_mode 1, scenery.subfunction 5`; still without ultra_highresolution/echo/uiSwitch | still crashed; **viewfinder dark** (is_pro_mode freezes AE at 16.7 ms/ISO 250) — rejected |
| 415 | 414 + per-still `vivo.control.requestId/frameFlag/globalCaptureId` (int64, stamp / stamp+5) | still crashed — rejected |
| 416 | 413 + still also targets GCam's binned RAW (found by Surface name `f20m`) | name not found (no `+binned` in log), test invalid — rejected; 416b (index fallback) never tested |
| 417 | 413 + `current_ui_module 74` on session + every viewfinder request | **no shot fired at all** (GCam shutter blocked) — rejected |
| 418 | 413 + decision frame as first element of the burst list | **no crash**, but Bento ultra / frame pairing shifted → one GCam frame unmatched → 2 s `X96_272 RETRY`, late toast, choppy end |
| 418b | 418 only on cold shots, pacing +1 | same pairing bug (pacing was not the cause) |
| **418c** | decision frame sent **alone** (`session.capture`, no callback) just before the burst, only when the 411 warm proof is absent; burst list identical to 413 | **no crash after stock, no retry, pipeline unchanged** |

418c decision request: TEMPLATE_PREVIEW, target = 413 YUV companion only, keys `com.vivo.current_ui_module 74`,
`ai_highresolution 1`, `is_ProRaw_on 2`, `is_pro_mode 1`, `scenery.subfunction 5`; main (3) and tele (5) only.
Unlike RawR it does not wait for the decision result (HAL processes requests in order); add a wait if a crash ever
reappears after stock.

## 418c device test (results/x96_418c_test_20261218_excerpt.txt, 8 shots, main GR1/GR3 + tele, after stock)
* 0 provider deaths, 0 stalls, 0 `X96_272` retries.
* Per shot: 17 frames to GCam, 17 EXIF inputs, 17 JOINs, 17 WRAPs, noise profile + per-ISO sharpness, GR1 Sabre /
  GR3 merge lines, Bento ultra pairing when planned, 404 temperature metadata — same as the 411 baseline log.
* Timing: cold first pick 1.0–1.5 s (was ~0.65–1.1), warm 0.69–0.70 s (was 0.57–0.59), last pick 2.3–3.3 s
  (was 1.8–2.8). The decision frame costs ~0.3–0.4 s on cold shots only.
* JPEGs: 6128×8160 main / 6144×8160 tele, clean at 100 % (ISO 2398 tele included).
* Pre-existing: occasional single `BUFFER_LOST` on cold shots, recovered by the 179 retry (also in 410/411).

## Not changed
9+8 split, 410 AE guard, 356 OFF, 404 thermal, 390 OFF on ID3, 393 guards, AF/OIS, GCam processing graph.

## Rollback
Off-switch files above, or reinstall signed 412 / 410.
