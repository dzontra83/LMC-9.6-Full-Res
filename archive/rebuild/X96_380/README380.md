# X96_380 — main 50 MP HDR+e −0.3 EV

> **Dropped (16 Dec 09:07):** no −0.3 EV in daylight (GCam re-meters and brightens back). Replaced by
> [X96_381](../X96_381/README381.md), built on X96_379.

Exact parent: **X96_379** (`dca0d85b…f488`). Only `classes5.dex` changes: `acquire.apply` + startup marker.
Includes 375 (DCG driver black), 378 (motion profile) and 379 (tele 50 MP low light, DCG tele 1.75).

Owner 16 Dec 09:04: "set also −EV 0.3 to HDR+e on main" (main 50 MP HDR+e brighter than DCG main).

`acquire.apply`, FM_MATCH branch (50 MP frames only), right after 379's tele block: HDR+e (`he()`), camera 3 (main),
no `x96_mainev380_off.txt` → the frame gain GCam sees × **1.2311** (2^0.3). GCam brightens less: about −0.3 EV in
every light (in the 08:02 shot its extra digital gain drops from 1.275× to about 1.04×). RAW and capture unchanged;
GCam also rates the scene a little darker and may denoise a little more. Main ZSL, DCG, UW, tele unchanged.
Log: `X96_380 MAIN50 HDR+e -0.3 EV: frame gain x1.2311 for GCam, ratio -> …`.
Watch: GCam warns when a frame's gain is above its tuning maximum (102); it only warned before (e.g. 106.5 on one frame).

## Build and checks
`python3 build380.py XENIUS_X96_379_UNSIGNED.apk XENIUS_X96_380_UNSIGNED.apk`
- Asserts the 379 words at the insertion point; every other method equal after string remapping; branches land on
  instructions (379's exits to the old pc 2103 now enter this block); APK CRC, byte equality, alignment PASS.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods). Disassembly read.
- classes5 SHA256 `cb45b0a4c80e44079e415814b4e1e827a0995b0d0618f0f6861908cb4422eee6`
- APK SHA256 `3712faecaf2fe100d2046a274e7c51c5249745c23d1c4bb199b9d7647dd59468` (unsigned)
