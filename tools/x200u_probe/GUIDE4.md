# X200 Ultra camera probe v4: guide

v3 showed that the tele (camera 5) gives real 2×2 quad data at 8160×6144, even beside the viewfinder. The main
(camera 3, mode 4) delivered 8192×6144, but its centre crop was 1023 everywhere and the corners were near black. v4
finds out what that main frame really is.

## Steps
1. Reboot the phone. Uninstall X200 Probe 3, install `X200PROBE4.apk` (signed copy), and close all camera apps.
2. Open **X200 Probe 4** and allow the camera. Put the phone down facing an evenly lit, detailed scene with **no lamp
   or window in the middle** of the picture.
3. Wait for `DONE` (1–2 minutes). Send `Download/x200probe4.txt` and all `Download/x200probe4_T*.raw` files.

## Tests (main = camera 3, 8192×6144; tele = camera 5, 8160×6144)

| T | Camera | What |
|---|---|---|
| 1 | main, mode 4 | photo session; the exposure first settles for 1.5 s on a small YUV stream |
| 2 | main, mode 4 | manual exposure: 10 ms, ISO 100 |
| 3 | main, mode 4 | beside the viewfinder (v3 T1) |
| 4 | main, no forceSensorMode | what the camera gives at 8192×6144 without the key |
| 5 | main, mode 4 | plain photo session (v3 T6) |
| 6 | tele, mode 1 | exposure settled; scene reference |

Each test logs the still's capture result (exposure, ISO, AE state) and whole-frame statistics (min, max, mean,
clipped and near-black shares). It saves an 8×8-averaged preview of the whole frame
(`_preview1024x768.raw`, RAW16 little-endian) and a 512×512 crop from the best-exposed tile, and runs the quad test
on that crop.
