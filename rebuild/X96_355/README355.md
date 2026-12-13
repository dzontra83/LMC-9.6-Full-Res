# X96_355 — 12 MP HDR+e uses LMC's HDR+e frame count, no limit

Exact parent: X96_354 (`92661dad…bcb7`). Only `classes5.dex` changes (`acquire.apply`, startup marker).

Owner 16:37 (log d9e130e7): after 354, DCG HDR+e planned 11 frames (`max payload frames = -1`, PLAN_VECTOR 11):
with -1 GCam picks its own count, not LMC's HDR+e frames. "Disable the limit for 12mp, everywhere."

At GCam's `max_hdr_plus_burst_frame_count` read: 12 MP (`on()` false) + HDR+e (`he()`) → LMC's HDR+e frame count
(`mod.add.setHDRFcount()`), returned as is: no 25/30 cap, no 260 memory cut, no long-exposure 6, no 339.
Log: `X96_076 GCam HDR+ max payload frames = -1 -> 12 MP HDR+e: N (LMC HDR+e frames, no limit)`.
12 MP ZSL (incl. 339's DCG night 6) and 50 MP unchanged.

`python3 build355.py XENIUS_X96_354_UNSIGNED.apk XENIUS_X96_355_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `9c47cdc92f092bfb9c9a4426e09a4b616a0dd47ed44340381081acfb68d2d966`
- APK SHA256 `f36c104bf6c0c941009426221364d734a8099513ea1d9eb0fb59980e2c6f0372`
Unsigned; the owner signs.
