# X96_365 — "Captured - you can move the phone" toast

Exact parent: **X96_364** (`2a4ba644…0d0a7a`, classes5 `950cfb2b…`). Only `classes5.dex` changes (`next150`, `run`).

When GCam has been handed every 50 MP frame it needs for the shot, a toast says **Captured - you can move the phone**.
- Need: HDR+ Enhanced = `X96PSZ` (GCam's payload plan); HDR+ / ZSL = LMC ZSL frames + 2 (cap 28), the same numbers
  358 logs as `GCam needs N`. `next150` counts the frames it hands to GCam per shot (generation).
- At the last one it posts a fresh `Lacquire;` to the main looper (`Handler.postDelayed` by reflection, as the X96_310 AE
  guard posts itself); `acquire.run()` shows the toast (long) only for that case (`ae309View` null + marker set).
  No new method ids. Log: `X96_365 all frames GCam needs are in: done toast posted`.
- Off: `Download/x96_donetoast365_off.txt`. If GCam gets fewer frames (a fallback kept its own frame), no toast.
Code in `toast365.py`, shared with X9U_006.

`python3 build365.py XENIUS_X96_364_UNSIGNED.apk XENIUS_X96_365_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); only next150, run and the startup marker differ; read.
- classes5 SHA256 `e93d5fdf2191032f0768654f63699ac1d0ddf8c93fbbb20dcfa304b9d5413a22`
- APK SHA256 `d36bd825cb7ba7352af119b2ff80ef5e49bd4773cc479a9ed3206ec8d630b851`
- Sign with `apksigner … --alignment-preserved true`.
