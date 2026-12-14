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

---
# V2.2 — first capture attempt crashed (2026-12-11 21:05, log x96_1 + crash .Prop)
V2.1 worked as far as the session switch: keys set → viewfinder closed → RAW-only session configured → 17-frame burst
submitted → **capture failed after 0.2 s** → viewfinder restored → app crash.
1. **libtbin.so did not load**: `dlopen failed: cannot locate symbol "__aarch64_cas8_acq_rel"`. V2's libtbin.so was
   compiled with outline atomics but linked `-nostdlib`, so it imports 7 `__aarch64_{cas,swp,ldadd}*` helpers that do
   not exist on the phone (BIND_NOW → load fails). `TemporalBinning$N` could not initialise → `X2Switch.copy` threw on
   the first frame. V2's 281-era **libx96cfa187.so** imports 2 of the same helpers and would have failed next (ER).
   `native/patch_libtbin.py`: each helper's PLT stub becomes its exact LSE instruction + `ret` (`native/lse_helpers.s`,
   SM8750 has LSE) and its JUMP_SLOT relocation becomes R_AARCH64_NONE / sym 0. All 27 native libs: 0 helper relocs left.
   (Proper fix when the V2 native source is rebuilt: add `-mno-outline-atomics`.)
2. **Crash**: `X2Switch.restore()` shut down the photo session's executor while callbacks were still in flight →
   `RejectedExecutionException` on `CameraDeviceExecutor` (FATAL). `shutdown()` removed (3 nops).
- Build: `python3 build_x200u_v22.py XENIUS_X200U_V21_UNSIGNED.apk XENIUS_X200U_V22_UNSIGNED.apk` (exact-parent check).
- classes5 `47fb604d3276ae4d84642ae896cc63d3aa98f1fb17059fbfb5f8b4a229fad9a6`; libtbin `ba1d6853…65e3`;
  libx96cfa187 `6bd36328…a9da`; APK (unsigned) `ffd1c9789569bc80bf23bb5c099b093d5be419ef3970bad0519bd6c57b759cf0`.
- Checks: only `restore` changed in classes5, tyck 0, refck 0, APK byte equality / alignment, reproducible.

---
# V2.3 — correct tele RAW geometry (2026-12-11)
V2 inherited 281's StaticMetadata override: every 50 MP camera reported 8192×6144 (pixel array, active area, raw max).
Main and UW (LYT-818) are 8192×6144, but the tele (HP9 binned mode 1) delivers **8160×6144** (probe v5: row stride 16320,
no padding); V2 pads it to the 8192 stride, so GCam treated 32 padding columns as image. V2.3 reports 8160×6144 for
camera 5; main/UW unchanged. Log: `X200U static metadata -> main/UW 8192x6144, tele 8160x6144 ...`.
- Build: `python3 build_x200u_v23.py XENIUS_X200U_V22_UNSIGNED.apk XENIUS_X200U_V23_UNSIGNED.apk`
- classes5 `2fb1122adee6832a96443869419ab4fce8585dc53d16a6e9a787aa263e6c5fc3`; APK (unsigned)
  `e737ccaf97d71dd82142d21d40560002c6935e66381525aca4cafdd123991131`. Only `acquire.apply` changed; tyck 0, refck 0, reproducible.
- Open: confirm the main/UW active array really is the full 8192×6144 (probe v1 characteristics files
  `Download/x200probe_*.txt`, key SENSOR_INFO_ACTIVE_ARRAY_SIZE_MAXIMUM_RESOLUTION) — on the X300 it was 8160×6128.
- Test: one tele 50 MP shot; right edge should have no stripe/band; JPEG width ≈ 8160-based.

---
# V2.4 — copied tele frames match the 8160 geometry (2026-12-12)
**Status: CONFIRMED by the X200U tester (2026-12-12, "it's fine"). Final X200U build for now — the tester will not use it much; no further X200U work planned.**

**V2.3 result: FAILED on device** — tele 50 MP HDR+ saved nothing. Log (Download/x96.txt, 2026-12-12 15:45): all 17 tele
frames copied and handed over as `Image-RAW_SENSORw8192h6144`, then libgcam
`CheckPayloadBaseFrameSize: Actual size of image at this point (8192, 6144) does not match the size of the active area
(8160, 6144)` → `FatalError` → shot aborted, no JPEG. Cause: V2.3 changed only the static metadata; the copied-frame
wrapper `X2CopiedImage` still answered `getWidth()` 8192 and `getCropRect()` 0,0,8192,6144.
Fix: `X2Switch.snapshot()` (which already picks w = 8160 tele / 8192 main, UW) also stores it as System property
`X2w`; `X2CopiedImage.getWidth()` returns `X2w` (8192 if absent) and `getCropRect()` uses `getWidth()`. Row stride stays
16384 bytes (tele rows padded to it, CFA phase kept) — the same 8160-wide / 16384-stride layout the X300 tele uses
(X96_306). Main/UW unchanged.
- Build: `python3 build_x200u_v24.py XENIUS_X200U_V23_UNSIGNED.apk XENIUS_X200U_V24_UNSIGNED.apk`
- classes5 `e3876f972ad7f974dd1bf7278ad970f3e2babde4fde0159e42c5798ebd0d4fa0`; APK (unsigned)
  `e587ec5e9165a9d2ef0a1e5d420443e7ed4bb40151a6950a7a05fdc3cd6aee0d`. Changed: `X2CopiedImage.getWidth`,
  `X2CopiedImage.getCropRect`, `X2Switch.snapshot` (outs 3). tyck 0, refck 0, outsck 0, dex layout 0, APK byte equality.
- Test: one tele 50 MP shot (bright scene). Expect `hdr+ frame … -> Image-RAW_SENSORw8160h6144`, no
  `CheckPayloadBaseFrameSize`, a saved JPEG, and no stripe at the right edge. Then one main shot (still w8192).

# V2.5 — X300 noise / sharpness defaults + done toast (2026-12-14)
Owner: "update X200 Ultra with new goodies … all the goodies that are set for noise model, everything you can add".
V2.4 is X96_174 + 281 code, so only what exists there changes (`build_x200u_v25.py`, parent exact V2.4):
1. 267 ZSL ISO noise scaling OFF by default (as X96_357; back with `x96_noiseiso267_on.txt`).
2. 243 HDR+e daylight noise cut OFF by default (as 357; `x96_hdrenoise243_on.txt`); 131 HDR+e x0.5 kept (= X300's 242).
3. 154 ZSL noise cut S x0.38 / O x0.22 removed (as X96_360); log `X96_360 ZSL noise cut removed (154)`.
4. GR1 per-ISO Sabre sharpness x1.15 / x1.075 / x1.00 → x1.05 / x1.025 / x1.00, all lenses (as X96_364).
5. Toast "Captured - you can move the phone" when all 17 RAW frames are copied and joined (X2Replay.run, main thread;
   context by reflection, no new method ids). Off: `x96_donetoast365_off.txt`. Log `X200U V2.5 all 17 frames in`.
Marker: per-shot `X200U V2.5 keys set`. Not portable (code not in V2.4): 358 capture / ring, tele longer shutter,
32 + 8 burst, lens skip. Noise strength itself: XML (Grain Intensity 0.8, Shadow Cleanliness 1.5, ISO coefficient 0.5).
- classes5 `5857fc2bc7683a01e83bbb68f7484ca6e12dea9302d282ead0476b7cbcf831a2`; APK (unsigned)
  `789d211dddb245471ac123da351c49467eac63a053a48a6a623aebe8e7ac4067`. tyck / outsck / dexlayck / refck 0 (287 methods);
  only nzw267, apply, sh219, X2Replay.run differ (+ 4 renamed strings); APK byte equality.

# V2.6 — done toast at the right moment (2026-12-14)
V2.5 showed the toast at the shutter replay (all 17 RAW frames copied), but in HDR+e GCam's own capture (ring) only starts
then; frames beyond the 17 are live stand-ins (owner video 20:48). V2.6 (`build_x200u_v26.py`, parent exact V2.4 = V2.5's
items 1-4 + this): `X2Switch.take` (next150 calls it once per frame GCam asks for) counts per shot (per `X2ready` queue);
at GCam's need (HDR+e `X96PSZ`; HDR+ / ZSL LMC ZSL frames + 2, cap 28) it posts `new X2Replay(null)` on the shutter
button; `X2Replay.run` with a null shutter only shows the toast (a real replay remembers its shutter in `X2T6S`).
Logs: `X200U V2.6 GCam has every frame it needs: done toast posted`, `X200U V2.6 done toast shown`; marker
`X200U V2.6 keys set`. Off: `x96_donetoast365_off.txt`. No toast if GCam asks for fewer frames than the need.
- classes5 `1c32e293e42f6cf67f7beb538a10c4ea049c14d235b901df30509cf389fe6e3f`; APK (unsigned)
  `b1c8f0640a1b3cae5712f1aeb73142d368502178720c5cf6a1600e7c8226c08c`. tyck / outsck / dexlayck / refck 0; only nzw267,
  apply, sh219, X2Replay.run, X2Switch.take differ (+ renamed strings).
