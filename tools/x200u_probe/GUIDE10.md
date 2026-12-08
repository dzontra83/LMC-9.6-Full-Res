# X200 Ultra probe v10: RawR's recipe

Install `X200PROBE10_UNSIGNED.apk` (`com.xenius.camprobe10`), run it once (about 2 minutes, phone still, screen on)
and send `Download/x200probe10.txt`. If adb is set up, record a logcat while it runs, as before.

## Why

The 18:05 logcat shows RawR taking **20 of 20** 50 MP frames on the X200 Ultra, one every 33 ms. Its recipe:

1. Viewfinder in 12 MP. Keys key1=1, key33=2 and key40=1 are set before the camera is configured.
2. On the shutter, the viewfinder session is **closed**, and a separate photo session is configured with only
   the RAW16 8192×6144 reader (maxImages 4).
3. `vivo.control.forceSensorMode` = 4 is set **as a session parameter and on the request**.
4. Every request uses **manual exposure**: AE off, AF off, 24.8 ms at ISO 472, frame duration 33.3 ms.
5. The 20 requests go out as one burst. Each frame is copied (about 10 ms) and released at once.

Our probes kept the viewfinder in the 50 MP session and left AE on. They also only set the sensor mode on the
request (session parameter only with flag 2), so they stalled after 2–9 frames.

## Tests (12-frame burst, frames closed on arrival, key1=1, key33=2, no viewfinder in the 50 MP session)

Manual exposure is fixed at 10 ms and ISO 100, so the frames may be dark; only the count matters.

| T | Camera | Setup |
|---|---|---|
| 1 | main | RawR recipe (session parameter + manual exposure + 33 ms frame duration) |
| 2 | main | recipe without manual exposure (AE on) |
| 3 | main | recipe without the session parameter |
| 4 | tele | RawR recipe |
| 5 | ultrawide | RawR recipe |
| 6 | main | RawR recipe again (a later session) |

## Reading the result

- If T1, T4, T5 and T6 get 12/12, we have the X200 Ultra 50 MP burst.
- T2 and T3 show which ingredient matters.
