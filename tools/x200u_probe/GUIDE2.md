# X200 Ultra camera probe v2 — guide

Question: can the X200 Ultra give the 50 MP sensor data (before vivo's remosaic) in the same camera session as the
viewfinder, the way the X300 Ultra does? Ed's RawR opens a separate photo session for every 50 MP shot because the
HAL fails otherwise; this probe tries the alternatives (RawR's second vivo unlock `vivoFullSizeVcf`, the sensor mode as
a session parameter, other viewfinder streams).

The app takes **test pictures only into memory** (no photos in the gallery), has no internet access, and writes a
text log plus small raw crops (512×512 pixels of the image centre) to the **Download** folder.

## Steps
1. Install `X200PROBE2.apk` (signed copy). Allow the unknown-app install if Android asks.
2. Close the vivo camera app and every other camera app.
3. Open **X200 Probe 2**, tap **Allow** for the camera. Put the phone down, camera towards a lit, detailed scene
   (not a white wall).
4. Wait 1–2 minutes until the screen shows the full log ending with `DONE`.
5. Send `Download/x200probe2.txt` and all `Download/x200probe2_T*.raw` files.
6. **Reboot the phone afterwards**, especially if the app closed or froze: the probe changes two system-wide vivo
   camera settings (it restores them after every test, but a crash could leave them changed until a reboot).

If the app closes, still send `x200probe2.txt` (it is rewritten after every test) and say at which test it stopped.

## Tests (camera 3 = main 50 MP, forceSensorMode 4; camera 5 = tele 50 MP, forceSensorMode 1)

| T | Camera | Flags | What |
|---|---|---|---|
| 1 | main | 0 | baseline: photo session only (RAW 8192x6144 + small YUV), like RawR — must work |
| 2 | main | 8 | baseline with a GPU buffer for the RAW (RawR's usage) |
| 3 | main | 4 | viewfinder (1920x1440) + 50 MP RAW in one session, key 40 only |
| 4 | main | 4+2 | + sensor mode as a session parameter |
| 5 | main | 4+1 | + vivo key 33 = 2 (VCF) |
| 6 | main | 4+1+2 | VCF + session parameter |
| 7 | main | 4+1+2+8 | the same with a GPU buffer |
| 8 | main | 4+2+8 | session parameter, GPU buffer, key 40 only |
| 9 | main | 4+16+1+2 | viewfinder is the binned RAW16 4080x3064 stream |
| 10 | tele | 0 | baseline photo session |
| 11 | tele | 4 | viewfinder + 50 MP RAW, key 40 only |
| 12 | tele | 4+1+2 | VCF + session parameter |

What we read in the log: `configure (… ms): OK` or `configure FAILED`, viewfinder frames, `still frame in … ms`, the
`quad test` verdict (`2x2 QUAD data` = not remosaiced), and the 64×64 means (a binned picture in one corner of the
50 MP buffer shows as bright TL and black BR).
