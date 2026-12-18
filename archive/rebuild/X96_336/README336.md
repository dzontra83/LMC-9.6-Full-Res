# X96_336 — DCG ISO range 50–800 (opt-in)

Parent: exact X96_335 (`45fb64aa…a3d179`). Only `classes5.dex` changes (`X96V.pv` + marker string).

| | SHA256 |
|---|---|
| APK (unsigned) | `cf3faa4d561ce6755d2f37a94033cd307e8aefecbc3644a59eca0459afcc4c5f` |
| classes5.dex | `6a2e86d0f687986d74a45884ca00da0316b4fbdd156a777aaa2e92b2ea03961d` |

Switch: `Download/x96_dcgrange336_on.txt` **plus** `x96_dcgiso335_on.txt` (336 lives inside the 335 path: 12 MP, still
capture, rear 3/4/5/9, request carries `vivo.control.forceSensorMode`).

## Why
335 confirmed the DCG driver multiplies the requested ISO by 8. A DCG note relayed by the owner: DCG has a narrow
range, set limits per profile — 50–800 for DCG (asked), 50–12800 normal. 50–800 asked = 400–6400 delivered.
Main 335 test: plan 31.2 ms @ ISO 287, delivered 31.2 ms @ 400 (+0.48 EV over plan).

## What
After 335 computes `max(50, plan / 8)`:
- plan < 400 → ISO 50 (400) and `SENSOR_EXPOSURE_TIME = ET × plan / 400` (ET × ISO = GCam's plan; 287 → 22.4 ms @ 400);
- plan > 6400 → ISO 800 (6400), exposure unchanged;
- otherwise unchanged.
Log: `X96_336 DCG_RANGE low ISO <plan> -> 400 ET <old> -> <new>` / `X96_336 DCG_RANGE high ISO <plan> -> 6400`,
followed by the usual `X96_335 HDRE_ISO` line (whose ET= is now the new ET).

## Not done (and why)
Changing GCam's sensitivity-range lower bound (`tbt.u`) to 400: GCam converts ISO to gain as ISO / lower bound
(`ldp.d`, `tbt.R`), so every DCG scene would look 8× brighter to GCam's AE tuning, and `tbt.B` feeds `NoiseMODELer`
(noise rule). The request-side limit gives the same exposure without touching GCam's calibration.

Checks: build asserts (parent hashes, 335 block layout, branches, outs), tyck / refck / outsck / dexlayck 0 problems,
disassembly of the new block read by hand.
