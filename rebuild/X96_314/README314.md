# X96_314 — opt-in long HDR+e frames for a still phone (tripod switch)

Exact parent: X96_313 unsigned APK `96b11ac4…a329`. Only `classes5.dex` changes: `acquire.balET209` and
`acquire.balISO209` (same 5-instruction block in each) plus the startup marker text.

## What it does
`balET209/balISO209` is the ISO-cap balancer: when a request asks for more ISO than the RAW50 sensor takes (main
1600, tele 800), it moves the excess into exposure time, up to a maximum (HDR+e 200 ms; ZSL 100 / 66 ms). Past
that maximum the ISO stays too high and the HAL clamps it, so dark HDR+e shots lose light (dim room 2026-12-11:
asked 200 ms / ISO 2730, got 200 ms / ISO 1600, ~0.77 EV short).
With the marker **`Download/x96_long314_on.txt`** (or LMC pref `x96x_x96_long314_on.txt`), the HDR+e maximum is
**500 ms**. Example: 200 ms / ISO 2730 → 341 ms / ISO 1600, same brightness from light instead of clamped gain.
Without the marker nothing changes. ZSL is never affected. Read once per app process (flag154 caches it): restart
the app after creating or deleting the file.

## Not in 314
No gyro gating yet: our gyro client (X96_205) is GCam's own object handed to Lila.L; reading its samples needs more
reverse-engineering. 314 is a manual tripod switch to measure the gain first; automatic "still phone" detection
comes after if it is worth it. Hand-held with the marker on, frames up to 0.5 s will blur.
GCam plans longer than 200 ms are still rejected by `valid149` (they take the fallback, which now may go to 500 ms).

## Checks (host)
Parent hash; exact old instructions asserted in both methods; marker string has one user; all other methods equal
(string ids remapped); branches on instruction starts; tyck 0 problems; DEX checksums; APK CRC, other 2562 entries
byte-equal, alignment. Not run: ART verification, device.

classes5 SHA256 `0ec1b9fccbb057bac7334abc81f52da5b3d0e3f9f0424d236cd5054bb51a2d83`
Unsigned APK SHA256 `af3de8ead58e46eb166e406b4875c0df49770c9aedb1bda5fed639eba5839781`

## Device test
Tripod, dark room. Without marker: HDR+e GR1, note `X96_209 ISO_CAP … HDR+E ET=… -> ET=200000000`. Create the marker,
restart, same shot: expect `-> ET=` up to 500000000 and delivered ISO ≤ 1600 (SENSOR_RESULT). Compare noise/brightness;
shot takes up to ~10 s longer. Also one tele night shot (cap 800 → longer ET).
