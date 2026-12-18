# X96_316 — opt-in `vivo.control.advance_fullsize = 1` (landscape AF test)

Parent: exact X96_315 (`891c0bf1…3e6e`). Only classes5.dex changes.

- **What:** when `Download/x96_afs316_on.txt` exists or Experimental item 5 *"vivo full-size preview key, main camera
  (316, AF test)"* is ticked, the main camera (ID 3) session gets `vivo.control.advance_fullsize = 1`. This is what
  vivo's stock camera sends together with `ai_highresolution = 1` in its 50 MP mode (see
  [VIVO_CAMERA_KEYS](../../docs/VIVO_CAMERA_KEYS_2026-12-11.md)). UW, tele and TC sessions are unchanged.
- **Log:** `X96_316 session key vivo.control.advance_fullsize=1 (camera 3)` on each main session; startup marker ends
  `X96_316 advance_fullsize opt-in; NO WARMUP`.
- **Code:** `acquire.apply` gets one block before the camera-9 `extLensInfo` check of the session-key block;
  `X96E.onClick` dialog/toggle arrays 4 → 5 (the fifth item is inserted before the existing nop pads).
- **Checks:** methods equal, only the 3 methods changed, branches land on instructions, tyck 0 problems, APK byte
  equality/alignment, reproducible.
- **Test:** switch on → Done (camera restarts). Landscape 50 MP shots on subjects at different distances, then the same
  with it off. Look for `LENS_STATE`/focus-distance jumps in bursts, soft frames, and any session failure or preview change.
- classes5 `8bfcc54c8605290f7016666e03b9e3dad205f48936536e9806f44ce4e30fc07e`
- APK (unsigned) `498798a81133fbd7afc2eb24172b05c77811c83d7d2462ca6aa5a6653403980a`

Usage: `python3 build316.py XENIUS_X96_315_UNSIGNED.apk XENIUS_X96_316_UNSIGNED.apk`
