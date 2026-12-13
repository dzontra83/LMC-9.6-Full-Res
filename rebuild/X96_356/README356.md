# X96_356 — 50 MP frame staging, stage 1 (opt-in)

Exact parent: X96_355 (`f36c104b…0372`). Only `classes5.dex` changes (`acquire.mg160`, Experimental menu item 7,
`marker153` whitelist, startup marker).

Idea (from studying how MSL feeds 40 full-res frames): copy each frame out of the camera buffer and give the camera
its buffer back at once, instead of letting GCam hold up to 30 camera Images until its merge is done.

Switch: Experimental → "50 MP GR1 / GR3: copy frames, free camera buffers at once (356)" (or `Download/x96_stage356_on.txt`).
Off = exactly 355.

When on, in `acquire.mg160` (GCam takes a 50 MP frame), GR3 / GR1 only (`quick_save` ≥ 2):
1. take a libtbin pool buffer (`N.a`, 8192×6144×2, the pool ER already uses);
2. copy plane 0 of the camera Image into it (`ByteBuffer.put`, HAL row stride kept);
3. close the camera Image (`png.close()`), so the camera gets the buffer back;
4. hand GCam an `X96F` wrapper on the copy (stride = HAL stride). GCam's close frees the pool buffer (`N.r`).
GR1: srdef / hot / hl / probe and the Sabre path run on the copy; GR3: the in-place RAW10 pack runs on the copy and
`X96R` gets the png unwrapped from the `X96F` (X96R then owns and frees the pool buffer).
ER / SR unchanged. No free pool buffer, or a camera buffer bigger than a pool buffer → frame stays a camera Image (logged).
Same 30-frame cap, same native code, no warm-up.

Log per frame: `X96_356 staged 50 MP frame: copy N us, camera Image closed; pool buffers in use P, frames waiting Q`.

Checked before building: the native pre-merge (`N.p` / `pm_register`, which would keep camera pointers) is never armed
(`N.n` has no caller; every log shows `reg=-1`); GCam's only `h(prs)` close listeners are reprocess paths.

`python3 build356.py XENIUS_X96_355_UNSIGNED.apk XENIUS_X96_356_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `2e2f212985f04d944aa61b72f052944f0c449b1108bc76bddb24ac036ea8861b`
- APK SHA256 `30098d98a98a7320f63b01e7ce4f266b3408edd0fd2c94fea4b918ed853ff868`
Unsigned; the owner signs.

Next stages (not in this build): 2 = spill staged frames to app storage when RAM is low; 3 = raise the 30-frame cap.
