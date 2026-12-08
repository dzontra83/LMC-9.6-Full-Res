# X200 Ultra probe v11

## What v10 showed (logcat 2026-12-08 18:16)

Every v10 test crashed the vendor camera HAL. The v9 bursts at 18:02 did the same. The crash is in
`vendor.qti.camera.provider-service_64`, about 5 ms after the 50 MP session is configured:

```
camera.qcom.so CamX::CNodeImpl::PostPipelineCreate()+1576  <- DeferPipelineCreate
__ubsan_handle_out_of_bounds_abort  -> SIGABRT
```

The 1 to 4 "frames received" were frames already in flight. The "capture failed" lines and the 20 s waits come from the
dead HAL. RawR's photo session, on the same phone, never crashes it.

What our 50 MP session still did differently from RawR's:

1. It also held a 640x480 YUV stream. RawR's photo session holds the 8192x6144 RAW16 stream **only**.
2. RawR first runs a 12 MP viewfinder session (RAW16 4096x3072 + YUV 320x240), then closes it and opens the photo
   session.

## v11 tests

| Test | Camera | Setup |
|---|---|---|
| T1 | main | RAW16-only 50 MP session |
| T2 | main | 12 MP viewfinder session for 1.5 s, closed, then the RAW16-only 50 MP session (RawR's order) |
| T3 | tele | RAW16-only |
| T4 | ultrawide | RAW16-only |
| T5 | main | RAW16-only again |
| T6 | main | RAW16 + YUV (the v10 setup; control, expected to crash the HAL) |

Everything else is v10's recipe: key1=1, key33=2, key40=1, forceSensorMode as a session parameter and on the request,
manual exposure with a 33.3 ms frame duration, 12-frame burst with every frame closed on arrival.

## Run

Install `X200PROBE11_UNSIGNED.apk` (sign it as before), start a logcat as before, open "X200 Probe 11", wait about
2 minutes until DONE, then send `Download/x200probe11a.txt` and the logcat. The logcat is important this time: it shows
whether the HAL crashed (`Fatal signal 6` / `PostPipelineCreate`).

A test passes when it gets 12/12 frames and the logcat has no HAL crash during it.
