# X96_455 — X300 Ultra: 12 MP (DCG) black from dark frames, tele and main (replaces 453 / 454)

Parent **X96_452**. Hook as 453 / 454 (`acquire.apply`, X96_375 branch: GCam's per-frame black = driver value).

| Camera | Dark frame (lens covered, GCam DNG) | Driver | **455 gives GCam** |
|---|---|---|---|
| Tele (5), 23:09, sensor ISO 6400 | 1024.8 all channels | 1030.75 | driver − 6.0 (all) — **owner: "good now"** |
| Main (3), 23:16, sensor ISO 3200 | 1927.32 / 1927.39 / 1927.06 / 1927.25 in DNG units (×1.8804) | 1025.5 / 1025.5 / 1025.75 / 1025.5 | driver − 0.5 / 0.5 / **1.0** / 0.5 (R, Gr, Gb, B) |

Main's error is small (0.5–0.9 DN) but its shadows under warm light have almost no blue signal, so the 23:15:43 shot
(ISO 20000) had blue clipped to 0 in 39 % of pixels (olive / yellow shadows). The tele after 454: 6 %.
Note: main's driver black jumps 1021.25–1025.5 between viewfinder frames; the capture frames GCam used were 1025.5.
UW / 200 mm / front unchanged. Off: `x96_teleblack454_off.txt` (tele), `x96_mainblack455_off.txt` (main).

```sh
python3 build455.py XENIUS_X96_452_UNSIGNED.apk XENIUS_X96_455_UNSIGNED.apk
```
classes5 `af27ee44…31d4`, APK **`fccfaae1…6ea9`**. Checkers: no new problems (tyck's 3 crg212 notes are 451's).

**Follow-up (2026-12-22 23:54):** remaining green speckle in main near-black areas was not black level (now within ~0.1 DN of
the dark frame) but colour noise clipped by the main's colour conversion (after WB: B = 1.82·B − 0.92·G, R = 1.35·R − 0.35·G).
Fixed in LMC settings, no code: main lens chroma / sharpness value **0.187** (owner: "better").
