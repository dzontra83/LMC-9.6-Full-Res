# X96_222 — 221 with GR1 / GR3 frame counts from LMC's settings (HDR+e and ZSL)

Owner (15:50): "I want to follow LMC request, nothing hard coded" … "see about ZSL 30f, also to control from LMC
request". Base is X96_221. Native lib identical to 219.

## Why 221 stalled (log ddab2e5f)

- GCam's ZSL frame count had been raised above 20 in LMC. The ZSL burst is 20 frames, and since X96_199, ZSL only
  sends paced captures to replace lost frames. GCam asked for frames 21+, waited 3 s for each, then got 12 MP
  frames. The stuck shot kept 20 of the 32 50 MP reader images.
- The GR1 HDR+e 30 shot after it only got 12 images (32 − 20) and stalled. A GR1 HDR+e 30 shot with no stuck shot
  before it works (owner, 15:30, EXIF frame count 30).

## Changes (helper only)

- **HDR+e (X96_076):** GR3 / GR1 use LMC's "HDR+e frames" setting (221 forced 30). It is limited to 30 because the
  50 MP ImageReader holds 32 images (TRIM: plan 26–30 → burst plan + 2). ER / SR unchanged: LMC's setting, max 25.
  `x96_gr30f221_off.txt` is no longer used.
- **ZSL (X96_222):** in GR3 / GR1, LMC's "ZSL frames" setting (`Lmod/add;->setZSLFrames`) is read when the burst
  starts. If it is above the initial burst (20), the shot gets ZSL − 20 + 2 paced 50 MP captures (2 spare frames),
  at most 32 − 20 = 12. For that shot the X96_199 rule (ZSL paces only to replace lost frames) is lifted. ZSL
  setting ≤ 20: unchanged. Log line: `X96_222 ZSL frames (LMC)=N initial=20 paced on demand=M`.
  `x96_zslpace222_off.txt` = 221 behaviour.
- Above 30 frames (ZSL or HDR+e), GR shots can't get more than 32 images in total; ZSL above 30 will still wait.

## Tests

- `tyck.py classes5_222.dex`: 197 methods, 0 problems.
- `test_222.py` (test_pace199 + 3 checks): 14 pass. Also test_200, test_201, test_219, test_zsl186 pass.
  (test_217 fails on 221 too; it is superseded by test_219.)

## Build

```
python3 patch222.py helper_gen.py      # from the 221 helper (9f01932c…) -> 851b9126…
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_222.dex
python3 sysz_run.py build_x96_222.py rebuilt_174.apk XENIUS_X96_222_UNSIGNED.apk
```

classes5_222.dex 60aa1dda…, APK a348e408f381d138b1829167e69b3263ee977cf66800c1ebfa209208306860b1 (unsigned).

Credits: Ed (RawR); ideas from Ray, MSL (Cocco-san / Bunsaku) and juhana.
