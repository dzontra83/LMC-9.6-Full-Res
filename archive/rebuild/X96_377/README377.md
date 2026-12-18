# X96_377 — logging only: what the running library really holds (patcher check)

Exact parent: X96_375 (376 withdrawn). Only `classes5.dex` changes: `X96V.pv` + the startup marker text. Nothing in
the picture changes.

## Why
Owner 2026-12-15: three changes on DCG main barely moved the photo: 376 (Sabre table x0.85), the patcher's Sabre Sharp
Tuning multiplier x0.8, and Sabre Luma Denoise L3 / L4 back to stock. The phone runs the J0qZ96x library (`Gcam
version 1.0.J0qZ96xxx`), not the APK's. Question: do the patcher values land in the library that runs?

## What
On each 12 MP DCG still request (X96V.pv, before pc 1232, at most once per 2 s; also when 350 skips) the app reads the
running `libgcastartup.so` (base = the `00000000` mapping in `/proc/self/maps`, `sun.misc.Unsafe.getInt(long)`
through reflection) and logs the raw int bits:

`X96_377 LIBDUMP cam 3 base=… SL1=40200000 … LumLoL1=… ShVL=… SabreSharp2=… SabreContrast=…`

- SL1–SL18: Sabre sharpening table L values (0xbc680c + 12 k). J0qZ file: 2.5 1.8 1.2 2.8 2.1 -1 5.2 0 1.4 1.6 2.5 1.8 2.1 2.6 2.1 3.8 5.0 2.1
- LumLo/Med/Hi L1–L5: Sabre Luma Denoise (J0qZ file: 1 3 0 0 0 for every group)
- ShVL … ShVH: Sharp L1 GID14 (J0qZ file: 3.6 each)
- SabreSharp2 / SabreContrast: the instructions (J0qZ: `fmov s0, wzr` = 0)

pv's own catch-all covers it: a failure only drops that request's X96_335 line. Off: `x96_libdump377_off.txt`.

## Test
One DCG main shot with the patcher values set, one with them back to default; send x96.txt.

## Checks
`python3 build377.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_377_UNSIGNED.apk`; every other method equal after string
remapping; classes2 = X96_375's; APK CRC, byte equality, alignment PASS; tyck / outsck / dexlayck / refck 0 (247);
disassembly read.
- classes5 SHA256 `e45870f4ef2f4c415c2d95b52695701da7b3fa6aaf6c3db58da24e87989f8228`
- APK SHA256 `de0c1d7fdd1377cc695eff12dc6bba375882f5e9d08b5aa8f25c4e3341e237a4` (unsigned)

## Result (owner, 15 Dec 22:40–23:10)
- Patcher values DO land in the running J0qZ library (LIBDUMP lines match every change).
- Sabre Sharp Tuning multiplier works from Google's stock values, so with J0qZ it switches its disabled L6 (−1) and
  L8 (0) back on (x0.8 → 1.12 / 1.68): don't use it with J0qZ.
- Sabre table and Sabre Luma L3/L4 barely change DCG main (−1…−8 %). **Main Sharpening Coefficient** is the lever
  (one `fmov` immediate replacing the per-shot `ldr s1, [x28, #0xeb8]` at 0x33eac40):
  - DCG 12 MP main, 0.375 vs default: edges −12…−23 %, fine detail −22…−29 % (3 pairs) — owner's choice 0.375.
  - 50 MP GR1 main: 0.75 −13…−20 % vs 1.0; 0.5 ≈ 0.75.
  - 50 MP GR1 tele: 0.75 −2…−15 %, 0.5 −9…−24 % vs 1.0.
- Owner stays on X96_375 and sets the values per lens in his XMLs; no per-mode build needed.
