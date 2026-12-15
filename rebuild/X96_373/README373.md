# X96_373 — DCG Sabre Brightness boost (350) off by default

Exact parent: X96_372 (APK `6cc24c89…bb46`). Only `classes5.dex` changes: `X96V.pv` + the startup marker text.

Owner 2026-12-15: "I don't like sabre brightness, it overbrights the picture". X96_350–352 raised GCam's Sabre
Brightness on DCG stills at night: viewfinder ISO 1600 → 3200 took main from 1.0 to 1.25 and tele / TC to 1.5, written
into libgcastartup (`fmov s3`). Now nothing is written: the library's 1.0, or LMC's own Exposure → Sabre Brightness
setting, applies. Non-DCG and 50 MP were never touched.

- Back on: `x96_sabrebright350_on.txt` in Download (restart the app). Log then shows `X96_350 SABRE_BRIGHT …` again.

Change: before `X96V.pv` pc 788 (start of the 350 block, which ends at the DCG log line, pc 1224):
`if (!flag154("x96_sabrebright350_on.txt")) goto 1224` (v5 is written before it is read inside the block).

Checks: `python3 build373.py XENIUS_X96_372_UNSIGNED.apk XENIUS_X96_373_UNSIGNED.apk`; every other method equal after
string remapping; APK CRC, byte equality, alignment PASS; tyck / outsck / dexlayck / refck 0 problems (247 methods);
disassembly read.
- classes5 SHA256 `14cfa7e47947395419ac4cb7079ee168338ccb6b3bbf0696ebf11211a7d479b7`
- APK SHA256 `34a2f3875401c36bc88fc7f0094d6ef64f034031220f677079e3efae78ee8aeb` (unsigned)
