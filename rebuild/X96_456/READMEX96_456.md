# X96_456 — X300 Ultra: tele 50 MP noise model follows the sensor gain — **superseded by [X96_457](../X96_457/READMEX96_457.md)** (same fix + 200 mm)

Parent **X96_455**. Owner's covered-lens 50 MP night shots (2026-12-23 07:34), checked with `noise_vs_gain.py`:

| 50 MP | Frames | GCam's single-frame model (S / O) | Merged dark DNG | Model ÷ merged |
|---|---|---|---|---|
| Main, vivo ISO 1600 | 17 | 5.8e-3 / 4.4e-5 | 7.4e-7 | 59× (fine) |
| Tele, vivo ISO 3200 | 17 | 2.9e-3 / 1.3e-5 | 2.1e-6 | **6.4×** |

The tele's profile from the vivo HAL is **frozen** (same S 2.97e-3 / O 1.05e-5 at viewfinder and ISO 3200, `X96_266`).
Per unit of gain it equals the main's model at about 16× (vivo ISO 800), so at ISO 3200 (64×) GCam's model was 4× too
low in S and 16× in O: it merged little, leaving magenta chroma blotches (boosted dark JPEG; blacks R 4.8 / G 3.9 / B 5.6).

**Fix** (`acquire.apply` 'noise' hook, before it returns the Pair[]): tele (X96ID 5), 50 MP GR1 (`quick_save` 3),
requested ISO > 800: k = min(ISO / 800, 4), **S × k, O × k²** per CFA channel (k 4 at ISO 3200, the HAL's 50 MP tele
ceiling). With k 4 the tele model lands within ~20 % of the main's per unit of gain. Logged once per ISO:
`X96_456 tele 50 MP noise model x gain …`. Off: `x96_telenoise456_off.txt`.
Unchanged: main (its profile follows the gain), 12 MP DCG tele (its dark frame merged fine, 140×), UW, 200 mm.

Retest: the same covered-lens 50 MP tele shot (DNG on) + log: the merged/model ratio should rise towards the main's.

```sh
python3 build456.py XENIUS_X96_455_UNSIGNED.apk XENIUS_X96_456_UNSIGNED.apk
```
classes5 `e6d19836…6504`, APK **`6b88df03…9820`**. Checkers: no new problems (tyck's 3 crg212 notes are 451's).
