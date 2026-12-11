# X96_313 — resend every failed 50 MP frame (retry limit 3 → 12)

Exact parent: X96_312 unsigned APK `1c381c50…5d47`. Only `classes5.dex` changes; in it only
`acquire.retryInner179` (`const/4 v5, 3` → `const/16 v5, 12`) plus two log strings (startup marker, limit message).

## Why
2026-12-11 09:49, first HDR+e ER shot after a fresh start (log f47782dc): 7 frames BUFFER_LOST / CAPTURE_FAILED,
only 3 resent (limit), 4 lost. GCam needed 20 and got 19, waited ~10 s (`X96_150 NO_MATCH`), then got the 273
stand-in (12 MP doubled into quad layout). The stand-in is returned straight from `apply` by `sb273` **without**
going through `mg()` (the per-mode GR/ER processing real frames get), so in ER it entered the merge as an
un-remosaiced quad frame: magenta, dotted picture. The 3 resent frames all arrived, so resending all 7 would have
completed the burst.

## Change
Per-burst retry limit 12 (counter `X96RETRY179`, reset per generation in clear150; `X96RETRYSEEN179` still prevents
resending the same frame number twice). Same immutable request as before; `x96_retry185_off.txt` still disables it.
New messages: `X96_185 RETRY limit 12 reached; not resubmitted (313)`; startup marker ends
`X96_312 HDR+e plan rule; X96_313 retry 12; NO WARMUP`.

## Checks (host)
Parent hash; exact old instructions asserted; both changed strings have exactly one user; all 247 methods equal
except retryInner179 (string ids remapped); branches on instruction starts; tyck 0 problems; DEX checksums; APK CRC,
other 2562 entries byte-equal, alignment. Not run: ART verification, device.

classes5 SHA256 `dcde095e0c9d7c4b9963186156c046d1e40b6c95e88719ca916bf656e4c858e6`
Unsigned APK SHA256 `96b11ac48e274c37f8dc662867637069d51b611a1a281c1c6bb4699a37e6a329`

Build: `python3 build313.py XENIUS_X96_312_UNSIGNED.apk XENIUS_X96_313_UNSIGNED.apk`

## Device test
Cold start (new marker), first shot HDR+e: if frames fail, expect more `RETRY same immutable request` lines, no
NO_MATCH / X96_273, normal JPEG. Quick force-stop + reopen a few times to provoke it.

## Not in 313: real-frame stand-in (planned 314)
Goal: if a frame is still missing, GCam gets a copy of a real 50 MP frame of the same burst instead of the 12 MP
stand-in. Findings so far: the stand-in path skips `mg()`, so any replacement must either pass through the same
per-mode processing or be copied after it (ER remosaics in place); HAL Image buffers must not be read after release
(copy only while the frame is open, e.g. when the first CAPTURE_FAILED of a burst is seen); X96U shifts its view by
main (16,8) / tele (16,0) for the centred stand-in, so a copied active frame must be placed to match; the 4 s per-frame
wait in next150 should end at once when a real copy exists.
