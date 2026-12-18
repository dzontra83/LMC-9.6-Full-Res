# Xenius Full-Res — LMC 9.6 GCam with full-resolution RAW

GCam **LMC 9.6** patched for phones whose stock driver hides the full sensor from third-party apps: 50 MP quad-sensor
RAW through GCam's HDR+ on every rear lens, plus the 12 MP **DCG** (14-bit) path, with stability, exposure and capture
fixes on top.

> **New chat / new contributor?** Start with the handoff of the phone you work on (table below). Everything older is in
> [`archive/`](archive/) and in the branch `archive-2026-12-18` (the full old layout).

## Current builds

| Phone | Line | Current build | Handoff |
|---|---|---|---|
| **vivo X300 Ultra** (owner's phone) | X96 | **[X96_420](rebuild/X96_420/README420.md)** — manual shutter / ISO always win over the auto policy (on top of 418c). Testing: [X96_423](rebuild/X96_423/README423.md) (422 + cleanup) | [X96_420 handoff](docs/X96_420_HANDOFF.md) |
| **OPPO Find X9 Ultra** | X9U | **[X9U_006](rebuild/X9U_006/READMEX9U_006.md)** — X96_362 base, burst 32 + 8, skip moving-lens frames, done toast | [X9U handoff](docs/X9U_HANDOFF.md) |
| **vivo X200 Ultra** | X200U | **[V2.6](rebuild/X200U_V2_1/README_X200U_V21.md)** — X96_174 + 281 code, X300 noise defaults, done toast | [X200U handoff](docs/X200U_HANDOFF.md) |

APKs are not stored here. Each build folder has a script that patches the **exact parent APK** (hash-checked) and
prints the SHA-256 of the result; the owner signs the unsigned APK.

**Work in progress:** [noise model calibration](docs/X96_NOISE_PLAN.md), [DCG findings](docs/X96_DCG_FINDINGS.md) (X300 Ultra, next build after 420).

## X300 Ultra — what the current build does

| Build | Change | Off switch (empty file in `Download/`) |
|---|---|---|
| 423 (testing) | Cleanup: 382 highlight clip, 400 Smart AF diagnostic, 367 tele ISO 800 / noise ×0.75, 350/379 DCG brightness and 10 dead opt-ins pinned off (tele / 200 mm white level 16000 in LMC replaces 382) | — |
| 422 | DCG ISO rules from the measured sensor gains: 200 mm no ÷8 (was 3 stops dark), tele / UW DCG top driver ISO 6400 (main 3200) | `x96_dcg200_422_off.txt`, `x96_dcgtop422_off.txt` |
| 421b | Tele / 200 mm ZSL above viewfinder ISO 3200: ISO 3200 (the 50 MP HAL ceiling) with the shutter up to 1/15 s; main as 420 (421 superseded: the HAL delivers max ISO 1600 main / 3200 tele in 50 MP) | `x96_zslvf421_tele_off.txt` |
| **420** | Manual shutter and ISO from GCam's controls are sent to Xenius and always win; ISO alone skips the bracket and auto planners; Auto keeps the 1/30 s policy. Shutter alone keeps the metered ISO (brightness follows the shutter). | — |
| 418c | Before the first 50 MP shot of a camera session, one *decision* request (YUV companion, `com.vivo.current_ui_module 74`) resets vivo's full-size choice. Fixes the provider crash on the first shot after using the stock camera. | `x96_dec418_off.txt` |
| 413 | Idle 320×240 YUV companion output in the 50 MP session (required by 418c, as in RawR) | `x96_yuv413_off.txt` |
| 411/412 | Warm shots in the same session skip the 329 first-frame wait (~0.5 s faster) | `x96_warm411_off.txt` |
| 410 | Main AE guard accepts searching / converged / locked when exposure is stable | — |
| 409 | 50 MP burst sent as 9 at once + 8 paced | — |
| 406 | 404 temperature metadata always on; ID3 GCam-first off; menu cleanup | — |
| 404 | AF temperature correction (sensor temperature into the request) | — |

Older features (DCG path, 50 MP modes ER / SR / GR3 / GR1, noise models, toasts, stall recovery, …) are listed in the
[archived README](archive/docs/README_ARCHIVE_2026-12-15.md) and the per-build READMEs under `archive/rebuild/`.
Switch files are read once per app start: **force-stop Xenius** after adding or removing one.

### 50 MP modes

| Mode | What it is |
|---|---|
| **ER**, **SR** | quad RAW remosaiced to Bayer before GCam |
| **GR3** | quad RAW to GCam, merge 3 |
| **GR1** | quad RAW to GCam's Sabre merge (merge 1) with quad-corrected shaders |

## Building

```sh
cd rebuild/X96_413_418
python3 build418c.py XENIUS_X96_410_UNSIGNED.apk XENIUS_X96_418c_UNSIGNED.apk
cd ../X96_420            # run in a fresh folder with the 418c APK
python3 build420.py XENIUS_X96_418c_UNSIGNED.apk && python3 verify420.py
```

- The script asserts the parent's `classes5.dex` hash, edits only `classes5.dex`, compares every unchanged method with
  the parent, writes a listing of the changed methods, and repacks the APK with all other entries byte-identical.
- Patches are assembled with `reloc306.py` (insert / replace bytecode blocks, new strings allowed).
- Parent chain for X96: 404 → 406–410 (`rebuild/X96_406_410`) → 411–412 → 413–418c → 420 (`rebuild/X96_420`) → 421b (`rebuild/X96_421`) → 422 → 423 testing (`rebuild/X96_423`). Hashes are in each folder's
  `SHA256SUMS.txt`.
- Checkers in `tools/dex/` (`tyck.py`, `outsck.py`, `dexlayck.py`, `refck.py`) are available for larger changes.

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | Current handoffs (X96 410 / 412 / 418 / 420, X9U, X200U), the noise calibration plan, the DCG findings and the vivo camera key reference |
| `rebuild/` | Build folders for the current builds and their parents: `X96_404`, `X96_406_410`, `X96_411_412`, `X96_413_418`, `X96_420` (current), `X96_382`/`X96_383` (helpers used by the 404–410 scripts), `X9U_006`, `X200U_V2_1` |
| `research/X96_418/` | Root-only diagnostics: sensor gain / DCG probes, `createRdiMap` probe, crash watcher |
| `tools/` | dex reader and checkers, GCam shot-log decoder, analysis helpers |
| `archive/` | Everything superseded: old builds and handoffs, source zips, CI workflows for P25–P30, history |

## Key findings worth knowing

- **Crash after stock camera (fixed in 418c):** vivo's HAL keeps the stock camera's last full-size/binned choice until a
  decision frame; without one, `libvcf_session` gets BUFFER_ERROR on the first 50 MP RDI frames (`createRdiMap` rc=2)
  and aborts the camera provider. Details: [X96_418 handoff](docs/X96_418_HANDOFF.md).
- **Real sensor gain (X300 Ultra, measured):** analog gain = ISO ÷ 100 on main and tele; ISO 50 is the same 1× as
  ISO 100; main analog tops out at ~ISO 9100 (91×), above that ISP digital gain; tele reaches 128× in Pro, ≥256× in auto.
