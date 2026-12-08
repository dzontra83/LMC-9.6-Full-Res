# X200 Ultra probe v7: does vivo key 33 = 2 stop the burst stalls?

Install `X200PROBE7_UNSIGNED.apk` (package `com.xenius.camprobe7`, sign it like the earlier probes), open it, allow
the camera, and keep the phone still with the screen on for about 2 minutes. Send `Download/x200probe7.txt`.

## Why

In v6 every burst stalled after 2–6 frames, the main too, although the main managed 12/12 in v5. The stalls didn't
depend on closing frames at once, on the viewfinder, or on free memory.

What the good runs had in common:

- The only burst that ever completed (v5 T1, main) and the best v6 burst (T1, tele, 6 frames) were each the **first
  test of their run**.
- Only the first test has vivo key 33 = 2 (`vivoFullSizeVcf`, RawR's second unlock). The camera resets it to -1
  after the first 50 MP session, and the probes didn't set it again.

v7 sets key 33 = 2 before every test, except one main control.

## Tests (12-frame bursts, viewfinder on)

| T | Camera | key 33 | Frames |
|---|---|---|---|
| 1 | main | 2 | closed on arrival (v6 T6 + key 33) |
| 2 | main | not set (control) | closed on arrival |
| 3 | tele | 2 | closed on arrival |
| 4 | tele | 2 | held like GCam, released after a 3 s stall |
| 5 | ultrawide | 2 | closed on arrival |
| 6 | main | 2 | held like GCam (v5 T1 repeated) |

## Reading the result

- If T1, T3, T5 and T6 get 12/12 and T2 stalls, key 33 = 2 is required before every 50 MP session.
- If everything stalls again, key 33 isn't the cause, and the next suspect is the burst length or pacing.
