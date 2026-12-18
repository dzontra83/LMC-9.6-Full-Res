# X96 420 manual exposure test
Run python3 build420.py XENIUS_X96_418c_UNSIGNED.apk then python3 verify420.py in a fresh folder. Requires the exact input SHA checked by the script. Output is unsigned. Only classes2 and classes5 change. Use your existing signing key. No vendor, root or XML change.
 
The ISO slider commit (lnz.l with k true) and reset (lnz.f) pass identical boxed Integer references to acquire.apply. The process map reuses a string constant for the ISO slot. The old manualiso238_off marker is no longer consulted in fire150. Positive shutter callbacks now set X96MANUALNS, zero clears. Explicit ISO wins over plan ISO. Shutter alone uses existing long plan ISO when available or metered ISO. ISO alone uses the incoming timing. ISO bypasses bracket149 and manual shutter keeps the existing manual bypass. Auto retains balET254 and balISO254. Existing manual state consumers including AF and frame duration now see short manual shutters too.
 
Host tests check DEX integrity, branch and catch targets, and simulate fire150 selection with supplied state. No device execution. Verify ISO slider events, camera switch, Auto reset and cold launch on device. Use 50 MP GR1. Compare X96_144, X96_147, X96_186 and every X96_157 EXIF_INPUT. Test ISO 400 at 1/100, 1/10 and 1/5, both single controls, then both Auto. Confirm Auto can use ZSL_PLAN again.

## Host verification (2026-12-18, reproduced from the committed scripts)

- Parent: X96_418c unsigned APK `387fa284…` (classes5 `9539a0bf…`), see `rebuild/X96_413_418`.
- Output is reproducible: APK `6b3f3bf3…`, classes2 `bc67026b…`, classes5 `f0d90342…` (full hashes in `SHA256SUMS.txt`).
- `verify420.py` passes. classes5: tyck / outsck / dexlayck / refck 0 problems (249 methods). classes2: outsck and dexlayck
  0 problems; tyck reports exactly the same list as the 418c parent (pre-existing false positives, none new).
- Changed methods only: classes2 `Llnz;->f()V` (Auto reset), `Llnz;->l(I)V` (ISO commit); classes5 `acquire.apply`
  (148, ISO relay + manual shutter set/clear), `bracket149` (160, bypass on manual ISO), `fire150` (189, pc 1242–1281).
  All other methods and APK entries are byte-identical to 418c.

## Behaviour notes

- **Shutter alone does not compensate ISO** (owner: intended). Shutter-only uses `X96MISO` (metered ISO), else GCam's
  plan ISO (`v7`); `X96PISO` is no longer read. Brightness follows the chosen shutter.
- The manual ISO is kept in `System.getProperties()` under the key `x96_manualiso238_off.txt` (string reused, no new
  string id). A file with that name in Download no longer does anything.
- fire150 now only null-checks the stored shutter / ISO (the parent checked Long / Integer). Only 420's own paths write
  these keys; any future writer must store a Long (ns) and an Integer (ISO).
- Manual ISO survives camera switches and is gone after the process dies. After a cold start GCam's slider may still
  show an old ISO without sending it; move the slider once if the first `X96_147` line shows no ISO.
- Owner device test 2026-12-18: manual shutter / ISO work as intended; Auto keeps the 1/30 s policy.
