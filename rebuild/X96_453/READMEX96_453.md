# X96_453 — (SUPERSEDED by X96_454: values were wrong, see ../X96_454) X300 Ultra: tele 12 MP (DCG) black level fix

Parent **X96_452** (tele night shutter up to 1/8 s). One change, in `acquire.apply`'s X96_375 branch (GCam's per-frame
black level, `Ltbt;->w` → `BiFunction.apply(driver black, LMC black)`):

| Tele (X96ID 5), 12 MP DCG | 452 | 453 |
|---|---|---|
| Black given to GCam | driver `SENSOR_DYNAMIC_BLACK_LEVEL` (1030.0–1030.75, all channels equal) | driver − 3.5 (R, Gr, Gb), driver − 5.5 (B) |

Evidence: 2026-12-22 22:54 tele ZSL, 1/12.5 s ISO 20000. GCam's DNG declares black 1030.75; the darkest 32 px blocks
measure R 1027 / G 1027 / B 1025, and 83 % of blue pixels in the dark corner are below the declared black. After black
subtraction red and blue clip to 0 there while green noise survives → black holes with green speckle in the shadows
(bottom left of the shot, also visible in the DNG). The 300 ms HDR+e shot of the same scene had no near-black area.

Main / UW / 200 mm unchanged (main's driver black was checked as right, see X96_DCG_FINDINGS). The driver's array is
not modified; a new one is returned. Off (452 behaviour): `x96_teleblack453_off.txt`.
Check on the phone: a tele 12 MP DNG should declare black ≈ 1027 instead of ≈ 1030.5.

```sh
python3 build453.py XENIUS_X96_452_UNSIGNED.apk XENIUS_X96_453_UNSIGNED.apk
```
classes5 `591e5159…b293`, APK **`4f0a175d…330c`**. Checkers: no new problems (tyck's 3 crg212 notes are 451's).
