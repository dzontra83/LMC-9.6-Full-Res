# X96_327 — FAILED (archived): opt-in "gentle" HDR+e burst

> **Failed on device (log 934917e6, 2026-12-12):** ART rejected class `X96C` — `result150` calls
> `captureBurst` with 4 arguments but its outsSize stayed 3. Every 50 MP burst then failed (`X96 fire EX
> java.lang.VerifyError`), so GCam only got its own single frame. tyck/refck do not check outs; new
> `tools/dex/outsck.py` catches it. Fixed rebuild: **X96_328**.


Parent: exact X96_326 (`9f54b792…d07b`; 326 = 324 + window-close logging). Only classes5.dex changes.

## Why
The first long HDR+e burst after the camera opens sometimes gets no answer from the HAL (2 of 9 first bursts in the
313/315/323 logs; 324's watchdog restarts the camera). 325 ruled out the still-request keys; a warm-up (tried earlier)
froze the viewfinder. Hypothesis: the HAL is not ready for a long full-size queue (20+ frames of 120–200 ms) as its
first full-size request.

## What — Experimental item 5, `Download/x96_gentle327_on.txt`, default OFF
With the switch on, HDR+ Enhanced, 2+ requests:
- `fire150` submits the **first request alone** and keeps the rest in System property `X96R327`.
- `X96C.result150` (current generation only, inside its catch-all try) submits the **rest** when the first frame's
  result arrives, and clears the 324 watchdog heartbeat so a stall of the rest is still caught.
- Same requests, exposures, callback and handler; `X96BL272` still holds the full list (retries unchanged). A stale
  `X96R327` is cleared at every fire. Extra latency ≈ one frame.
- Logs: `X96_327 gentle HDR+e: first frame alone, rest after its result`, `X96_327 rest of burst submitted`.
Switch off: same behaviour as 326.

## Test
Item 5 on. Several cold starts (force stop → open), first shot night HDR+e each time, then normal use. Count
`X96_324 STALL` lines (baseline ≈ 2 of 9 first bursts) and check the JPEGs are normal 50 MP HDR+e.

Checks: methods equal; only fire150, X96C.result150, two X96E onClick, marker153 changed; branches; tyck 0; refck 0;
disassembly read (result150 insertion inside its catch-all try); APK byte equality/alignment; reproducible.
- classes5 `3d026ea052e2dd915bc2fce87a50b9d8691cb75def74f1f1b2d03fcc0e708c1f`
- APK (unsigned) `e57727e80404dd44b7e4464290e53e536c458007212e109b7739df82d2d7a069`
