# X96_354 — DCG night "6 frames" only for ZSL, not HDR+e

Exact parent: X96_353 (`a40cb9a2…4f92`). Only `classes5.dex` changes (`acquire.apply`, startup marker).

Owner 16:32: DCG HDR+e had only 6 frames. Log 88ac88c6: each DCG night HDR+e shot logged
`X96_076 GCam HDR+ max payload frames = -1 -> X96_339 DCG night ZSL: 6`, then `PLAN_VECTOR frames=6`.
GCam's `-1` means HDR+e (LMC's own HDR+e count); 339's test "value < 6" also matched `-1`.

Fix: `if-lez` on GCam's value before the 339 checks → 339 only raises ZSL's 1–5 fresh frames to 6; HDR+e (`-1`/0)
keeps GCam's / LMC's count. Expected: DCG night HDR+e log shows `max payload frames = -1` without the 339 suffix and
PLAN_VECTOR with the LMC HDR+e count; DCG night ZSL still `= 2 -> X96_339 DCG night ZSL: 6`.

`python3 build354.py XENIUS_X96_353_UNSIGNED.apk XENIUS_X96_354_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `8538706bb9cc9e32ea6b817eff949c109e984b4e5f723c05ddc4e0552ab177dd`
- APK SHA256 `92661dadc17d3dcd3cd0c400ddb492b23b0798e63a1d187f3cb214fb81fdcbb7`
Unsigned; the owner signs.
