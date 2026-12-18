# Hand-off — 9.6 line at X96_124 (2026-12-01)

Repo dzontra83/Xenius-FullRes. Latest builds: 9.6 = `rebuild/X96_124`, 8.3 = `rebuild/P393`. Details per build: `history/CHANGELOG.md`.

## Build
- 9.6 base: `LMC9_6_Release_1_Fix2_Snapcam.apk`; 8.3 base: `XENIUS_P174B_UNSIGNED.apk` (not in the repo).
- Native (from `rebuild/X96_124/native`):
  `clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o ../libtbin.so tbin.c`
- APK: `python3 build_x96_124.py <9.6 base apk> <out_UNSIGNED.apk>` (unsigned; owner signs with K13; log builds TBLOG=1, suffix L).
- After helper changes: check every helper method's `outs` against its invoke argument counts (X96_122 shipped `equals` with outs 1 and two args -> VerifyError at start).
- Use a new build number for every fix (three files named X96_122 got mixed up on the phone).

## State of 9.6 (X96_124)
- Panel switch (swipe-down, old Save button): ER (Ed's RawR remosaic, per frame) / SR (vivo remosaic) / GR (quad RAW, GCam remosaics). File suffix `_9.6-ER/SR/GR`.
- GR = merge 3 (Sabre) + LMC "Sabre MTK fix" off + CFA StandardToQuad, only when the rear camera opens in 50 MP mode (key40 1 -> `X96K40`). ER / SR on the user's merge 1 + MTK fix on.
- Frames to GCam: RAW10 packed in place under merge 3 (Sabre low-light variant needs uint8), RAW16 under merge 1. GR has no QSC since X96_115.
- Noise model: x0.30 / x0.10 only for bright ZSL on merge 1; stock for merge 3 / GR and dark ZSL.
- HDR+e exposure floor only in dim light (viewfinder TET >= 10 ms @ ISO 100).
- Final image: 9.6 hands the photo as an InterleavedImageU8 (RGB) to `Linl.<init>`; X96_122+ run defringe (strength 2, 5x5 chroma median pull + purple / green) and a highlight stretch (luma p99.9 -> 245, soft knee 128, gain <= 1.35) there (`native/rgbfix.h`, N.y). Confirmed on the phone with X96_123: `p99.9 210 -> 230`.

## Open
1. Front camera crash (Night Sight on front, GR mode): X96_124 limits the GR CFA / merge override to the rear 50 MP camera. Not confirmed. If it still crashes, get `logcat -d -b crash` right after the crash (LADB, no `-c` in between).
2. Ultra-wide: check that the final-RGB log line also shows for camera 5.
3. vs Ray: highlights better now; Ray's sky is bluer (white balance) — not done. Optional: tune the stretch target (245).
4. RGB defringe + stretch cost about 2 s per 50 MP on the host.
5. The YuvImage paths (Lkfz.c / Lkhc.a / Liiw.a) never run on 9.6; YuvImage.a may also be a private field if they are ever needed.

## Rules (owner)
- English. Unsigned builds. Push to main only when the owner says "Push".
- Never commit vivo / SCAMERA model files or code, J0qZ libs (patched J0qZ96x included), APKs, or MSL code.
- Credits: Ed (RawR) for ER / NTRL / ideas; Ray only for the handheld 1/50 s idea. Never skip or disable the merge.
