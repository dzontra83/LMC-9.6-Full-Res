# Xenius Full-Res — LMC 9.6 GCam with full-resolution RAW

GCam **LMC 9.6** patched for phones whose stock driver hides the full sensor from third-party apps: 50 MP quad-sensor
RAW through GCam's HDR+ on every rear lens, plus the 12 MP **DCG** (14-bit) path, with stability, exposure and capture
fixes on top.

> **New chat / new contributor?** Start with the handoff of the phone you work on (table below). Everything older is in
> [`archive/`](archive/) and in the branch `archive-2026-12-18` (the full layout before the first cleanup).

## Current builds

| Phone | Line | Current build | Handoff |
|---|---|---|---|
| **vivo X300 Ultra** (owner's phone) | X96 | **[X96_495](rebuild/X96_495/READMEX96_495.md)** (26 Dec; tested by the owner up to 494: "All good", 495 fixes the one photo without LUT he found and waits for his test) — FILTERS shows the LUT live in the viewfinder, every saved photo gets it, white stays white, every lens keeps its own settings at the start of the app, the 50 MP shutter follows movement, blurred frames stay out of the photo, dark frames for lamps in GR1, one white balance for 50 MP and DCG, the right frame count on every lens, no more black and white patches on bright areas (rare, see [481](rebuild/X96_481/READMEX96_481.md)), GR1 faster than GR3 (merge 2.6 to 3.2 s) without saw tooth, evening and indoor exposure, 50 MP burst has the camera to itself, only the own patcher values per lens | **[X96_451 handoff](docs/X96_451_HANDOFF.md)**, then the notes of each build 458 to 495 |
| **OPPO Find X9 Ultra** | X9U | **[X9U_015](rebuild/X9U_015/READMEX9U_015.md)** — X96_451 + OPPO full res (no DCG), soft lens switch, viewfinder OIS, OPPO session mode 32777 + keys, MSL-like quad merge, 3x noise model (test), faster UW, night HDR+e exposure and tele denoise fixes | [X9U handoff](docs/X9U_HANDOFF.md) |
| **vivo X200 Ultra** | X200U | **[V2.6](rebuild/X200U_V2_1/README_X200U_V21.md)** — X96_174 + 281 code, X300 noise defaults, done toast | [X200U handoff](docs/X200U_HANDOFF.md) |

The black and white patches fixed in X96_481 can still happen in X9U_015 and X200U V2.6: both contain the same highlight stretch.

APKs are not stored here. Each build folder has a script that patches the **exact parent APK** (hash-checked) and
prints the SHA-256 of the result; the owner signs the unsigned APK.

## X300 Ultra — what the current build does

Build **X96_495** (2026-12-26) = 455 + the builds below, each with its own notes in `rebuild/X96_4xx/`:

| Builds | What changed |
|---|---|
| 458, 459, 460 | tele / 200 mm night shutter back to 1/15 s, noise scaling of 456 / 457 dropped; 200 mm recognised; DCG black = the XML's manual black |
| 461 | normal 50 MP shots skip the first-frame wait |
| 462, 465 | 14 mm EV: 0 outside, -0.25 with daylight indoors, -0.5 in lamp light |
| 463, 464 | no crash when the app restarts itself; the running app keeps its profile until it is closed |
| 466, 467 | real ISO in the info of DCG shots; Experimental menu gone, log really on / off |
| 468, 469, 470, 475, 477 | dark rooms and lamps: exposure follows GCam's plan, down to the light of its dark frame; 85 mm brightness (the 85 mm rule of 477 was out in 480 and 481, back in 482) |
| 471, 472 | the 50 MP burst has the camera to itself and counts as GCam's own stills |
| 473 | each lens uses only its own patcher values |
| 476, 477, 478, 479 | GR1 speed: frames go to the graphics chip without GCam's copy; the phone tests eight ways of writing our merge kernel once and uses the fastest right one. 474 and 477 have a saw tooth on this phone, do not use them |
| 481 | black and white patches on bright areas: our own highlight stretch ran backwards when the brightest 0.1 % of a photo was exactly at level 150 or 151 of 255 (1 of 217 photos; any lens, all builds since X96_122) |
| 483, 484, 485 | GR1 in the evening: a few darker frames in the burst, so that lamps keep more texture; own code. 483 never got its reference frame used by GCam, do not use it; 484 ran on the phone, but none of the test photos met its conditions; 485 also covers lamps where GCam plans a dark frame itself, and lit rooms (worked on the phone, but left dots in dark walls: 486). 484 also: HDR+ Enhanced takes the 20 frames that are set. Off: `x96_dark483_off.txt`, `x96_dark485_off.txt` |
| 486 | no dots in dark walls beside lamps; dark frames also in bursts of 8 to 11. Off: `x96_dark486_off.txt` |
| 487, 488 | 50 MP and DCG of one lens share the white balance while the light stays the same. Off: `x96_wb487_off.txt`; only the 85 mm factors: `x96_wb488_off.txt` |
| 489 | GCam and our burst use the same frame count on every lens, also after a fast lens switch; only missing frames are asked for again; a burst with 9 of 10 frames is used as it is (a tester's phone had run out of memory). Off: `x96_mem489_off.txt` |
| 490, 491 | blurred frames stay out of the photo (`x96_blur490_off.txt`); in dim light the 50 MP shutter gets shorter when something moves and longer when all is still, the noise reduction follows (`x96_motion490_off.txt`); clean photos are saved without noise reduction, about 1.2 s faster (`x96_clean490_off.txt`). Do not use 490: it loses DCG photos with lamps, fixed in 491 |
| 492 | LMC's FILTERS button on = the LUT is live in the viewfinder and in the saved photo, off = neither. Off (viewfinder only): `x96_lutview492_off.txt` |
| 493 | LUT files are read correctly up to white; LMC's reader turned white into 247 of 255, in photo and viewfinder. Off: `x96_lutwhite493_off.txt` |
| 494 | every lens reads its own settings while the app starts too; before, the 85 mm in DCG sometimes started with the 35 mm's sensor mode and looked zoomed in, most often after a tap on FILTERS, which restarts the app. Off: `x96_side494_off.txt` |
| 495 | the LUT gets into the photo also when the gallery is opened before the photo is ready (HDR+ Enhanced); LMC gave up after 0.3 s. Off: `x96_lutsave495_off.txt` |

Earlier: 457 = 451 + tele night shutter up to 1/8 s ([452](rebuild/X96_452/READMEX96_452.md)) + 12 MP DCG black levels from dark frames, tele and main ([455](rebuild/X96_455/READMEX96_455.md); 453 / 454 superseded) + tele / 200 mm 50 MP noise model × gain from dark frames ([457](rebuild/X96_457/READMEX96_457.md); 456 superseded). Details: [451 handoff](docs/X96_451_HANDOFF.md); earlier:
[447](docs/X96_447_HANDOFF.md), [446](docs/X96_446_HANDOFF.md), [444](docs/X96_444_HANDOFF.md).

### Capture
- **50 MP quad RAW on every rear lens** (UW 14 mm, main 35 mm, tele 85 mm, 200 mm) through GCam's HDR+, in four modes
  (table below). The owner shoots **GR1**: quad RAW to GCam's Sabre merge with quad-corrected shaders.
- **12 MP DCG** (dual conversion gain, 14-bit) on main / tele / UW, with ISO from the measured sensor gains (422).
- **Night:** DCG night ZSL with 6 fresh frames on main and UW (339); tele and 200 mm use GCam's own count (448,
  after two GCam crashes there). Tele / 200 mm ZSL up to ISO 3200 and **1/8 s** (421b, 452; since 458 back to 1/15 s). Per-shot night snapshot queue (443).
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
python3 rebuild/X96_457/build457.py  XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_457_UNSIGNED.apk   # 456 superseded, 457 not a parent of 458
python3 rebuild/X96_458/build458.py  XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_458_UNSIGNED.apk
python3 rebuild/X96_459/build459.py  XENIUS_X96_458_UNSIGNED.apk XENIUS_X96_459_UNSIGNED.apk
python3 rebuild/X96_460/build460.py  XENIUS_X96_459_UNSIGNED.apk XENIUS_X96_460_UNSIGNED.apk
python3 rebuild/X96_461/build461.py  XENIUS_X96_460_UNSIGNED.apk XENIUS_X96_461_UNSIGNED.apk
python3 rebuild/X96_462/build462.py  XENIUS_X96_461_UNSIGNED.apk XENIUS_X96_462_UNSIGNED.apk
python3 rebuild/X96_463/build463.py  XENIUS_X96_462_UNSIGNED.apk XENIUS_X96_463_UNSIGNED.apk
python3 rebuild/X96_464/build464.py  XENIUS_X96_463_UNSIGNED.apk XENIUS_X96_464_UNSIGNED.apk
python3 rebuild/X96_465/build465.py  XENIUS_X96_464_UNSIGNED.apk XENIUS_X96_465_UNSIGNED.apk
python3 rebuild/X96_466/build466.py  XENIUS_X96_465_UNSIGNED.apk XENIUS_X96_466_UNSIGNED.apk
python3 rebuild/X96_467/build467.py  XENIUS_X96_466_UNSIGNED.apk XENIUS_X96_467_UNSIGNED.apk apktool.jar
python3 rebuild/X96_468/build468.py  XENIUS_X96_467_UNSIGNED.apk XENIUS_X96_468_UNSIGNED.apk apktool.jar
python3 rebuild/X96_469/build469.py  XENIUS_X96_468_UNSIGNED.apk XENIUS_X96_469_UNSIGNED.apk apktool.jar
python3 rebuild/X96_470/build470.py  XENIUS_X96_469_UNSIGNED.apk XENIUS_X96_470_UNSIGNED.apk apktool.jar
python3 rebuild/X96_471/build471.py  XENIUS_X96_470_UNSIGNED.apk XENIUS_X96_471_UNSIGNED.apk apktool.jar
python3 rebuild/X96_472/build472.py  XENIUS_X96_471_UNSIGNED.apk XENIUS_X96_472_UNSIGNED.apk apktool.jar
python3 rebuild/X96_473/build473.py  XENIUS_X96_472_UNSIGNED.apk XENIUS_X96_473_UNSIGNED.apk apktool.jar
python3 rebuild/X96_475/build475.py  XENIUS_X96_473_UNSIGNED.apk XENIUS_X96_475_UNSIGNED.apk apktool.jar
python3 rebuild/X96_476/build476.py  XENIUS_X96_475_UNSIGNED.apk XENIUS_X96_476_UNSIGNED.apk apktool.jar
python3 rebuild/X96_477/build477.py  XENIUS_X96_476_UNSIGNED.apk XENIUS_X96_477_UNSIGNED.apk apktool.jar
python3 rebuild/X96_478/build478.py  XENIUS_X96_477_UNSIGNED.apk XENIUS_X96_478_UNSIGNED.apk apktool.jar
python3 rebuild/X96_479/build479.py  XENIUS_X96_478_UNSIGNED.apk XENIUS_X96_479_UNSIGNED.apk apktool.jar
python3 rebuild/X96_480/build480.py  XENIUS_X96_479_UNSIGNED.apk XENIUS_X96_480_UNSIGNED.apk apktool.jar
python3 rebuild/X96_481/build481.py  XENIUS_X96_480_UNSIGNED.apk XENIUS_X96_481_UNSIGNED.apk apktool.jar
python3 rebuild/X96_482/build482.py  XENIUS_X96_481_UNSIGNED.apk XENIUS_X96_482_UNSIGNED.apk apktool.jar
python3 rebuild/X96_483/build483.py  XENIUS_X96_482_UNSIGNED.apk XENIUS_X96_483_UNSIGNED.apk apktool.jar
python3 rebuild/X96_484/build484.py  XENIUS_X96_483_UNSIGNED.apk XENIUS_X96_484_UNSIGNED.apk apktool.jar
python3 rebuild/X96_485/build485.py  XENIUS_X96_484_UNSIGNED.apk XENIUS_X96_485_UNSIGNED.apk apktool.jar
python3 rebuild/X96_486/build486.py  XENIUS_X96_485_UNSIGNED.apk XENIUS_X96_486_UNSIGNED.apk apktool.jar
python3 rebuild/X96_487/build487.py  XENIUS_X96_486_UNSIGNED.apk XENIUS_X96_487_UNSIGNED.apk apktool.jar
python3 rebuild/X96_488/build488.py  XENIUS_X96_487_UNSIGNED.apk XENIUS_X96_488_UNSIGNED.apk apktool.jar
python3 rebuild/X96_489/build489.py  XENIUS_X96_488_UNSIGNED.apk XENIUS_X96_489_UNSIGNED.apk apktool.jar
python3 rebuild/X96_490/build490.py  XENIUS_X96_489_UNSIGNED.apk XENIUS_X96_490_UNSIGNED.apk apktool.jar   # also clang, ld.lld, llvm-objcopy, readelf
python3 rebuild/X96_491/build491.py  XENIUS_X96_490_UNSIGNED.apk XENIUS_X96_491_UNSIGNED.apk apktool.jar
python3 rebuild/X96_492/build492.py  XENIUS_X96_491_UNSIGNED.apk XENIUS_X96_492_UNSIGNED.apk apktool.jar
python3 rebuild/X96_493/build493.py  XENIUS_X96_492_UNSIGNED.apk XENIUS_X96_493_UNSIGNED.apk apktool.jar
python3 rebuild/X96_494/build494.py  XENIUS_X96_493_UNSIGNED.apk XENIUS_X96_494_UNSIGNED.apk apktool.jar
python3 rebuild/X96_495/build495.py  XENIUS_X96_494_UNSIGNED.apk XENIUS_X96_495_UNSIGNED.apk apktool.jar
```

474 (from 473) is not a parent of any later build, but the scripts of 478 and 479 read its shader text.

- Parent chain for X96: 404 → … → 423 → 424–442 (soft lens switch) → 443 → 444 → 445d → 446c → 448b → 448d → 449 →
  449c → 451 → 452 → 455 → 458 → … → 473 → 475 → … → **495**. Each folder: build script(s), `SHA256SUMS.txt`, patch sources.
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
| `rebuild/` | Current builds and the parents their scripts need: `X96_382` / `X96_383` (helpers), `X96_404` … `X96_495`, `X9U_006` … `X9U_015`, `X200U_V2_1` |
| `research/probes/` | Root-only, read-only uprobe tools: sensor gain, DCG (all four rear sensors), `createRdiMap`, crash watcher |
| `research/x300u_isz_450/` | In-sensor zoom tests 450–450d and the camera characteristics probe (dead end) |
| `research/traces_2026-12-18/` | Raw DCG gain traces behind the findings |
| `tools/` | dex reader and checkers, GCam shot-log decoder, noise analysis |
| `archive/` | Everything superseded: old builds and handoffs (incl. X96 410–420), source zips, old probes, history |
