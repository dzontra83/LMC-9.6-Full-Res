# XENIUS X200U V2 — first HDR+ integration build (X96_281)

V1 device test demonstrated 11/11 12-frame RAW-only bursts, 132/132 frames, with normal preview restoration. V2 retains the same one-output photo session and restores GCam before replaying the shutter. The existing 281 frame bridge and timestamp-result join are reused; the simultaneous X300U RAW50 capture path is disabled. The resolution toggle is active again. No X300U-specific still-request vendor keys are added to the X200U normal preview path.

- Physical cameras 3/4/5 only; key1=1, key33=2, key40=1; scalar forceSensorMode main 4, UW 0, tele 1 on both session and still requests.
- Exposure/ISO and focus come from the actual preview result or the 281 metering snapshot. This is **not yet the exact GCam HDR+ Enhanced per-frame plan**, because the photo burst is taken before replaying the original shutter. Start in HDR+ On, ER mode, good lighting. Set HDR+ frame count to 15 or less; 17 physical frames are captured. The 17-frame burst itself has not yet been tested on the phone. Minimum 3000 MB available memory.
- Every HAL RAW16 image is copied to a separate native mmap-backed pool and immediately closed. 24 slots maximum, up to 17 queued per shot. Buffers are released by image close and unused frames are discarded. The copy validates source dimensions, stride and capacity. Tele's actual 8160-wide plane is padded to the 281 bridge's 8192-wide stride, preserving CFA phase; existing ER remosaic uses the valid width 8160. Main/tele use the existing ER path, UW uses native Bayer. X200U stock CFA metadata retained; X300U-specific edge, hot-pixel, noise and RGB corrections disabled. No new code copied from other camera apps. The existing 281 licensed remosaic remains in the base sources, not copied into this archive.
- Every RAW timestamp must have a matching physical TotalCaptureResult before replay. The existing 281 emergency stand-in remains in case a payload outnumbers the available copied frames; such a shot is not a confirmed full-resolution success. No guarantee of JPEG creation, colour accuracy, or native/runtime verification without a device test.

## Test
Force stop after installing, restart. First check 12 MP, then choose ER, 50 MP and HDR+ On; wait for camera restart. Main camera, bright scene, one shutter press, wait for processing and check Gallery image dimensions. Do not switch lens or background app during capture/processing. Send Download/x96.txt and logcat, plus original JPEG if produced. Important expected markers: `using actual GCam viewfinder exposure and ISO`, `RAW frames copied /17: 17`, `RESTORED original GCam viewfinder`, `all 17 copied RAW frames and exact results ready`, `real copied RAW50 handed to GCam HDR+`, `X96_153 JOIN`, and final JPEG. Repeat on tele/UW only after main works. If no JPEG is produced, send logs even if viewfinder restored. Avoid dark scenes and HDR+ Enhanced for initial validation.

## Rebuild
Use the exact supplied X96_281 repo ZIP and the exact X96_174 unsigned base (SHA256 6ba7adaf5c31d96caffed5e488eb1e47cd16890994911483df254e9a65d5bf5e). Place these patch files in rebuild/X96_281. From that directory:

```
patch -o helper_x200_v2.py helper_gen.py < helper_x200_v2.diff
patch -p0 < tbin_x200_v2.diff
# Extract base classes.dex, classes2.dex, classes3.dex, classes4.dex;
# run existing patch_dex187.py, patch_dex192.py, patch_dex205.py, patch_dex217.py
# as in X96 handoff; build 281 libx96cfa187.so using handoff instructions.
python3 patch_dex_x200_v1.py
clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_x200_v2.py classes5_x200_v2.dex
python3 test_x200_v2.py classes5_x200_v2.dex
python3 sysz_run.py build_x200_v2.py /path/to/X96_174.apk XENIUS_X200U_V2_HDRPLUS_UNSIGNED.apk
```
Validation: 287 helper methods pass register, reference and outs checks; 114 try ranges pass; all 25 test_281 checks pass; V2 static session/copy/replay tests pass. The old test_264 next150 implementation assertion is intentionally obsolete because it expects the X300U simultaneous-stream consumer. The V2 build keeps the try-range check separately and tests its replacement. APK ZIP integrity and unsigned status checked. No device test performed. No repository changes pushed.
