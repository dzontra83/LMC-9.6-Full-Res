# X96_384 • Foreground taps and 50 MP focus

16 December 2026 • vivo X300 Ultra • experimental, awaiting device test

Parent is the exact unsigned X96_383 APK. See [rebuild instructions and hashes](../rebuild/X96_384/README384.md). Only classes5.dex changes, in X96V.pv, req152, rz, sm, vf and acquire.fire150. No new method or type IDs.

## Why this build

In the last 383 session the user tapped a nearer subject against the sky. Main reported a successful lock at 0.000671 D and remained there for the last 308 results, spanning 17.3 seconds. The older low-light state machine then held AF for approximately ten seconds. The subsequent 94 results still reported inactive even after continuous AF was requested. The original choice of the background preceded the long hold. The separate 383 short hold never engaged. The one 50 MP capture was on tele. Its viewfinder often alternated moving and stationary flags on almost identical readings. The 383 sampler lost the previously valid focus distance, left AF active and recorded six moving-lens results among 17 RAW frames.

## Behavior in 384

- **Tap target.** Main preview and ZSL requests using AF AUTO and a single positive-weight region below 1000 get a smaller AF rectangle. The inset is a quarter of the width and height on each edge, rounded down. The center stays unchanged. Weight becomes 1000. The recorded 374 × 374 box becomes 188 × 188. The existing AE box stays intact. The change skips cancel, non-idle AE precapture, manual exposure, boxes smaller than 96 pixels in either dimension, other cameras and stills. It uses the public MeteringRectangle.getRect API through existing reflection calls. Failure before the final write leaves the original box intact.
- **Dark preview.** Main keeps continuous AF and the prior center metering in low light. It skips the old transition to AF AUTO plus a ten-second hold and an AE lock. Tap cancellation resets the dark state and restarts its delay. A tap running in AUTO cannot reactivate the dark override. Continuous requests then follow the normal picture-to-video conversion. The app does not submit a second tap or repeated focus triggers.
- **Far stop.** The automatic sample and forced 50 MP locks reject readings at or below 0.01 D, including the main and tele far-stop values in this log. This also guards the older 50 MP lock paths. The driver can still focus at infinity. Manual lens settings remain available.
- **Burst selection.** Main and physical tele use the median of three recent qualifying stationary passive-focus readings. A moving reading within 0.10 D of the anchor does not reset the sample count. It cannot supply a distance, refresh the timestamp or extend preview dwell. Existing gap, session, camera, exposure-change, age and motion-profile checks remain. A stationary explicit tap lock above the floor still qualifies directly.
- **Preserved.** The 383 preview anti-banding and short hold, 323 landscape session keys, native processing, still exposure plans, HDR+ merge and DCG rendering are unchanged.

## Host evidence and limits

The replay used 1,375 recorded preview results across five opens. The camera results stay fixed, so the comparison checks decisions only.

| Replay observation | 383 | 384 |
| --- | --- | --- |
| Main ten-second holds entered | 3 | 0 |
| Frames at the far stop with a retained burst sample | 53 | 0 |
| Main AF box on the recorded tap | 374 × 374, weight 122 | 188 × 188, weight 1000 |
| Tele at shutter | No stable sample, active AF | 0.39661556 D sample, 27 ms old |

All four DEX checks passed, including register and reference checks on 247 helper methods. All 31 host tests passed. ZIP CRCs, alignment and all 2,564 other entry payloads matched or passed verification. The replay cannot establish foreground sharpness, driver response, runtime compatibility or the positions of future RAW frames.

## Phone test

Sign with the usual key. Use the same XML and a normal profile with more than five ZSL frames. Preserve the previous log separately. Confirm the long startup marker includes X96_384.

1. Tap a detailed foreground object against the sky. Check the actual image and focus indicator. Once the tap clears, move between foreground and background without touching the screen. Check for a ten-second pause.
2. Repeat in low light and shoot a main 50 MP photo. Make one 12 MP DCG capture as a preview regression check.
3. Hold tele steady for a second and take a 50 MP burst. Compare the AF_STABLE decision to AF_RAW requested and measured distances. Save Download/x96.txt and the original photos.

Watch for X96_384 TAP, DARK, FAR and AF_STABLE. X96_383 AF_HOLD and preview AUTO -> 50Hz remain valid older messages. Check the submitted and returned modes in AF_FRAME.

## Isolate a change

Create one empty file in Download, force-stop and reopen the camera. Remove it and restart to re-enable that change.

| File | Effect |
| --- | --- |
| x96_tap384_off.txt | Keeps the original AF box |
| x96_darkfix384_off.txt | Restores the old low-light hold and cancellation behavior |
| x96_median384_off.txt | Restores the 383 consecutive-sample rule |
| x96_afhold383_off.txt | Disables only the earlier short preview hold |
| x96_antiflicker383_off.txt | Retains the original preview anti-banding mode |

The 0.01 D guard remains active with those switches. Use the original 383 APK for a complete rollback.
