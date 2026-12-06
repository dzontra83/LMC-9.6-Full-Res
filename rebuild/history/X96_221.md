# X96_221 — 219 rev 2 + 30-frame HDR+e in GR1 and GR3 (test)

Owner (15:13): "Can we try 30f?" … "But only for GR1 and GR3". Base is 219 rev 2 (X96_220, GR1 without the Sabre MTK
fix, gave black pictures and is not included). Native lib identical to 219.

Background: GR3 is merge 3 = GCam's **Spatial RGB** (GCam 9.6 merge methods: 0 Wiener filter, 1 Sabre, 2 Spatial Bayer,
3 Spatial RGB — enum `Lsxw;` in classes2), GR1 is merge 1 = Sabre. A GCam 9.6 port merges 30 × 50 MP with Sabre in
~4 s (+ JPEG); GR3 here did 20 frames in 4.3 s, GR1 in 7.3 s (last frame → final RGB).

## Changes (helper only)

- **Frame count:** the X96_076 max-payload hook in 50 MP HDR+e gives GR3 / GR1 (`quick_save` ≥ 2) **30 frames**,
  whatever LMC's "HDR+e frames" setting is (it must be > 0). ER / SR unchanged: LMC's setting, max 25.
  `x96_gr30f221_off.txt` puts GR back on LMC's setting (max 25). Long manual shutter still gets 6 frames.
- **Burst size (X96_157 TRIM):** plans of 26–30 frames get a burst of plan + 2 (30 → 32 = the 50 MP ImageReader's
  32 images); up to 25 stays plan + 3. Before, a plan above 25 kept the 20 + 8 = 28 burst — two short of 30.
- ZSL (non-HDR+e) shots are unchanged (GCam's own frame count).

## What to watch

- Log: `X96_076 GCam HDR+ max payload frames = … -> 50 MP HDR+e: 30`, `X96_147 PLAN_VECTOR frames=30`,
  `X96_157 TRIM initial=20 plan=30 paced=12`, then 30 `hdr+ frame` lines.
- Memory: 30 RAW16 50 MP frames are ~3 GB of buffers (20 were ~2 GB). If GCam or the camera stalls, crashes or drops
  frames, `x96_gr30f221_off.txt` returns to 20.
- Time: compare `last frame → final RGB` with the 20-frame shots (GR3 4.3 s, GR1 7.3 s; tele, 15:22 log).

## Tests

- Byte-code check of both changed blocks (disassembly): GR → 30, ER/SR → min(LMC, 25); TRIM: plan 20 → paced 3,
  25 → 8, 26 → 8, 30 → 12; `v3` (plan, logged) re-derived after the new compare (tyck caught the clobber).
- `test_219.py` on `classes5_221.dex`: 115 checks PASS. `tyck.py`: 197 methods, 0 problems.

## Build

```
python3 patch221.py helper_gen.py        # from the 219 rev 2 helper_gen.py (SHA 5406eb1c…)
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_221.dex
python3 sysz_run.py build_x96_221.py rebuilt_174.apk XENIUS_X96_221_UNSIGNED.apk   # lib = 219's
```

| Item | SHA-256 |
|---|---|
| APK (293,566,144 B, unsigned) | b9b01bc4df94b5ba922266be8efd8801d23ddcb4672ed48e319787315fcf9696 |
| classes5_221.dex | 41c0fa8dbbb4bb10ef682e9d7545f728a064b1b653dbe698ac4689aa23831df0 |
| helper_gen.py (patched) | 9f01932cd5df90d1320e7bb00d45fe68afbaa288732efdeb41f7281ba6702b70 |
| libx96cfa187.so | f6a4dbfbb359aeced735cabfb3481a2bb9d42d95b88780c73157f024fb9a4102 (= 219) |

Everything else: [X96_219](../X96_219/README.md).
