# X96_331 — opt-in RAW level logging (12 MP), to measure the real DCG black / white levels

Parent: exact X96_329 (`acb48d2a…cfdb366`). Only classes5.dex changes (`acquire.apply`, `acquire.hp278`, startup marker).
**Logging only**: nothing in the image, metadata, requests or GCam processing changes. Use it with the DCG XML
(sensor modes main 17 / UW 23 / tele 19 / TC 19 via LMC custom key, white manual, black manual).

## Why
330 / the DCG XML confirmed the sensor modes reach the session (`vivo.control.forceSensorMode` in every 12 MP session
dump, LMC `C2A: Applied custom key [Integer]`), and black 1024 removed the pink cast (14-bit scale). Lamps still go
magenta (R 255 / G ~220 / B 255): the data clips below white 16383. Instead of guessing, measure it per frame.

## What (only with `Download/x96_levels331_on.txt`)
1. Every `X96 zsl exposure` line gains the camera driver's own per-frame values:
   ` dynBlack=[4 floats] dynWhite=<n> boost=<post-RAW sensitivity boost, 100 = none>`.
2. Every 4th RAW_SENSOR ZSL frame in 12 MP mode (hp278 hook, which sees every ZSL frame) is sampled — every 16th row
   pair, every 4th pixel pair (1/64 of the frame) — and logged:
   `X96_331 RAW_LEVELS id=<cam> iso=<> et=<ns> WxH=4080x3064 | max c00 c01 c10 c11 | n@max | min: <12 numbers>`
   - c00 c01 c10 c11 = CFA position (row parity, column parity); the two greens are the pair that behaves alike.
   - **max** = highest sample per channel; **n@max** = how many samples sit exactly at it. A large n@max on a lamp
     = the real clipping ceiling (the white level to use). A small n@max = nothing clipped in that frame.
   - **min** = lowest sample per channel (black floor + read noise; a lens-covered shot gives the real black).
   - Rows are read in bulk (`IntBuffer.get(int[])` through reflection — the helper has no ByteBuffer get ids) from a
     `duplicate()` of the plane buffer (big-endian by spec); the two little-endian 16-bit pixels are rebuilt with shifts.
   - Any exception lands in hp278's existing catch (return), so the worst case is a missing log line.

## Test
1. Install 331, keep the DCG XML, create `Download/x96_levels331_on.txt`, force stop, open.
2. 12 MP, main, then tele (and UW / TC if wanted):
   - point at the wall lamps (clipping) — a few seconds of viewfinder is enough, a shot is optional;
   - same in a bright room, a dim room and a very dark room (different ISO);
   - one with the lens fully covered (real black).
3. Send x96.txt.

## Checks
Methods equal; only `acquire.apply` and `acquire.hp278` (+ marker) changed; branches land on instructions; try range
of hp278 covers the insert (0..784, catch-all); tyck 0 (apply, hp278); refck 0; outsck 0; dex layout 0; disassembly read.
The pixel loop bytecode was run in an emulator against three synthetic 12 MP frames (black 1024 ± noise, clip at
13700 / 16383 / 4095, a 7-step lower clip on odd columns, one low outlier) and matched a Python reference exactly
(max, n@max, min per channel); ~5.7 M bytecode steps per sampled frame. APK byte equality / alignment; reproducible.
- classes5 `c969abecf9d8550b99c2554711c7e781193eeb356f23c159b5962bb406a51cb6`
- APK (unsigned) `14f112b8e936560e414ed6f65859a9a917e588c7b26d2ac0d198c058be048d76`

Usage: `python3 build331.py XENIUS_X96_329_UNSIGNED.apk XENIUS_X96_331_UNSIGNED.apk`

## Result (owner test 2026-12-12, DCG XML, 97 RAW_LEVELS lines)
- **Main (ID 3, mode 17): hard clip at 8696** on all four CFA channels (hundreds to 2800 samples at the ceiling), the same at
  ISO 1363–3200. Floor 1021–1034. White 16383 therefore made main 1 stop dark ((16383−1024)/(8696−1024) = 2.0) and lamps magenta.
- **Tele (ID 5, mode 19): clip at 16382**, ISO 4191–6400. Floor 1000–1030.
- **Driver per-frame black is right in DCG**: main 1021.25–1024 (mostly 1021.5), tele 1028–1030.75. In 50 MP: 63.86.
  **Driver white is wrong**: always 1023. Post-RAW boost 100–564.
- Clip does not move with ISO → a fixed white in the XML is enough; no automatic white needed.
- XML v2: main white 8696, tele / TC 16383, black mode 1 (LMC passes the frame's SENSOR_DYNAMIC_BLACK_LEVEL to GCam).
  UW (mode 23) and TC not measured yet.
