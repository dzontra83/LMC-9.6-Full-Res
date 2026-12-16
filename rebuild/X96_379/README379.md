# X96_379 — tele 50 MP HDR+e brighter in low light; DCG tele Sabre Brightness 1.75

Exact parent: **X96_378** (`4c3021b3…6ce3`). Only `classes5.dex` changes: `acquire.apply`, `X96V.pv` + startup marker.
Includes everything of 375 (DCG driver black) and 378 (motion profile).

## Why (owner 16 Dec 08:54, log x96 (5), shots 08:02–08:04, RawR tele reference 08:05)
- The log's startup marker ends at **X96_374**: the phone ran 374 for these shots, so DCG frames had black 1024
  (no 375). Install 379 (or 378).
- **Tele 50 MP too dark.** The 50 MP frames really were 200 ms ISO 800 (367). GCam's frame metadata keeps its own
  still's exposure (80 ms) with the gain scaled to the same ET × ISO (X96_148 / X96_103). GCam limits its brightening to
  frame ET × `max_overall_gain` (102) = 80 × 102 = 8160 ms, and its report says: *Desired short TET 14897.81 ms …
  clamped to 8159.99 ms. Image may look 45% darker than intended.*
- **DCG tele a bit dark**: 350 gave Sabre Brightness 1.5 (`+8/16`).

## 1. Tele 50 MP HDR+e, low light (off: `x96_tele50379_off.txt`)
`acquire.apply`, FM_MATCH branch, before the ratio is applied (pc 2023): HDR+e (`he()`), 50 MP frame ISO ≥ 800,
camera 5 or 9 → ratio × **0.55**. GCam sees 0.55× the gain, so its limit allows up to 1.8× more brightening (about
+0.85 EV in the 08:03 shot). The RAW and the capture are unchanged. GCam also judges the scene brighter, so it denoises
a little less (lower gain tables). Main / UW / daylight tele (ISO < 800) unchanged.
Log: `X96_379 TELE50 low light: frame gain x0.55 for GCam (brightening limit), ratio -> …`.

## 2. DCG tele / TC Sabre Brightness 1.75 (back to 1.5: `x96_dcgtele379_off.txt`)
350's tele step count 8 → **12** (`fmov s3, #1.75` at viewfinder ISO ≥ 3200, scaled from ISO 1600 like before). Main
stays 1.25. Log as before: `X96_350 SABRE_BRIGHT id=5 +12/16 …`.

## Main 50 MP brighter / cooler than DCG main (no build)
Same scene, 08:02 vs 08:04: main 50 MP ≈ 1 EV brighter in the sky than DCG main, and DCG is warmer (sky R/B 0.48 vs
0.36). Part of it is GCam itself: it rates DCG scenes ~8× darker (0.19 lux vs 2 lux for 50 MP; the DCG gain metadata is
×8), so DCG gets its darker, warmer night rendering. Set it in the Fullres XML (main): exposure compensation about
−0.7 EV and a warmer white balance. If that is not enough, a build can darken main 50 MP only in low light.

## Build and checks
`python3 build379.py XENIUS_X96_378_UNSIGNED.apk XENIUS_X96_379_UNSIGNED.apk`
- Asserts the original words at both places; every other method equal after string remapping; branches land on
  instructions; APK CRC, byte equality, alignment PASS (2564 entries).
- tyck / outsck / dexlayck / refck: 0 problems (247 methods). Disassembly read (registers v0–v3 free at the apply
  insertion; pv block runs for every path into the old pc 943, changes n only when it is 12 and the off file exists).
- classes5 SHA256 `35edf25481f62f6f5cec45bd8921f6a18ca7c8b38f059869d01be65c4184db43`
- APK SHA256 `dca0d85b30c91aa0eaa8d48be4716224c98443fc16f76101a00f10a8c313f488` (unsigned)
