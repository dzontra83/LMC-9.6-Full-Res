# X96 (vivo X300 Ultra) handoff — build 442, 2026-12-19

Start here. This continues `docs/X96_423_HANDOFF.md` (working rules unchanged, read them there first).

## Working rules (owner, unchanged)

- Unsigned APKs built from the exact, hash-checked parent; the owner signs, tests and reports back with `x96.txt`,
  `x96switch_logcat.txt` and JPEGs.
- Root (KernelSU via LADB) only for measurements; SELinux enforcing; no firmware changes; the app must work rootless.
- Preserve: 404 AF temperature correction, GPU priority, GR1 / GR3, Bento, FullRes configuration.
- X300U and X200U stay separate: no X200U recipes / keys (key33, session forceSensorMode) in X300U work.
- Owner wants short step-by-step test instructions. LADB cannot stop `logcat` with Ctrl+C: use
  `su -c 'logcat -b all -c'` before and `su -c 'logcat -b all -d -v epoch > /sdcard/Download/x96switch_logcat.txt'` after.

## Current build: 442

APK `48d57898…` (unsigned). Chain 423 → 424–427 → 428 → 429 → 430 … 442. Each `rebuild/X96_*` folder has the build
script (parent APK hash-checked), generator, README and `SHA256SUMS.txt`.

| Build | What | Off switch |
|---|---|---|
| 428 | P2 (DCG) uses HDR+ Enhanced (fresh frames) instead of vivo-AE ZSL frames — made **opt-in** in 429 | `x96_p2hdre428_on.txt` |
| 429 | DCG ZSL highlight AE: revived 332 servo, DCG + bright scenes only, cap −12 steps | `x96_dcgev429_off.txt` |
| 430–442 | **Soft lens switch** (no app restart, switch while a photo is processing) — see below | delete `x96_lens430_on.txt` |

Known, not yet built: 429's cap is −12 AE steps = **−1.2 EV** (AE step is 1/10 EV, measured), not −2 EV; −2 EV is −20.

## Soft lens switch (430–442), opt-in with `Download/x96_lens430_on.txt`

LMC's lens buttons kill and restart the app (`AuxButtonsLayout$1.onRestart` → `System.exit`), and refuse while a photo
is processing. With the marker file the button instead:

1. **classes4** `AuxButtonsLayout$1.onRestart` (in place) → `camera_fast_restart.onRestart()` in the new **classes7**
   (reflection; any exception → the original LMC restart).
2. `fix()`: reset `hco.g` (GCam's cached back camera), take `poi` from `hco.n`.
3. **relist (438/439):** GCam caches the camera list once per process (`Lpoj.c` lazy → `Lnar.a`); the selected lens is
   moved to the front so `hco.o()` → `pbs.e(BACK)` rebuilds `kog` for it.
4. **gidx (440):** index of the lens in Gcam's static-metadata vector → System property `Gcam#provide`.
5. **LMC per-lens state (441/442):** `mod.lens.utils.<init>` (LensValue suffix), `update_data.UpdateData(pnu)`
   (colour transform, AWB, black level, noise model, RamPatcher libgcam patches, curves).
6. `Activity.recreate()` (436): new activity graph for the new lens, same process (ProcessingService keeps going).

Supporting patches:
- **classes4** `IdentifyIds.getCameraIdList` (437, in place) → classes7: (selected back, front, other rear lenses) when the
  marker is on, so Gcam builds static metadata for every rear lens at startup. First list = vector order (`X96L1`).
- **classes.dex** `Lila.b(syi)` (440, in place): returns `Gcam#provide` when set (read through the unused androidx
  `Lgf.x`), else `Gcam_FindFirstCamera(type)`. Needed because main (11.56 mm) and 85 mm share a camera type.
- **classes2** `Lpee.b` (433, in place) opens the camera id returned by the `acquire` open hook; **classes5** open hook
  returns `GetCurrentLens` property for rear opens (not 1 / 6).
- **classes5** `acquire.rg` (442, relocated with the reloc306/af383 framework): stamps `X96RG442` at each photo's final RGB.

Timing of LMC per-lens state when a photo is still processing (442):
- nothing processing → everything applied at the switch;
- next shot planned on the new lens (non-null new `X96PT`) → frame data (`lmcj`: suffix, colour transform, AWB,
  black level, noise model) applied then;
- libgcam patches (full `UpdateData`) wait for the previous photo's final RGB (`X96RG442` changes) or idle.
  Limit: with two old-lens photos in flight, patches change after the first.

### Test history
- 431–435: walked objects / patched characteristics — wrong RAW sizes (main 4080×3064, UW 4096×3072, 85/200 4080×3072).
- 436: recreate → selector follows; 437/438: list + relist; 439: all lenses switch, fast.
- 439: shots after a switch failed `CheckPayloadBaseFrameSize` (wrong static metadata) → 440 fixed: 4 photos OK.
- 440: LMC patcher stayed on the start lens (`libpatch lens='_3'` everywhere) → 441.
- 441: patcher follows the lens (`''`, `_2`, `_3`), but the wait ended at the new session's X96PT reset → 442.
- **442: not yet tested on the phone.**

Log lines: `X96_442 lens switch … relist ok gidx=N …`, `X96_442 LMC frame data for lens …`,
`X96_442 LMC lens data + libgcam patches … (deferred, previous photo finished)`, `X96_076 libpatch lens='…'` per shot.

## Open items
1. Test 442 (shoot, switch, shoot immediately; check deferred lines and per-shot libpatch suffix).
2. `freeze212` (shot-start viewfinder ISO/ET snapshot `X96SVISO212`/`X96SVET251`) is overwritten by an overlapping
   shot; `crg212` (NIGHT_RGB at the final RGB) then uses the next shot's values. Pre-existing; worse with switching.
   Fix idea: per-shot FIFO (freeze212 push, crg212 pop).
3. EXIF FocalLengthIn35mmFilm wrong (85 mm: 36 / 89, 35 mm: 15, 14 mm: 89), also without switching.
4. 429 cap → −20 for a true −2 EV.
5. Logical camera route parked (probes 1/2 in `tools/x300u_logical_probe`): 50 MP not deliverable through logical 0,
   DCG only on one bound lens, camera 7 (rear colour) errors.

## Tools added this round
- `tools/x300u_logical_probe/` (mklogical1/2 + guides).
- `rebuild/X96_430…442/mkfast4xx.py`: classes7 generator (`tools/dex/xasm.py`).
- In-place patchers: `X96_433/patch433.py` (classes2, classes5), `X96_437/patch437.py` (classes4),
  `X96_440/patch440.py` (classes.dex). classes5 rebuild with insertion: `X96_442/temp442.py` (+ copied reloc framework).
