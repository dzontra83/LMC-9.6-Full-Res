# X96_460 — X300 Ultra: 375 off by default, DCG black = the XML's manual black

Parent **X96_459**. Owner: "Make 375 off default".

## Evidence (owner, X96_459, 2026-12-23 20:50–21:49)
- 35 mm DCG shadows blue: the driver's `SENSOR_DYNAMIC_BLACK_LEVEL` read 1021.25–1022.5 that evening (1025.5 on 2026-12-22), GCam got
  1021.5; dark areas of a merged DNG give about 1024.2, the 2026-12-22 dark frame 1025.0. Chairs / wall B:G 2.0–3.7 → about 1 with
  `x96_dcgblack375_off.txt` and XML black 1024.25; blue then clipped on 5 % of the frame, so the XML went to 1024.0.
- 85 mm: driver 1030.75, dark frame 1024.8, XML 1024.75. 14 mm: XML 1024.0 looks neutral. 200 mm: XML 1024.75, not measured.

## Change (classes5, `acquire.apply`, float[] prologue)
| XML black of a 14-bit (DCG) frame | GCam gets |
|---|---|
| manual, 4 values in 512–4096 | **the XML values** (new default) |
| none, 10-bit (64), or black mode "driver" | as in 459: driver value with the 455 / 459 corrections |

- Old behaviour for all: empty file `x96_dcgblack375_on.txt`. `x96_dcgblack375_off.txt` is no longer needed (still: LMC's value, unchecked).
- Log, at most every 2 s: `X96_460 DCG black: driver [...] cam 3 (XML / LMC, used when manual: [...])`. 50 MP and 10-bit frames unchanged.

## DCG profile that goes with it (P2 XML `DCG_test_7_minus03.xml`, owner tested on 459 with the off file)
| Key (`_p2`, `_p2_2`, `_p2_3` = 35 / 14 / 85 mm) | 35 | 14 | 85 |
|---|---|---|---|
| `pref_sensorid_key` (17 = Roshi, Google's iDCG tuning) | 5 | 5 | 5 |
| `black_level_*_key` (mode 8) | 1024.0 | 1024.0 | 1024.75 |
| `white_level_manual_key` | 8600 | 8600 | 16000 |
| `pref_nm_coeff_key` / `_scale_key` / `_off_key` | 1.0 / 0.0075 / 0.0003 | same | same |
| `pref_nm_iso_max_value` | 3200 | 6400 | 6400 |
| `lib_ISOLimit_key` (float, max_overall_gain) | 1300 | 1300 | 1300 |

`lib_ISOLimit`: GCam keeps the value of the lens LMC starts on; above 1310 the EXIF ISO passes 65535.

LMC HEX slots (P2), checked in an emulator and in the photo reports:
- Slot 3, `05AFFE6C` = `0310281E0008231E` (14 / 35 / 85 mm): EstimateSensorSensitivity × 0.125, because the driver's DCG ISO is 8× too high
  (GCam metered 3 lux instead of 27; now 8.40 vs 8.35 on the 85 mm). 200 mm and front: original `2820201EA9000054`.
- Slot 4 `05AFFE84` = `02502D1E0008281E0008221EB554CC17` and slot 5 `04E15160` = `49AB3314` (35 mm): −0.30 EV on GCam's short and long
  exposure, like the 230 rule of the 50 MP ZSL. It is fixed, so it also applies in daylight. Other lenses: slot 5 original `0008281E`.

Open: DCG in daylight; 200 mm / UW DCG dark frame.

```sh
python3 build460.py XENIUS_X96_459_UNSIGNED.apk XENIUS_X96_460_UNSIGNED.apk
unzip -p XENIUS_X96_460_UNSIGNED.apk classes5.dex > c5.dex && python3 verify460.py c5.dex
```
Reproducible. Only `apply` and the marker text in `run` change; only classes5.dex differs. `verify460.py` 25 cases pass (459 fails 7).
outsck / dexlayck / refck 0 problems, tyck = 455's 3 old notes. Not run on the phone yet.
