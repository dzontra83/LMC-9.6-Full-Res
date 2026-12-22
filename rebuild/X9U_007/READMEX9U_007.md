# X9U_007 — OPPO Find X9 Ultra on X96_451 (full res, no DCG)

Parent: **X96_451** (`cf2bea89…c3f01e`), the current X300 Ultra build. Replaces X9U_006 (which was on X96_362), so the
OPPO line gets the X96 363–451 work: soft lens switch (no app restart on lens change), per-lens LMC white level / AWB
(448d), LMC JPG Uncompressed kept off (448b), capture progress ring, night snapshot queue, front 12 MP + main profile,
tele / main ZSL shutter rules, zoom chain, two-finger swipe-menu fix, and the logging. Owner: no DCG on the OPPO.

```sh
python3 build_x9u007.py XENIUS_X96_451_UNSIGNED.apk XENIUS_X9U_007_UNSIGNED.apk
```
classes5 `5ef54afd…1e23b`, classes8 `66626d7d…50b6`, APK **`d64ed8e0…94df`**. tyck / outsck / dexlayck / refck: nothing
new (tyck's 3 crg212 notes are already in X96_451); every unchanged method compared with the parent.

## OPPO changes (temp_x9u007.py, classes5)
| What | How |
|---|---|
| Camera roles | OPPO ids 2 main, 3 UW, 4 = 70 mm, 5 = 230 mm, 1 front. X96 code uses vivo roles: map 2→3, 3→4, 4→5, 5→5 in X96CAM, X96SM, X96ID, the session hook and the AF id checks in fire150. The camera opens with its real id; `X96_388_device` keeps it. |
| 448d | LMC suffix from LMC's own lens slots (`IdentifyIds.GetBackId_Main/_2…_5`), not vivo ids. Log `X9U_007 448d camera N -> LMC lens suffix`. No slot → start-lens data kept (logged). |
| 50 MP | Burst keys `com.oplus.engineercamera.agingtest.mode.select` + `com.qti.sensorbps.mode_index` = 13 / 5 / 8 / 25 (camera 2 / 3 / 4 / 5), reader 8160×6128 for the main role, else 8192×6144 (X9U_003). |
| No vivo | No vivo session / burst keys, forceSensorMode reads null (no DCG), 418c decision frame off, 413 YUV stream off, 445 UW correction off (vivo calibration). |
| Exposure | Plan / VF ISO limits 3200 → 12800, X96_209 caps off (X9U_001/002). |
| Tele shutter | 70 mm 1/50 s, 230 mm 1/125 s in the 421b and 368 paths (X9U_004). |
| Burst | 32 at once + 8 paced; 358 sizing opt-in `x96_burst358_on.txt` (X9U_004). |
| Lens moving | 50 MP frames taken with the lens moving / refocused skipped, max 8 (X9U_005; off `x9u_lensskip005_off.txt`). |
| **10x jitter (new)** | Viewfinder OIS forced ON for main / 70 mm / 230 mm on GCam's preview + ZSL repeating requests. Off `x9u_vfois007_off.txt`. Opt-in 230 mm preview EIS: `x9u_vfeis007_on.txt` (`CONTROL_VIDEO_STABILIZATION_MODE` = PREVIEW_STABILIZATION). |

Zoom chain (mkzoom_x9u007.py, classes8): UW (3) ≥ 1.64× → main; main (2) ≥ 3.04× → 70 mm; pinch out / slider left at
1.0× → the lens below (UW 1.58×, main 2.95×). 230 mm and front untouched. Off `x96_zoom449_off.txt`.

## DB's three issues (17 Dec)
1. **10x viewfinder jitter.** MSL (3.61 R265) runs the viewfinder on GCam's normal session and opens a separate RAW
   session (type 32777 + OPPO session parameters) only for capture; X96 keeps the 50 MP RAW stream in the preview
   session. MSL's code does not show a 10x preview fix as such; the likely cause here is OIS left off on the preview
   (LMC / XML setting or GCam). 007 forces it on and logs `X9U_007 viewfinder OIS on … camera N` once. If it still
   shakes, try `x9u_vfeis007_on.txt`.
2. **UW: long gap between ring and toast.** Not reproduced; 451's progress ring now shows capture vs processing.
   The log tells whether frames were skipped (`X9U_005 skipped`) or arrived slowly.
3. **Blotchy low-light noise on the 70 mm 50 MP.** MSL tells GCam white level **1023** for this lens (its 50 MP RAW is
   10-bit). If LMC's white level for the 3x lens is higher, the RAW is stretched in low light. **Try LMC white level
   1023 on the 3x lens first.** `Download/x96_levels331_on.txt` logs the real RAW levels.

## Test plan for DB
1. Main, UW, 70 mm, 230 mm: one ZSL and one HDR+e 50 MP shot each; wait for the JPEG. Switch lenses between shots
   (should no longer restart the app).
2. 230 mm viewfinder: hand-held 20 s, compare with X9U_006.
3. 70 mm night shot with LMC white level 1023.
4. Send `x96.txt`.
