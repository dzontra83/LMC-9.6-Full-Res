# X96_312 — HDR+e keeps GCam's plan when the sensor can deliver it

Exact parent: X96_311 unsigned APK `4c9ee856…c861`. Only `classes5.dex` changes; in it only
`acquire.bracket149` (one 17-code-unit block) and the startup marker text. Native libs = 311.

## Why
Consistency step 1 ([results](../../docs/CONSISTENCY_RESULTS.md)): GR1/GR3/ER matched everywhere except one
daylight ER HDR+e shot at +0.22 EV. Cause: GCam's single-group HDR+e plan (20.1 ms / ISO 462) was rejected as
"above max" (plan ET×ISO > 1.5× viewfinder ET×ISO, `X96_157 BRACKET fallback reason=single_above_max`) and the
fallback `cap158` then requested 20.0 ms / ISO 595 — more light than the plan it rejected. Whether this fires
depends on the viewfinder meter at the instant of the tap, so it randomly hit any mode.

## Change
Before the old `single_above_max` reject: if the plan's ISO ≤ 1600 (main RAW50 sensor maximum), build the request
from GCam's plan (the existing accept path, CU 409) and log `X96_312 HDR+e plan kept (above 1.5x VF, within
sensor)`. Otherwise the old log + `cap158` fallback runs unchanged — in the dark it does the most the sensor can.
Not changed: every other reject reason (two-group `long_above_max`, `product_order`, `invalid_*`,
`single_below_min`), ZSL, ISO/shutter caps, AE guard, geometry, native code.
ISO 1600 is used for every lens; tele can reach 3200, so tele plans with ISO 1601–3200 keep the old behaviour.

Startup marker: `X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; NO WARMUP`.

## Checks (host)
- Build asserts: parent hash, old CU 602 is the `single_above_max` reject, only the branch at CU 363 reaches it,
  CU 409 is the accept path; all 247 methods equal except bracket149 (string ids remapped); every branch lands on
  an instruction; DEX SHA-1/Adler; APK CRC, byte equality of the other 2562 entries, alignment.
- `tools/dex/tyck.py` (register type-flow approximation of the ART verifier): 247 methods, 0 problems (parent also 0).
- The block is outside the method's try range, like the other reject handlers. `valid149` > 0 has already proved
  v7 is an Integer in 50..3200, so the check-cast cannot fail.
- Not run: Android ART verification, device. Test start-up first (309 lesson).

classes5 SHA256 `77bcf60f6a0584a7a154c6e1b23a7f0e4fda6298b3cf7bedd8722fe7a9c830df`
Unsigned APK SHA256 `1c381c50d9d8c954fb4e8b322b186baff39fe790dac6e41bfd658c8c54175d47`

## Build
`python3 build312.py XENIUS_X96_311_UNSIGNED.apk XENIUS_X96_312_UNSIGNED.apk`
(extracts the parent classes5.dex to `base.dex`; `reloc306.py`, `dexinfo.py`, `build_x96_284.py` as in 310).

## Device test
1. Open the app (cold start), check the new startup marker, take one photo. A VerifyError would crash here.
2. Main HDR+e in daylight / bright indoor, several taps: look for `X96_312 HDR+e plan kept`; the measure script
   shows the HDR+e exposure equal to GCam's plan (FM 1.00) instead of the old +0.2…0.3 EV jumps.
3. Dim scene HDR+e: unchanged (fallback lines as before). Keep 311 as fallback.
