# X200 Ultra camera probe v5: guide

v4 confirmed that the main (camera 3, mode 4) and the tele (camera 5, mode 1) give valid 50 MP 2×2 quads beside the
viewfinder. v5 tests what a port still needs: HDR+ bursts, the normal Java read of the frame, and the ultrawide.

## Steps
1. Reboot. Uninstall X200 Probe 4, install `X200PROBE5.apk` (signed copy), and close all camera apps.
2. Open **X200 Probe 5** and allow the camera. Put the phone down facing an evenly lit scene, as for v4.
3. Wait for `DONE` (2–3 minutes). Send `Download/x200probe5.txt` and the `x200probe5_T*.raw` files.

## Tests

| T | Camera | What |
|---|---|---|
| 1 | main, mode 4 | viewfinder + a 12-frame 50 MP burst, every frame held open (as GCam does) |
| 2 | tele, mode 1 | the same |
| 3 | ultrawide (camera 4), mode 0 | viewfinder + one still |
| 4 | ultrawide, mode 0 | viewfinder + a 12-frame burst |

Bursts log:
- how many frames arrived (within 20 s), and when;
- free memory before the burst and with all frames held.

Each still or first burst frame logs:
- the Java `Image.getPlanes()` read: row stride, bytes, and the centre 64×64 mean, to compare with the native `C=`;
- the native check, crop and preview as in v4.
