# X96_363 — tele ZSL shutter up to 1/30 s (same as main)

Exact parent: **X96_362** (`ec31ce18…375a`, classes5 `f25434f6…`). Only `classes5.dex` changes: `balET254` / `balISO254`
pc 94, the tele cap `const-wide/32 v10, 20000000` (1/50 s) becomes `33333333` (1/30 s), the cap main already uses.
Same ET × ISO, ISO floor 50, teles '5' / '9'; `Download/x96_teleslow362_off.txt` still turns the tele change off.

Why: a GR1 tele shot (1/50 s, ISO 159) against RawR MF6 of the same scene (1/26 s, ISO 80) had the same ET × ISO, but
2.7× RawR's fine grain in the sky and 1.4× on brick: the single-pixel light / dark specks the testers saw are that grain,
made crisp by GR1 sharpening (not hot pixels). Halving the ISO should cut it by ~30 %. Cost: a little motion blur on moving
subjects. The owner raises tele Grain Intensity in the XML separately.

`python3 build363.py XENIUS_X96_362_UNSIGNED.apk XENIUS_X96_363_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); only balET254 / balISO254 and the startup marker differ.
- classes5 SHA256 `962c3cab8079276bc599eb93e03c24349898da6ac6de3360bd87bc84da2ff4a9`
- APK SHA256 `5f8cc7cd1299cad92c5ded8119db8dd42bf51e8070bb1b077fb3d4d1c3470b50`
- Sign with `apksigner … --alignment-preserved true`.
