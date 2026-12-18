# X96 418c handoff (2026-12-18)

**Current baseline: 418c** (see `rebuild/X96_413_418/README.md`). Previous: 412 (`docs/X96_412_HANDOFF.md`).

## Fixed: Type A crash on the first 50 MP shot after using the stock camera
* Mechanism (verified): vivo `createRdiMap` → `BufferQueue::getNextBuffers` returns 2 (BUFFER_ERROR on the first RDI
  frames) → `buildOLInfo` aborts ("ol request(N) error from platform is notified").
* Cause: vivo's HAL keeps the stock camera's last full-size/binned choice until a **decision frame**
  (RawR source + Ed). Xenius never sent one.
* Fix (418c): on cold shots (no 411 warm proof) a single decision request — preview template, YUV companion target,
  `com.vivo.current_ui_module 74` (+ RawR's viewfinder keys) — is submitted alone right before the burst. Requires the
  413 YUV companion. Burst/pairing/processing unchanged. Device test: no crash, no retry, normal images.

## Rejected experiments (do not repeat)
414 is_pro_mode on viewfinder → dark preview (AE frozen); 415 per-still ids alone → no effect; 416 binned target →
not applied; 417 ui_module 74 on every viewfinder request → GCam shutter blocked; 418/418b decision inside the burst
list → Bento ultra pairing off by one → 2 s retry.

## Other results from this session
* Real sensor gain (Pro mode, 1/30 s, read from the sensor libraries' register writes): analog = ISO/100 on main
  IMX09E and tele S5KHPE; ISO 50 = same 1× as ISO 100; main analog cap 91.02× (~ISO 9100, above that ISP digital,
  ~1.41× at 12800); tele 128× at ISO 12800 in Pro, ≥256× in auto. DCG not measured (probe ready:
  `research/X96_418/X96_DCG_Probe.sh`). Sensor map: 0 imx09e main, 3 s5khpe tele, 4 s5khpe_external (200 mm),
  2 imx06c_wide UW, 1 s5kjn5 front.
* Tools in `research/X96_418/`: gain probe, DCG probe, createRdiMap probe, crash watcher, stock cold-start script
  (its tap automation did not work on device; use the crash watcher and operate by hand).

## Next ideas
* If the cold-shot cost (~0.3–0.4 s) matters: send the decision frame at session open instead of at the shutter.
* Optional RawR parity: wait for the decision result before the burst.
