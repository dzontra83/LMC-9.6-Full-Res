# X200 Ultra camera probe v6: guide

In v5 the main's 12-frame 50 MP burst ran at full speed with every frame held open. The tele and ultrawide bursts
stopped after 3–4 held frames. v6 tests whether those lenses only have a small buffer pool, or whether their captures
fail.

## Steps
1. Reboot. Uninstall X200 Probe 5, install `X200PROBE6.apk` (signed copy), and close all camera apps.
2. Open **X200 Probe 6**, allow the camera, and point it at an evenly lit scene.
3. Wait for `DONE` (about 3 minutes). Send `Download/x200probe6.txt`; the `.raw` files aren't needed this time.

## Tests

| T | Camera | Burst of 12 |
|---|---|---|
| 1 | tele | viewfinder; each frame closed on arrival (as a port that copies frames out would do) |
| 2 | tele | viewfinder; frames held, all released after a 3 s stall |
| 3 | tele | no viewfinder; held, released after a stall |
| 4 | ultrawide | viewfinder; each frame closed on arrival |
| 5 | ultrawide | viewfinder; held, released after a stall |
| 6 | main | viewfinder; closed on arrival (timing reference) |

Every burst logs:
- arrival times (and where the held frames were released);
- free memory;
- capture results against `onCaptureFailed` reasons.
