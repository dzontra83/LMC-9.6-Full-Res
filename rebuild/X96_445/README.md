# X96_445 (final 445d: vivo factory calibration, see docs/X96_446_HANDOFF.md §1; text below describes 445c) — ultra-wide lens distortion correction, 12 MP / DCG and 50 MP

Parent: X96_444 (checked by `classes5` / `classes7` / `libx96hl382.so` hashes). Changes: `classes5.dex` (`acquire.rg` +
startup marker, `temp445.py`) and `lib/arm64-v8a/libx96hl382.so` (`native/hl445.c` = X96_382 `hl382.c` modes 1–3 unchanged
+ mode 4 from `native/ldc445.h`). Everything else byte-identical. Off: `Download/x96_uwldc445_off.txt`.

## What
vivo reports `android.lens.distortion = 0` for every lens, so GCam does not correct the 14 mm. 445 corrects GCam's
finished RGB in place (in `acquire.rg`, before `crg212` / JPEG) when the open camera is the UW (`X96ID == '4'`), the buffer
is 3-channel and its long side is 8192 (50 MP) or 4096 (12 MP / DCG). Main, 85 and 200 never pass the size check.
The DNG is not changed.

Model (Android convention, radial, centre principal point, so a 0/180° buffer rotation does not matter):
f = 3369.56 px at 8192, k1 = −0.040415, k2 = 0.012913. Measured 2026-12-20 from 10 checkerboard shots, RMS 2.4 px
(checkerboard reached ~70 % of the half-diagonal; corners are extrapolated, k3 left out on purpose). Same focal length as
the input: corners slightly cropped, no empty borders. 0.96 < g ≤ 1 everywhere, so the native works in place: top half
top-down, bottom half bottom-up, one row buffer + a saved centre row. Host test against an out-of-place remap: max
difference 1 level.

`rg` loads `libx96hl382` itself if nobody did (423 pinned the 382 RAW clip / RGB check off, so `hp278` never loads it);
same `'-'` → `loadLibrary` → `'1'` pattern. 445 (no load) and 445b (a `/proc/self/maps` writability check refused GCam's
write view, `rows=-5`) were superseded by 445c.

## Result (owner, 2026-12-20 20:54, log b0f87d35)
`X96_445 UW lens correction rows=3072` (12 MP, ~0.2 s) and `rows=6144` (50 MP, ~0.84 s) on every UW photo.

Known gap: X96ID is the camera open at final-RGB time. A UW photo still processing after a switch away from UW stays
uncorrected; a main / tele photo is never corrected (size check).

## Build
```sh
cd native && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared \
  -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96hl382.so -Wl,-z,now -Wl,--hash-style=both \
  -Wl,-z,max-page-size=16384 -s -o ../libx96hl382.so hl445.c
cd .. && python3 build445.py XENIUS_X96_444_UNSIGNED.apk XENIUS_X96_445c_UNSIGNED.apk
```
