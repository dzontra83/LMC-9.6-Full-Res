# X96_271 — black level 64 for the 50 MP frames (orange shadows in ER / GR3)

Base: X96_270 (`../history/X96_270.md`). Owner 07:12: keep the colour "in the middle" (between stock and RawR), but
take the orange out of ER.

## Finding (owner's 07:04 set, 270)

In the shadows, ER and GR3 (both GCam merge 3) keep much less blue than GR1 (Sabre with our shaders):

| Luma | ER B/G | GR3 B/G | GR1 B/G |
|---|---|---|---|
| 10–40 | 0.38 | 0.39 | 0.49 |
| 40–90 | 0.52 | 0.55 | 0.57 |
| 90–170 | 0.60 | 0.63 | 0.64 |

The gap grows toward black, so it's an added offset: the signature of a blue black level set too high in the merge-3
path. The covered-lens dump (06:49, ISO 2399) measured 64.45 / 64.48 / 64.48 / 64.22. What GCam is told
(`SENSOR_DYNAMIC_BLACK_LEVEL` of the 50 MP result, used since X96_192) was never logged.

The 270 colour-matrix change had no measurable effect on GR1 and GR3: GCam uses its own colour calibration. It's
kept as correct metadata.

## Changes (`patch271.py`)

1. The `X96_153 JOIN` line logs `SENSOR_DYNAMIC_BLACK_LEVEL` and `SENSOR_DYNAMIC_WHITE_LEVEL` of the 50 MP result
   and of the original 12 MP frame (`origSENSOR_…`).
2. The wrapper returns `SENSOR_DYNAMIC_BLACK_LEVEL = [64, 64, 64, 64]` for the 50 MP frames: the measured black.
   `Download/x96_black271_off.txt` brings back the camera's own value.

If the logged camera value is already 64 everywhere, (2) changes nothing, and the orange comes from elsewhere in
merge 3; the log will show which.

## Build

```
python3 patch268.py helper_gen.py; python3 patch269.py helper_gen.py; python3 patch270.py helper_gen.py   # from X96_267
python3 patch271.py helper_gen.py      # bef17d8d86ac -> c3a9d0089e40
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_271.dex    # 3596878c4bdd
python3 sysz_run.py build_x96_271.py rebuilt_174.apk XENIUS_X96_271_UNSIGNED.apk   # 6527495310766…
```
