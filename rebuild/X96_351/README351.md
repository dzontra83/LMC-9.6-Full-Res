# X96_351 — fix of 350: DCG Sabre Brightness check never matched

Exact parent: X96_350 (`079f048f…b651`). Only `classes5.dex` changes (`X96V.pv`, startup marker).

Owner log eede406a (11:5x): every DCG shot logged
`X96_350 SABRE_BRIGHT not written, unexpected code: region:4 addr:… found:C0305FD630102F1E` — nothing was written,
so the brightness seen was the XML's own value (1.5 in the first sessions: `…2F1E`, later 1.0: `…2E1E`).
- `readRegion(addr, 4)` returns the 4 bytes before the address and the 4 bytes at it (`C0305FD6` = `ret`, then the
  patched word).
- The patched word is `fmov s16,#imm` (`30 10 2E 1E` = 1.0, `30 10 2F 1E` = 1.5), not `fmov s3`.

Fix: check found[8..9] == `30` and found[14..15] == `1E`; write byte 0 = `0x30`. Bytes 1–3 as 350
(`10|(n&7)<<5`, `2E+(n>>3)`, `1E`). Verified offline against the logged string. Thresholds unchanged.

`python3 build351.py XENIUS_X96_350_UNSIGNED.apk XENIUS_X96_351_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `8c7375ccabab78ee88cf7f85686d6d22d0d2cf511aa9d03de8656c466d299ef0`
- APK SHA256 `db649a1bf5f289684b58cbb1049b51f069b705261d17fa2a037b89d43120ce32`
Unsigned; the owner signs.
