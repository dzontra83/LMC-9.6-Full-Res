# X96_381 — main 50 MP HDR+e −0.3 EV (GCam's own exposure value)

Exact parent: **X96_379** (`dca0d85b…f488`); **X96_380 is dropped**. Only `classes5.dex` changes: `acquire.apply` +
startup marker. Includes 375, 378 and 379.

## Why not 380
Owner 09:07 (log 5d2b8793): "It wasn't −0.3 EV". The log shows 380 ran (`X96_380 MAIN50 … ratio -> 1.2311` on every
frame of a daylight shot), but raising the frame gain GCam sees does not darken a normal shot: GCam re-meters on the
base frame (scene brightness = pixels / reported exposure) and brightens back to its target. Only a shot that hits
GCam's brightening limit (night) would have changed.

## Change
The AeShotParams float site in `acquire.apply` (GCam's exposure value; X96_230 ZSL offsets, X96_281 HDR+e lamp −1.3,
50 MP only). In HDR+e it ran `ev278(0)` and added nothing without a lamp. Now, before pc 1051: main (X96ID 3), no
`x96_mainev381_off.txt`, no lamp offset → **−0.3 EV** added to GCam's value (like moving GCam's slider by −0.3: GCam
plans and renders for it). With a lamp in view: unchanged (−1.3). Tele, UW, ZSL and DCG unchanged.
Log when it changes: `X96_230/231 ZSL EV offset (main 3 / tele 5) x100=-30 viewfinder TET=0 ns*ISO, shot EV=…`
(TET 0 = HDR+e).

## Build and checks
`python3 build381.py XENIUS_X96_379_UNSIGNED.apk XENIUS_X96_381_UNSIGNED.apk`
- Asserts the original words around the site (ev278 call, the 0 check, the −0.3 constant, pc 1187); every other method
  equal after string remapping; branches land on instructions; APK CRC, byte equality, alignment PASS.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods). Disassembly read.
- classes5 SHA256 `c6cbf88079c7278b548f601155a659cda49339091f0d2104c166b8d2044f6707`
- APK SHA256 `dd6b94eecf0ee71adba310b0bd8306b6487354c9f06527dd6bbf64c5ca84d234` (unsigned)
