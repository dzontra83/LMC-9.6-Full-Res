# Xenius Full-Res — LMC 9.6 GCam with full-resolution RAW

GCam **LMC 9.6** patched for phones whose stock driver hides the full sensor from third-party apps: 50 MP quad-sensor
RAW through GCam's HDR+ on every rear lens, plus the 12 MP **DCG** (14-bit) path, with stability, exposure and capture
fixes on top.

> **New chat / new contributor?** Start with the handoff of the phone you work on (table below). Everything older is in
> [`archive/`](archive/) and in the branch `archive-2026-12-18` (the full layout before the first cleanup).

## Current builds

| Phone | Line | Current build | Handoff |
|---|---|---|---|
| **vivo X300 Ultra** (owner's phone) | X96 | **[X96_447b](rebuild/X96_447/)** — 446c + LMC JPG Uncompressed switch per profile (kept off; owner uses HEX patches: DCG scale 1 + 4:4:4, 50 MP 4:4:4) | **[X96_447 handoff](docs/X96_447_HANDOFF.md)** |
| **OPPO Find X9 Ultra** | X9U | **[X9U_006](rebuild/X9U_006/READMEX9U_006.md)** — X96_362 base, burst 32 + 8, skip moving-lens frames, done toast | [X9U handoff](docs/X9U_HANDOFF.md) |
| **vivo X200 Ultra** | X200U | **[V2.6](rebuild/X200U_V2_1/README_X200U_V21.md)** — X96_174 + 281 code, X300 noise defaults, done toast | [X200U handoff](docs/X200U_HANDOFF.md) |

APKs are not stored here. Each build folder has a script that patches the **exact parent APK** (hash-checked) and
prints the SHA-256 of the result; the owner signs the unsigned APK.

## X300 Ultra — what the current build does

Latest state: [447 handoff](docs/X96_447_HANDOFF.md) (447b, JPEG quality / 4:4:4 HEX patches, crash analysis, upgrade ideas); 446c: [446 handoff](docs/X96_446_HANDOFF.md); 444: [444 handoff](docs/X96_444_HANDOFF.md). The older table below is historical context.

| Build | Change | Off switch (empty file in `Download/`) |
|---|---|---|
| **423** | Cleanup: 382 highlight clip, 400 Smart AF diagnostic, 367 tele ISO 800 cap / noise ×0.75, 350/379 DCG brightness and 10 dead opt-ins pinned off | — |
| 422 | DCG ISO from the measured sensor gains: 200 mm no ÷8 (was 3 stops dark), tele / UW DCG top ISO 6400 (main 3200) | `x96_dcg200_422_off.txt`, `x96_dcgtop422_off.txt` |
| 421b | Tele / 200 mm ZSL above viewfinder ISO 3200: ISO 3200 (the 50 MP HAL ceiling) + shutter up to 1/15 s | `x96_zslvf421_tele_off.txt` |
| 420 | Manual shutter / ISO from GCam's controls always win; shutter alone keeps the metered ISO | — |
| 418c | Decision frame before the first cold 50 MP burst: no provider crash after using the stock camera | `x96_dec418_off.txt` |
| 413 | Idle 320×240 YUV companion output (needed by 418c) | `x96_yuv413_off.txt` |
| 412 | Warm same-session shots skip the first-frame wait (~0.5 s faster) | `x96_warm411_off.txt` |
| 404–410 | AF temperature correction, thermal default, 50 MP burst pacing, main AE guard | — |

**LMC settings that belong to it:** tele / 200 mm white level **16000** (clean lamp cores), noise model coefficient
to taste (~0.1). Switch files are read once per app start: **force-stop Xenius** after adding or removing one.
Older features (DCG path, 50 MP modes, noise models, toasts, stall recovery, …) are described in the
[archived README](archive/docs/README_ARCHIVE_2026-12-15.md) and the per-build READMEs.

### 50 MP modes

| Mode | What it is |
|---|---|
| **ER**, **SR** | quad RAW remosaiced to Bayer before GCam |
| **GR3** | quad RAW to GCam, merge 3 |
| **GR1** | quad RAW to GCam's Sabre merge (merge 1) with quad-corrected shaders |

## Key findings (X300 Ultra, measured)

- **Crash after the stock camera:** vivo's HAL keeps the stock camera's full-size / binned choice until a decision
  frame; without one the first 50 MP RDI frames fail and `libvcf_session` aborts the provider. Fixed in 418c.
- **50 MP HAL ceiling:** at most ISO 1600 (main) / 3200 (tele) is delivered on the 50 MP RAW stream.
- **DCG (12 MP):** main / tele / UW run real dual conversion gain (high / low ratio 8), the driver reports 8× the
  requested ISO and ISO = 50 × high gain; high gain tops at 64× main, 128× tele / UW. The 200 mm runs a single gain.
  GCam books analog only up to 32× / 16× / 44×. Details: [DCG findings](docs/X96_DCG_FINDINGS.md).
- **Noise:** clean in practice (owner); calibration [parked](docs/X96_NOISE_PLAN.md).

## Building

```sh
python3 rebuild/X96_423/build423.py XENIUS_X96_422_UNSIGNED.apk XENIUS_X96_423_UNSIGNED.apk   # run in an empty folder
unzip -p XENIUS_X96_423_UNSIGNED.apk classes5.dex > c5.dex && python3 rebuild/X96_423/verify423.py c5.dex
```

- Parent chain for X96: 404 → 406–410 → 411–412 → 413–418c → 420 → 421b (`X96_421`) → 422 → **423**. Each folder:
  build script, `SHA256SUMS.txt`, changed-method listing, host verifier where the logic branches.
- Scripts assert the parent `classes5.dex` hash, edit only `classes5.dex`, compare every unchanged method with the
  parent, and repack with all other APK entries byte-identical. Patches are assembled with `reloc306.py` (insert /
  replace bytecode blocks, new strings allowed, no new methods). Checkers: `tools/dex/` (`tyck`, `outsck`,
  `dexlayck`, `refck`).

## Credits

- **MSL** GCam mod by **Juhana**: its "lens restart mode" (re-initialising the running camera activity after clearing
  GCam's cached back-camera choice) is the idea behind X96's soft lens switch (builds 430–442), which changes lenses
  without killing the app, even while a photo is still processing. Thank you, Juhana.

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | Current handoffs (X96 423, X9U, X200U), DCG findings, noise plan (parked), vivo camera key reference |
| `rebuild/` | Current builds and the parents their scripts need: `X96_382` / `X96_383` (helpers), `X96_404` … `X96_423`, `X9U_006`, `X200U_V2_1` |
| `research/probes/` | Root-only, read-only uprobe tools: sensor gain, DCG (all four rear sensors), `createRdiMap`, crash watcher |
| `research/traces_2026-12-18/` | Raw DCG gain traces behind the findings |
| `tools/` | dex reader and checkers, GCam shot-log decoder, noise analysis |
| `archive/` | Everything superseded: old builds and handoffs (incl. X96 410–420), source zips, old probes, history |
