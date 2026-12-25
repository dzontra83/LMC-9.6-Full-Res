# X96_459 — X300 Ultra: 200 mm recognised, tele DCG black fixed at low ISO

Parent **X96_458**. Same XML as 458 (`pref_nm_iso_max_value_3` = 0).

## Evidence (owner, X96_458, 2026-12-23 20:12–20:14)
- **Noise fix confirmed in the photos:** 85 mm and 200 mm GR1 at ISO 3200 both merged with S 1.150e-2 / O 1.697e-4
  (computed 1.15e-2 / 1.70e-4). The `X96_266` log line can show a *viewfinder* frame (S 4.6e-2 at ISO 12800); use the JPEG report.
- **The 200 mm was never recognised:** apply's session hook stores `X96ID = 5` for camera 9, so all `X96ID == '9'` tests are dead.
  458's 1/15 s cap and 422's 200 mm DCG rule never ran. DCG still: plan ISO 3235 → requested 404 → delivered 403 (gain 8.06), 3 stops under.
- **455's −6 is wrong at low ISO:** driver black 1030.25–1030.75 at ISO 6400 (dark frame 1024.8) but 1024.75 at ISO 1272 (85 mm)
  and 1025.75 at ISO 403 (200 mm); GCam got 1018.75 / 1019.75.

## Changes (classes5)
| Where | Change | Off |
|---|---|---|
| `balET254` / `balISO254` | 200 mm by real id (`X96CAM`): ZSL night shutter max 1/15 s | `x96_tc458_off.txt` |
| `LX96V;->pv` | 200 mm by real id: DCG still ISO = plan (max 6400), no ÷8 | `x96_dcg200_422_off.txt` |
| `apply` (tele / 200 mm DCG black) | min(driver, 1024.75) instead of driver − 6 | `x96_teleblack459_off.txt` (455), `x96_teleblack454_off.txt` (driver) |

Other `X96ID == '9'` tests in classes5 are still dead; the 200 mm runs the tele (5) code there, as before.
Open: tele black at ISO ~1600–3200 and any 200 mm / UW DCG dark frame not measured.

```sh
python3 build459.py XENIUS_X96_458_UNSIGNED.apk XENIUS_X96_459_UNSIGNED.apk
unzip -p XENIUS_X96_459_UNSIGNED.apk classes5.dex > c5.dex && python3 verify459.py c5.dex
```
Reproducible. `verify459.py` (29 cases) uses the phone's real ids; 458 fails 10 of them. outsck / dexlayck / refck 0 problems, tyck = 455's
3 old notes. Not run on the phone yet.
