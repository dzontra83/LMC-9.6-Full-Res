# X200 Ultra camera probe v3 — guide

Same idea as v2 (can the 50 MP data come in the same session as the viewfinder?), fixed after the first run:
50 MP buffers are GPU buffers now (the phone refuses CPU ones), the probe waits until the camera has really closed
before it gives back the vivo settings, and it waits for the camera to come back if the camera service drops it.

## Steps
1. **Reboot the phone first** (the v2 run left the camera service without cameras 3 / 5).
2. Uninstall X200 Probe 2. Install `X200PROBE3.apk` (signed copy). Close all camera apps.
3. Open **X200 Probe 3**, allow the camera, put the phone down facing a lit, detailed scene.
4. Wait until the screen shows the log ending with `DONE` (1–3 minutes).
5. Send `Download/x200probe3.txt` and all `Download/x200probe3_T*.raw` files.
6. Reboot the phone afterwards.

## Tests (main = camera 3, 8192x6144, forceSensorMode 4; tele = camera 5, 8160x6144, mode 1)

| T | Camera | Flags | What |
|---|---|---|---|
| 1 | main | 4 | viewfinder 1920x1440 + 50 MP RAW in one session, key 40 |
| 2 | main | 4+2 | + sensor mode as a session parameter |
| 3 | main | 4+1 | + vivo key 33 = 2 (VCF) |
| 4 | main | 4+1+2 | VCF + session parameter |
| 5 | main | 4+16+1+2 | viewfinder = binned RAW16 4080x3064 |
| 6 | main | 0 | RawR's way: photo-only session (control) |
| 7 | tele | 4 | viewfinder + 50 MP RAW, key 40 |
| 8 | tele | 4+1+2 | VCF + session parameter |
| 9 | tele | 0 | photo-only session (control) |
