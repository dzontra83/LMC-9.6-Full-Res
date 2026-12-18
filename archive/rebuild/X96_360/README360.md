# X96_360 — last ZSL noise-model cuts removed on every lens

Exact parent: X96_359 (`e75f34e7…17a3`). Only `classes5.dex` changes (`acquire.apply`, startup marker).

Owner 2026-12-14: "Remove for all lenses". Below requested ISO 800, ZSL still scaled GCam's noise profile:
- **154**: S ×0.38, O ×0.22 — GR3 / ER on every lens, and tele / UW in GR1 (seen in the 11:10–11:24 tele log);
- **346**: S ×0.65, O ×0.60 — main camera in GR1.

360 sets all four factors to 1.0 (`const-wide` at apply pc 3158 / 3165 / 3188 / 3195; the GR1 noise log values at
3525 / 3530 too). The log line is now `X96_360 ZSL noise cut removed (154 / 346): S x1.0 O x1.0`.

Noise cuts now: 267 off (357), 243 off (357), 154 / 346 removed (360), ISO ≥ 800 stock (211). Still active: 242
(HDR+e night ×0.5). Noise strength comes only from the LMC XML (Grain Intensity / Shadow Cleanliness / Dynamic ISO);
with the same XML values denoising is stronger than in 359, so Grain / Shadow can likely come down (~1.0–1.2).
No switch to bring 154 / 346 back (owner asked for removal); use 359 to compare.

`python3 build360.py XENIUS_X96_359_UNSIGNED.apk XENIUS_X96_360_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems; only `apply` (+ marker) changed; disassembly of all six sites read.
- classes5 SHA256 `b39234ae943444f9b0ae3c4df24849e47b97a920359a478b48e536489ac7f217`
- APK SHA256 `aa1554a77f346d92f709f3b2bfbc4f5b9c4dc1444d6503dd00bb292c9bac3759`
- Sign with `apksigner … --alignment-preserved true`.
