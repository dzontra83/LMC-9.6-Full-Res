# X96_465 - 14 mm EV: 0 outside, -0.25 in a room with daylight, -0.5 in lamp light

Parent: X96_464. Changed: classes5.dex (`apply`, version text). XML: `Test_10_for_462.xml` (no change).

## Why
On X96_464 (24 Dec) the living room at 14:55 (viewfinder T 8.7e9) got -0.5 and came out dark (median 60). The owner picked -0.25 from a simulated comparison
of -0.5 / -0.25 / 0. The evening rooms he called too bright at 0 EV had T 4.6e10 - 8.1e10 (5 to 10 times less light) and keep -0.5.

## Curve (T = viewfinder ns * ISO, DCG / 8; 50 MP, DCG, 12 MP and HDR+ Enhanced)
| T | 14 mm EV |
|---|---|
| up to 1e9 (outside) | 0 |
| 2.5e9 - 1e10 (room with daylight) | -0.25 |
| from 2.5e10 (lamp light) | -0.5 |

Between them it is linear in log T. The last step ends at 2.5e10 because in DCG the viewfinder stops at ISO 6400: the evening room read 2.4e10 there.

Off: `x96_uwday465_off.txt` (X96_462's curve, -0.5 from 2.5e9), `x96_uwev462_off.txt` (no 14 mm offset).

## Checks (host only)
verify465.py: his readings, 18 light levels in both modes, slider, HDR+E, off files; other lenses, and the 14 mm with 465 off, equal the parent in 384 cases.
Reproducible, only classes5.dex differs, tyck / outsck / dexlayck / refck same as the parent. Not tested on the phone.
