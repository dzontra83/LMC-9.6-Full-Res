# X96_374 — DCG 12 MP keeps GCam's shutter (fast DCG HDR+e)

Exact parent: X96_372 (APK `6cc24c89…bb46`). Only `classes5.dex` changes: `X96V.pv` + the startup marker text.
(X96_373 was withdrawn; the DCG night Sabre Brightness of 350 stays on.)

## Why
Owner 2026-12-15: DCG HDR+e with 25 frames is painfully slower than 50 MP HDR+e with 25; "let all the 12mp modes be in
GCam wishes... so it is fast". Log bf884fa2, tele, 25 frames:

| | per frame | holding still | shutter → JPEG |
|---|---|---|---|
| DCG 12 MP HDR+e | 531 ms (GCam: 333 ms @ ISO 5100) | 13.3 s | 16.3 s |
| 50 MP HDR+e | 80 ms | 5.7 s | 21.9 s |

X96_337 capped the DCG ISO at 3200 (the DCG analog top) and stretched the shutter by plan / 3200, up to 2×.

## Now
- ISO cap 3200 unchanged (the driver's post-RAW boost covers the rest, as seen in 337's test), shutter = GCam's plan,
  in every 12 MP DCG still (ZSL and HDR+e). Expected for that shot: 25 × 0.333 s ≈ 8.3 s.
- The floor (plan < ISO 400 → 400 with a shorter shutter, 336) is unchanged: it only makes frames shorter.
- Log: `X96_336 DCG_RANGE high ISO … -> 3200` without the `X96_337 DCG_HIGH ET …` line before it.
- Back to 337's longer shutter: `x96_dcgstretch374_on.txt` in Download (restart the app).

Change: before `X96V.pv` pc 553 (first instruction of the stretch): `if (!flag154("x96_dcgstretch374_on.txt")) goto 621`
(621 = the DCG_RANGE high log). v0 is a temp there.

## Checks
`python3 build374.py XENIUS_X96_372_UNSIGNED.apk XENIUS_X96_374_UNSIGNED.apk`; every other method equal after string
remapping; APK CRC, byte equality, alignment PASS; tyck / outsck / dexlayck / refck 0 problems (247); disassembly read.
- classes5 SHA256 `a0ddfa00e0457c08a03eb05307b8f43ff68e2f84af0f351679ce68ac8a6a3515`
- APK SHA256 `aa23dfcfa0ba0f44233c7d034f3a3aa2ef7a4e70bff1e62a4877de8cd023f329` (unsigned)
