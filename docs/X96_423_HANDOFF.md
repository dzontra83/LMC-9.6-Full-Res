# X96 (vivo X300 Ultra) handoff — build 423, 2026-12-19

Start here. This replaces the 410 / 412 / 418 / 420 handoffs (now in `archive/docs/`).

## Working rules (owner)

- I build **unsigned** APKs from the exact parent (hash-checked); the owner signs, tests and reports with `x96.txt`,
  JPEGs and, when asked, root traces.
- Temporary KernelSU root is available through LADB **only for measurements**; SELinux stays enforcing, no firmware or
  vendor changes. Everything in the app must work **rootless**.
- Preserve: 404 AF temperature correction, GPU priority, GR1 / GR3, Bento, full-res configuration, 418c crash fix.
- One change per build (or one coherent rule block), each with an off switch where it changes the picture.
- Marker files in `Download/` are read once per process (`flag154`, cached): **force-stop Xenius** after changing them.

## Current build: 423

Chain: 410 → 411/412 → 413–418c → 420 → 421b → 422 → **423** (`rebuild/X96_*`, every folder has its build script,
`SHA256SUMS.txt`, changed-method listing and a host verifier). APK `bc08044d…`, classes5 `8886f36f…`.

| Build | What | Off switch |
|---|---|---|
| 423 | Cleanup: 382 highlight clip + pink check, 400 Smart AF diagnostic, 367 tele HDR+e ISO 800 cap + noise ×0.75, 350/379 DCG Sabre brightness and 10 dead opt-ins pinned off inside `flag154` (no bytecode deleted). 209 kept on purpose. | — |
| 422 | DCG still ISO from measured gains: 200 mm no ÷8 (was 3 stops dark); tele / UW DCG top driver ISO 6400 (main 3200) | `x96_dcg200_422_off.txt`, `x96_dcgtop422_off.txt` |
| 421b | Tele / 200 mm ZSL with viewfinder ISO > 3200: ISO 3200 (50 MP HAL ceiling) + shutter up to 1/15 s; main as 420 | `x96_zslvf421_tele_off.txt` |
| 420 | Manual shutter / ISO from GCam's controls always win; shutter alone keeps the metered ISO (intended) | — |
| 418c | Decision frame (YUV companion + `com.vivo.current_ui_module` 74) before the first cold 50 MP burst: fixes the provider crash after using the stock camera | `x96_dec418_off.txt` |
| 413 | Idle 320×240 YUV companion output (needed by 418c) | `x96_yuv413_off.txt` |
| 412 | Warm same-session shots skip the 329 first-frame wait | `x96_warm411_off.txt` |

**Owner's LMC settings that are part of the result:** tele / 200 mm white level **16000** (replaces 382; at 16383 lamp
cores turn lavender), noise model coefficient ~0.1 (owner's taste; DCG noise comes from this LMC model).

## Settled facts (measured)

**Crash after the stock camera (fixed in 418c).** vivo's HAL keeps the stock camera's last full-size / binned choice
until a decision frame. Without it `libvcf_session` gets BUFFER_ERROR on the first 50 MP RDI frames
(`createRdiMap` rc=2) and `buildOLInfo` aborts the provider. RawR and Xenius-after-Xenius never crash.

**50 MP RAW stream (HAL ceiling, 421 test).** The driver delivers at most **ISO 1600 main / 3200 tele** in 50 MP,
whatever is requested; the 12 MP viewfinder runs higher. Above that Xenius' post-RAW boost / GCam digital gain fill in.

**12 MP DCG (root uprobes in the sensor libs, `docs/X96_DCG_FINDINGS.md`).**

| Lens | DCG | Driver ISO vs request | High-gain top |
|---|---|---|---|
| Main IMX09E | yes, high/low ratio 8 | ×8 | 64× = ISO 3200 |
| Tele S5KHPE | yes, ratio 8 up to 64×; above, low gain stays ~21× | ×8 | 128× = ISO 6400 |
| UW IMX06C | yes, ratio 8 | ×8 | 128× = ISO 6400 |
| 200 mm S5KHPE ext | **no, single gain** | ×1 | 128× |

Reported ISO = 50 × high gain. Above the analog top the driver only adds ISP gain after the RAW (2× on every main / UW
DCG frame, up to 236× on the night viewfinder). GCam books analog only up to 32× main / 16× tele / 44× UW.

**Stock Pro (non-DCG) gain:** analog = ISO ÷ 100 on main and tele, ISO 50 = ISO 100 (1×); main analog tops at 91×.

**Noise:** parked (owner: 50 MP and DCG shots are clean). Reopen only if shadows get blotchy or textures waxy at 100 %.
Tools: `tools/analysis/noise/noise_vs_gain.py` (per-frame gain + S/O from GCam JPEGs), `iso_series_fit.py` (50 MP dumps).

## Open items (none urgent)

- 12 MP RAW dump does not exist (`dump214` is only on the 50 MP path): needed only if the DCG noise model is reopened.
- Tele DCG between 64× and 128×: ratio drops to ~6; watch image quality of tele night HDR+e at ISO 3200–6400.
- 209 still moves ISO above main 1600 / tele 800 into a longer shutter (same exposure, more light). Tele 800 could be
  raised to 3200 if tele ZSL / HDR+e shows motion blur in mid light.
- The 336 log line still says `-> 3200` on tele / UW (the `X96_422` line after it is right).

## Root measurement tools (`research/probes/`)

`X96_Gain_Probe.sh` (main / tele gain registers), `X96_DCG_Probe_v3.sh` (main, tele, 200 mm, UW incl. DCG high / low
gain), `X96_Rdi_Probe.sh` (createRdiMap), `X96_CrashWatch.sh` (provider deaths / tombstones). All read-only uprobes,
check the vendor lib SHA-256 before probing, clean up after themselves. Raw traces of 2026-12-18: `research/traces_2026-12-18/`.
