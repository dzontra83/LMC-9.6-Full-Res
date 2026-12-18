# X96_350 — DCG Sabre Brightness by light: main up to 1.25, tele / TC up to 1.5

Exact parent: X96_349 (`b01a5101…85d4`). Only `classes5.dex` changes (`X96V.pv`, startup marker). Default on.
Set LMC Exposure → Sabre Brightness back to 1.0 in the DCG XML.

At every DCG still request (pv, after the 335 ISO fix):
| viewfinder ISO (delivered, X96VISO) | main (3) | tele (5) / TC (9) | UW / other |
|---|---|---|---|
| ≤ 1600 | 1.0 | 1.0 | 1.0 |
| 1600 – 3200 | 1.0 + n/16, n = 4·(ISO−1600)/1600 | n = 8·(ISO−1600)/1600 | 1.0 |
| ≥ 3200 | 1.25 | 1.5 | 1.0 |

Written only when the step changes (System property `X96SB350`), with LMC's own writer, the way X96_076 `dg` reads:
lib base from `/proc/self/maps`, address = base + `RamPatcher$1.adr_SabreBrightness`, blank RamPatcher via
`Unsafe.allocateInstance`, `readRegion(addr, 4)` must show an `fmov s3` (byte 0 `03`, byte 3 `1E`), then
`setBytes(addr, {03, 10|(n&7)<<5, 2E+(n>>3), 1E})` (`fmov s3,#(1 + n/16)`). Non-DCG / 50 MP untouched.

Log: `X96_350 SABRE_BRIGHT id=5 +8/16 was region:4 addr:… found:03102E1E…` (or `… not written, unexpected code: …`).
Risk: if the CPU keeps the old instruction cached, a change may apply one shot late; the log shows what was written.

`python3 build350.py XENIUS_X96_349_UNSIGNED.apk XENIUS_X96_350_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `963875a8ac88be8c2aeadd7a751761c7c51b795e343c6d8879df0458d4cce7e6`
- APK SHA256 `079f048fb6ba7a11d1ad8992fbac26794f8afc2f3c28a8099367adc1a49cb651`
Unsigned; the owner signs.
