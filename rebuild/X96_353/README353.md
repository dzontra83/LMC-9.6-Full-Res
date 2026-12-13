# X96_353 — DCG defringe (default on, DCG only)

Exact parent: X96_352 (`a5c56801…cd4f`). Only `classes5.dex` changes (`acquire.rg`, startup marker).

Owner 11:23 / 12:07: magenta fringes on main DCG next to bright windows; "Just do it for DCG".
`acquire.rg` (9.6's final RGB image) calls libtbin `rgb_run` (N.y) with strength 0 (defringe off since 245; highlight
stretch / 268 tint only). In a DCG session (System property `X96DCG339` = camera id, set by pv from the request's
`vivo.control.forceSensorMode`; `-` otherwise) the strength gets `| 2` = the X96_117 defringe: in the edge band next to
highlights, chroma pulled to its 5×5 median, purple / green pulled to grey (half-resolution work, ~0.3 s at 12 MP).
Non-DCG 12 MP / 50 MP unchanged. Lib unchanged (libtbin 133ede3d…).

Log: `X96_353 DCG defringe s=2 camera 3`, then `X96_123 final RGB: defringe s=0 cells=<n>` (the "s=0" text is old;
cells > 0 = pixels changed).

`python3 build353.py XENIUS_X96_352_UNSIGNED.apk XENIUS_X96_353_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `cc39bc1767c3c1777dcf7bf2bad43ff4cff8c4ae2875f4d493b12dd73e75ee34`
- APK SHA256 `a40cb9a27564999622e2b2e9d35af1765b7e83fcb862105b4a74749f60cd4f92`
Unsigned; the owner signs.
