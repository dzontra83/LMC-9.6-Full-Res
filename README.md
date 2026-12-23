# Xenius Full-Res — LMC 9.6 GCam with full-resolution RAW

GCam **LMC 9.6** patched for phones whose stock driver hides the full sensor from third-party apps: 50 MP quad-sensor
RAW through GCam's HDR+ on every rear lens, plus the 12 MP **DCG** (14-bit) path, with stability, exposure and capture
fixes on top.

> **New chat / new contributor?** Start with the handoff of the phone you work on (table below). Everything older is in
> [`archive/`](archive/) and in the branch `archive-2026-12-18` (the full layout before the first cleanup).

## Current builds

| Phone | Line | Current build | Handoff |
|---|---|---|---|
| **vivo X300 Ultra** (owner's phone) | X96 | **[X96_457](rebuild/X96_457/READMEX96_457.md)** — per-lens static metadata (pink fix), LMC JPG switch kept off, tele ZSL crash fix, lens-switching zoom, onStop logging, tele night shutter up to 1/8 s, DCG black level fix, tele / 200 mm 50 MP noise model follows the gain | **[X96_451 handoff](docs/X96_451_HANDOFF.md)** |
| **OPPO Find X9 Ultra** | X9U | **[X9U_015](rebuild/X9U_015/READMEX9U_015.md)** — X96_451 + OPPO full res (no DCG), soft lens switch, viewfinder OIS, OPPO session mode 32777 + keys, MSL-like quad merge, 3x noise model (test), faster UW, night HDR+e exposure and tele denoise fixes | [X9U handoff](docs/X9U_HANDOFF.md) |
| **vivo X200 Ultra** | X200U | **[V2.6](rebuild/X200U_V2_1/README_X200U_V21.md)** — X96_174 + 281 code, X300 noise defaults, done toast | [X200U handoff](docs/X200U_HANDOFF.md) |

APKs are not stored here. Each build folder has a script that patches the **exact parent APK** (hash-checked) and
prints the SHA-256 of the result; the owner signs the unsigned APK.

## X300 Ultra — what the current build does

Build **X96_457** (2026-12-23) = 451 + tele night shutter up to 1/8 s ([452](rebuild/X96_452/READMEX96_452.md)) + 12 MP DCG black levels from dark frames, tele and main ([455](rebuild/X96_455/READMEX96_455.md); 453 / 454 superseded) + tele / 200 mm 50 MP noise model × gain from dark frames ([457](rebuild/X96_457/READMEX96_457.md); 456 superseded). Details: [451 handoff](docs/X96_451_HANDOFF.md); earlier:
[447](docs/X96_447_HANDOFF.md), [446](docs/X96_446_HANDOFF.md), [444](docs/X96_444_HANDOFF.md).

### Capture
- **50 MP quad RAW on every rear lens** (UW 14 mm, main 35 mm, tele 85 mm, 200 mm) through GCam's HDR+, in four modes
  (table below). The owner shoots **GR1**: quad RAW to GCam's Sabre merge with quad-corrected shaders.
- **12 MP DCG** (dual conversion gain, 14-bit) on main / tele / UW, with ISO from the measured sensor gains (422).
- **Night:** DCG night ZSL with 6 fresh frames on main and UW (339); tele and 200 mm use GCam's own count (448,
  after two GCam crashes there). Tele / 200 mm ZSL up to ISO 3200 and **1/8 s** (421b, 452; back to 1/15 s: `x96_tele452_off.txt`). Per-shot night snapshot queue (443).
- **Manual** shutter / ISO always win over the auto limits (420). AF temperature correction (404).

### Lenses
- **Soft lens switch:** lenses change without restarting the app, even while a photo is processing (430–442;
  idea from MSL by Juhana). Each lens gets its own white level, AWB table and GR/GB from LMC (**448d**, the pink fix).
- **Zoom chain** (449c): pinch or slide past ~2.5× on UW → main, past ~2.43× on main → tele; pinch out at 1.0× (or
  hold the slider at its left end) → the lens below. Each step is a lens switch with a short glitch, not logical-camera
  zoom. 200 mm and front are left alone. Two-finger gestures no longer open LMC's swipe menus.
- **Ultra-wide distortion correction** with vivo's factory calibration on the final image, 12 MP and 50 MP (445d).
- **Front camera:** 12 MP with the main profile; the app restarts when the profile changes (446c).

### Stability
- No provider crash after the stock camera (418c decision frame + 413 companion stream); faster warm shots (412).
- LMC's **JPG Uncompressed** switch is kept off (448b): its scale-0 JPEG patch turns highlights pink. JPEG quality
  and 4:4:4 are set with LMC HEX Manual instead (owner's values in the [447 handoff](docs/X96_447_HANDOFF.md)).
- onStop reason logging (451, diagnostic only; `X96_451 stop:` in the log).

### Off switches (empty file in `Download/`, then force-stop Xenius)

| File | Turns off / on |
|---|---|
| `x96_zoom449_off.txt` | zoom chain off |
| `x96_sm448d_off.txt` | per-lens static metadata off (start lens's data for all, the old pink behaviour) |
| `x96_jpg448b_off.txt` | LMC's JPG Uncompressed switch handed back to LMC |
| `x96_tele339_on.txt` / `x96_dcgzsl339_off.txt` | 6-frame DCG night ZSL on tele / 200 mm too / off on every lens |
| `x96_dcg200_422_off.txt`, `x96_dcgtop422_off.txt` | 422 DCG ISO changes |
| `x96_zslvf421_tele_off.txt`, `x96_dec418_off.txt`, `x96_yuv413_off.txt`, `x96_warm411_off.txt` | 421b, 418c, 413, 412 |

**LMC settings that belong to it:** tele / 200 mm white level **16000** (clean lamp cores), noise model coefficient
to taste (~0.1). Older features (noise models, toasts, stall recovery, …) are described in the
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
- **Pink after a lens switch:** GCam builds every camera's static metadata once at app start with the start lens's
  LMC data; fixed per lens in 448d.
- **Sensors / speed:** main and tele are 200 MP (16320×12256 / 16320×12288) read 2×2-binned to 50 MP; the UW 50 MP
  sensor runs 33 ms per frame, the HAL hands frames over in batches. A whole 50 MP shot: UW 2.7 s, main 2.25 s, tele 2.4 s.
- **In-sensor zoom on 50 MP:** not possible with `forceSensorMode` (the 50 MP path overrides it):
  [research note](research/x300u_isz_450/README.md).
- **Noise:** clean in practice (owner); calibration [parked](docs/X96_NOISE_PLAN.md).

## Building

From the repository root, with the exact unsigned 446c APK (each script checks its parent's hashes):

```sh
python3 rebuild/X96_448/build448b.py XENIUS_X96_446c_UNSIGNED.apk XENIUS_X96_448b_UNSIGNED.apk
python3 rebuild/X96_448/build448d.py XENIUS_X96_448b_UNSIGNED.apk XENIUS_X96_448d_UNSIGNED.apk
python3 rebuild/X96_449/build449.py  XENIUS_X96_448d_UNSIGNED.apk XENIUS_X96_449_UNSIGNED.apk
python3 rebuild/X96_449/build449c.py XENIUS_X96_449_UNSIGNED.apk  XENIUS_X96_449c_UNSIGNED.apk
python3 rebuild/X96_451/build451.py  XENIUS_X96_449c_UNSIGNED.apk XENIUS_X96_451_UNSIGNED.apk
python3 rebuild/X96_452/build452.py  XENIUS_X96_451_UNSIGNED.apk XENIUS_X96_452_UNSIGNED.apk
python3 rebuild/X96_455/build455.py  XENIUS_X96_452_UNSIGNED.apk XENIUS_X96_455_UNSIGNED.apk   # 453 / 454 superseded
python3 rebuild/X96_457/build457.py  XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_457_UNSIGNED.apk   # 456 superseded
```

- Parent chain for X96: 404 → … → 423 → 424–442 (soft lens switch) → 443 → 444 → 445d → 446c → 448b → 448d → 449 →
  449c → **451**. Each folder: build script(s), `SHA256SUMS.txt`, patch sources.
- Scripts assert the parent dex hashes, compare every unchanged method with the parent, and repack with all other APK
  entries byte-identical. Existing code is patched with `reloc306.py` (insert / replace bytecode blocks); new classes
  (`classes8.dex`: zoom chain) are generated with `tools/dex/xasm.py`. Checkers: `tools/dex/` (`tyck`, `outsck`,
  `dexlayck`, `refck`).

## Credits

- **MSL** GCam mod by **Juhana**: its "lens restart mode" (re-initialising the running camera activity after clearing
  GCam's cached back-camera choice) is the idea behind X96's soft lens switch (builds 430–442), which changes lenses
  without killing the app, even while a photo is still processing. Thank you, Juhana.

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | Handoffs (X96 423 … 451, X9U, X200U), DCG findings, noise plan (parked), vivo camera key reference |
| `rebuild/` | Current builds and the parents their scripts need: `X96_382` / `X96_383` (helpers), `X96_404` … `X96_451`, `X9U_006` … `X9U_015`, `X200U_V2_1` |
| `research/probes/` | Root-only, read-only uprobe tools: sensor gain, DCG (all four rear sensors), `createRdiMap`, crash watcher |
| `research/x300u_isz_450/` | In-sensor zoom tests 450–450d and the camera characteristics probe (dead end) |
| `research/traces_2026-12-18/` | Raw DCG gain traces behind the findings |
| `tools/` | dex reader and checkers, GCam shot-log decoder, noise analysis |
| `archive/` | Everything superseded: old builds and handoffs (incl. X96 410–420), source zips, old probes, history |
