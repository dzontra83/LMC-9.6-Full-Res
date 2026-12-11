# XENIUS X200U V2.1 — VerifyError fix (V2 only produced 13 MP photos)

## What went wrong in V2
Device log (2026-12-11 20:36, X200 Ultra): every session/request hook logged
`VerifyError: Verifier rejected class X2Switch: X2Switch.click(Object) failed to verify: [0x4E] register v5 has type
java.lang.Object but expected ShutterButton`. ART rejects the whole class, and `acquire.apply` calls `X2Switch.click`,
so every hook threw: no key gate, no RAW-only session, no 50 MP burst. GCam saved its normal binned 4096×3072 output
(12.6 MP, "13 MP").

Cause: `x200_switch_v2_gen.py` line 54 stores the `click(Object)` argument into the `ShutterButton` field without a
`check-cast`. The only caller (`acquire.apply`) checks `instance-of ShutterButton` first, so the cast always succeeds.

## Fix
- `X2Switch.click`: `check-cast v5, ShutterButton` before `iput-object v5, v3, X2Switch.shutter`. Nothing else changed.
- Generator fixed the same way: `x200_switch_v21_gen.py` (original V2 generator + README kept in `v2_source/`).
- New checker `tools/dex/refck.py` (reference types vs class hierarchy — what ART rejects and tyck.py could not see):
  V2 → exactly this 1 problem in 287 helper methods; V2.1 → 0. (X96_324 → 0.)

## Build
Parent: the owner's signed V2 APK (`3dd7c1be…b4ea`, classes5 `e9adb7ca…c94d`) — the only V2 copy available.
`python3 build_x200u_v21.py XENIUS_X200U_V2_HDRPLUS_UNSIGNED_sign.apk XENIUS_X200U_V21_UNSIGNED.apk`
Signature files (META-INF/ANDROID.*, MANIFEST.MF) removed → unsigned; owner signs.
- classes5 `07b327d908e0e88dd425b0213137d6b0d75a48954d539b6f2e971405a11dcc1a`
- APK (unsigned) `38f64ed1f3d8e32846983056265d0e4dc3e75d4f06e35a61fb4b086ada00eec0`
Checks: methods equal, only `click` changed, branches on instructions, tyck 0, refck 0, APK byte equality /
alignment, reproducible. `reloc306.py` here reads the type-list count from the input DEX (was X96's fixed 198; V2 has 220).

## Test (from V2 README)
Force stop after installing. ER, 50 MP, HDR+ **On** (not Enhanced), HDR+ frame count ≤ 15, main camera, bright scene,
one shutter press. Expected log: no `VerifyError`; `X200U V2 keys set: 1=1, 33=2, 40=1`, `recorded original GCam
SessionConfiguration`, `shutter accepted`, `RAW-only session configured`, `submitted 17-frame metered RAW16 burst`,
`RAW frames copied /17: 17`, `RESTORED original GCam viewfinder`, `all 17 copied RAW frames and exact results ready`,
`real copied RAW50 handed to GCam HDR+`, then a JPEG with 50 MP dimensions.

## Known risk to watch (not fixable without a device run)
`X2CopiedImage` / `X2CopiedPlane` subclass `android.media.Image` / `Image.Plane`, whose constructors are hidden API.
If the log shows `NoSuchMethodError`/`IllegalAccessError` around `X2CopiedImage.<init>` the copied-frame wrapper needs a
different design.
