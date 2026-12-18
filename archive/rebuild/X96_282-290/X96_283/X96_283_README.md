# X96_283 — GR1 sharpening, UW ZSL exposure, RAW column gain matching

Parent: owner/ChatGPT X96_282 hotfix, not reverted Claude 282. Parent APK SHA256 c33f8d1e5d90f184267d326a48ec5c32dfccef607f6508f809eb9ffd93aa0331. Parent helper SHA256 0f11e9be1b77fd8da4bb82be4a95766d578a220b2c60138cd9dc16bae8c8c040. Handoff: docs/X96_265_HANDOFF.md update 2026-12-09 18:00. No repository push.

- GR1 sharpening: 1.10 below ISO 800, 1.05 at 800–1599, 1.0 above. Initial mode-open boost 1.10. Same existing native table rescale, no ER/SR/GR3 sharpness change.
- UW 50 MP auto ZSL: reuse 255 exposure trade (ET*ISO preserved subject to integer rounding, ISO floor 50, ET cap 33.333 ms for the balancing pass; never shorten a longer existing exposure). Example 4.9 ms ISO72 -> 7.056 ms ISO50. No claim this is motion-aware or a new AE algorithm; HDR+e and tele unchanged, manual shutter and existing disable marker honored. Uses existing floor pending device validation on UW. This is a ZSL-only adjustment, not an overall brightness boost. Log `X96_283 main/UW ZSL longer shutter ET=`. Disable existing main/UW rule with `Download/x96_zslslow254_off.txt`.
- GR1 and ER: new original stripe283 fixed-pattern gain correction before native remosaic / GCam ingestion. Estimate odd/even residual in each of the four Quad Bayer phases (separate two greens) after subtracting local linear horizontal gradient; reject texture/edge, saturated, and low signal samples. 16 spatial tiles, at least 12 valid tiles per phase and 75% agreement, threshold 0.35% half-pair mismatch, reject >6%, clamp half-pair mismatch to ±4%. Symmetric reciprocal gain around phase mean above black64, preserve clipped and black samples, no spatial interpolation. Main 8160x6128, tele 8160x6144, UW 8192x6144; active region only, safe direct/writable buffer/capacity checks. Not applied to GR3, SR or 12MP. Log `X96_283 RAW_COLUMN phases mask=` when applied (1,2,4,8 are the four positional phases). Disable `Download/x96_stripe283_off.txt` (reopen camera). No new colour correction enabled; this is raw fixed-pattern calibration. Real-scene repeating structure could bias an estimator; A/B device data required. No real stripe amplitude or performance measurement available on device yet.
- 282 warmup, retry, fallback, processing and other settings preserved. APK comparison against 282 shows only classes5.dex and libx96cfa187.so changed. No APK, native binaries, logs or DEX in source patch.

## Host validation
25 test_281 + 24 test_282 + 35 test_283 PASS. Register and reference checks 247 methods, 119 valid try ranges. Native stripe tests under ASan/UBSan: clean gradient and edge bit-exact, three phase biases reduced from +2.523%, -1.689%, +3.111% to +0.116%, +0.013%, +0.011% on synthetic data; unstriped phase unchanged; black/clipping/stride padding preserved; repeat, localized mismatch, dark frame and geometry checks pass. APK ZIP entries verified, no signing block or v1 signatures. Not device-tested.

## Rebuild
From repository snapshot `rebuild/X96_281`, copy these files into matching paths. On exact 281 first apply `python3 patch282.py helper_gen.py`; on already patched 282 skip it. Then:

```
python3 patch283.py helper_gen.py
cat native/stripe283_jni.inc >> native/cfa187.c  # once only
BASE=/path/to/XENIUS_X96_174_GR_EXPOSURE_UNSIGNED.apk
python3 patch_dex187.py "$BASE"
python3 patch_dex192.py
python3 patch_dex205.py
unzip -p "$BASE" classes4.dex > classes4_orig.dex
python3 patch_dex217.py classes4_orig.dex classes4_217.dex
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_283.dex
python3 test_281.py classes5_283.dex
python3 test_282.py classes5_283.dex
python3 test_283.py classes5_283.dex
clang -O2 -fsanitize=address,undefined -o /tmp/test_stripe283 native/test_stripe283.c -lm
/tmp/test_stripe283
clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c
(cd native && python3 gen_x217_glsl.py && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o ../libx96cfa187.so cfa187.c x217gl.c)
python3 build_x96_283.py "$BASE" XENIUS_X96_283_UNSIGNED.apk
```

APK SHA256 46022d872d064f79e786784712b73d2b6430896e6f2ee7a8e342869e14215408; 293706718 bytes. Sign with K13. Test same scene with UW ZSL, GR1 all lenses and ER. For stripe A/B use disable marker and same lens/exposure. Send originals and x96.txt, ideally 214 RAW dump (note GR dump is after correction, ER dump before correction, compare with correction disabled). Check first-shot 282 behavior remains stable.
