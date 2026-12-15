# X96_376 (WITHDRAWN) — DCG 12 MP: less Sabre sharpening (main x0.85, tele / TC x0.93)

Exact parent: X96_375 (APK `07654028…06f2`). Only `classes5.dex` changes: `X96V.pv` + the startup marker text.

## Why
Owner 2026-12-15: "main lens is too sharp on DCG main, a tad sharper on tele". Tester's main DCG shot (12 MP HDR+e,
25 frames, Sabre merge, build 374): bright halos on the dark leaf edges against the white wall. Our app never touched
sharpness in 12 MP (`sh219` / `sq217` act only in 50 MP GR1), so it is the lib's Sabre sharpening table (as LMC / the XML
set it).

## Now (on by default)
Every 12 MP DCG still request (`X96V.pv`, before the 350 block) scales that table with X96_217's writer
`X96Cfa187.t(1, milli)`: **main x0.85, tele / TC x0.93**, UW unchanged. The writer always rescales from the original
values (never compounds); `sq217` restores the originals at camera open outside GR1, and 50 MP GR1 keeps its own
x1.05 / x1.025 / x1.00. Off: `x96_dcgsharp376_off.txt` in Download (restart the app).

## Checks
`python3 build376.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_376_UNSIGNED.apk`; every other method equal after string
remapping; classes2 = X96_375's; APK CRC, byte equality, alignment PASS; tyck / outsck / dexlayck / refck 0 (247);
disassembly read.
- classes5 SHA256 `2cf3aebd9e61ac5bc3fb6aa1e28433545f1ae7cbbdff37b7950b26947edbde1b`
- APK SHA256 `943feed73f43f09fde76190f04e362df176f10ac19a80f6ec0f8d90c7d3b6ed6` (unsigned)

## Result (owner, 15 Dec 22:00)
Four main-camera pairs 375 / 376 of the same scenes: edge crispness -19 / +13 / 0 / -2 % (each photo measured on its
own, brightness-normalised) — no consistent change; the write result is not logged. Owner went back to X96_375 and
tunes sharpness in LMC's patcher.
