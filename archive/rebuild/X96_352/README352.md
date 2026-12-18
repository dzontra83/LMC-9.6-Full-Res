# X96_352 — fix of 351: SIGILL after the Sabre Brightness write

Exact parent: X96_351 (`db649a1b…ce32`). Only `classes5.dex` changes (`X96V.pv`, startup marker).

Owner 12:02: crashes (tombstones 14775 / 15395: SIGILL ILL_ILLOPC, `libgcastartup.so` map offset 0x3883000 + rel pc
0x958 = 0x3883958, the patched address), right after `X96_350 SABRE_BRIGHT id=3 +0/16 …`.

Cause (my error in 351): the instruction is `fmov s3,#1.0` = bytes `03 10 2E 1E` (objdump of the APK's libgcastartup:
`3883958: 1e2e1003 fmov s3, #1.0`, preceded by `ret`). LMC's readRegion prints each byte with `%X` padded on the right,
so 0x03 appears as `30` (and 0xC0 as `C0`). 351's check (rendered `30` at found[8..9], `1E` at found[14..15]) is
correct, but it wrote byte 0 = 0x30 → illegal instruction. 352 writes 0x03.

Verified with llvm-mc: n=0 `03 10 2e 1e` = fmov s3,#1.0; n=4 `03 90 2e 1e` = #1.25; n=8 `03 10 2f 1e` = #1.5.

`python3 build352.py XENIUS_X96_351_UNSIGNED.apk XENIUS_X96_352_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal.
- classes5 SHA256 `9815c796e70c668fb40c172a4a4a1b89ffd661b9252f6e8a15ffc1e8b2d9c519`
- APK SHA256 `a5c568010f4b148e6e256de7ab7e3a690e948cc41d41b49e492de114e111cd4f`
Unsigned; the owner signs.
