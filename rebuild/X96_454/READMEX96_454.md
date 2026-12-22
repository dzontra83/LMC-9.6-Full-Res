# X96_454 — X300 Ultra: tele 12 MP (DCG) black level from a dark frame (replaces 453)

Parent **X96_452**. Same hook as 453 (`acquire.apply`, X96_375 branch, tele X96ID 5 only), new values:

| | driver (452) | 453 (wrong) | **454** |
|---|---|---|---|
| R / Gr / Gb | 1030.75 | 1027.25 | **1024.75** |
| B | 1030.75 | 1025.25 | **1024.75** |

**Measurement** (2026-12-22 23:09): lens fully covered, tele ZSL 12 MP DCG, sensor ISO 6400, 1/12.5 s, 452 black.
GCam's DNG: R / Gr / Gb / B all **1024.8** (median 1025, std 2.1–2.5), flat across the frame. So the driver's
`SENSOR_DYNAMIC_BLACK_LEVEL` is ~6 DN too high, equally on all channels.

- 452 (1030.75): every shadow cell within ~6 DN of black clipped → black holes, green speckle (green has 2 cells).
- 453 estimated from scene shadows of a merged DNG; that was wrong: R / G still crushed, B almost right → navy shadows.

Off (driver value): `x96_teleblack454_off.txt`. The 453 off file (`x96_teleblack453_off.txt`) is ignored and can be deleted.
Only measured at sensor ISO 6400 (DCG top); main / UW / 200 mm unchanged.

```sh
python3 build454.py XENIUS_X96_452_UNSIGNED.apk XENIUS_X96_454_UNSIGNED.apk
```
classes5 `2d0b2ca7…78e7`, APK **`5c6aa5e3…847e`**. Checkers: no new problems (tyck's 3 crg212 notes are 451's).
