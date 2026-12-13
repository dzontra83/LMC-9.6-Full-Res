# X9U_001 — first build for the OPPO Find X9 Ultra (CPH2841)

Exact parent: X96_356 (`30098d98…f868`). Only `classes5.dex` changes. **For the X9U only**; it is not meant for
the vivo X300U (the vivo line stays X96_NNN). Unsigned; the owner signs.

Lens table (MSL 3.20 reports + Camera2 probe from the tester, 13 Dec 2026):

| Camera ID | Lens | Full-res mode (`com.qti.sensorbps.mode_index`) | 50 MP frame | Role in our code (X96ID) |
|---|---|---|---|---|
| 2 | main 23 mm (7.73 mm f/1.58) | 13 | 8160×6128 | 3 (main) |
| 3 | ultrawide | 5 | 8192×6144 | 4 (UW) |
| 4 | 70 mm | 8 | 8192×6144 | 5 (tele) |
| 5 | 230 mm (34.8 mm f/3.5) | 25 | 8192×6144 | 5 (tele) |

Logical rear camera 0 = [2, 3, 4, 5]; front 1. The earlier X9U port (log `x96_2.txt`, `X96_OPPO` lines) proved
`mode_index` 13 / 8 / 25 deliver RAW_SENSOR full-res frames through our pipeline.

Changes:
1. Camera ID → lens role (2→3, 3→4, 4→5, 5→5) where the vivo code keys per-lens behaviour: `X96ID` (onConfigured),
   the session/outputs hook (50 MP stream added for all four), `X96CAM` (open hook; the ID that is opened is untouched).
   Tele role geometry is 8160×6144: 32 columns of the 8192-wide tele frames are cropped.
2. 50 MP ImageReader 8160×6128 for the main role, 8192×6144 otherwise.
3. vivo vendor keys removed (unknown keys throw on Oppo): 50 MP session keys, burst keys + `forceSensorMode` in
   `fire150`, `forceSensorMode` reads in `X96V.pv` (→ no DCG path).
4. Burst requests carry `com.qti.sensorbps.mode_index` (Integer) by real camera ID.
   Log: `X9U_001 full-res com.qti.sensorbps.mode_index=13 camera 2`.
5. Exposure fix: `valid149` accepted ISO ≤ 3200 (vivo). The X9U viewfinder runs up to ISO ~8000, so night HDR+e
   brackets fell back (`BRACKET fallback reason=invalid_vf`) to the viewfinder policy: 2× viewfinder exposure, ISO cap
   → 200 ms / ISO 1600 on every frame (2.2× GCam's plan, 12× on the reference frame; the "overboard" cathedral shot,
   `FM_MATCH ratio=2.18 / 12.0`). Limit now 12800, so GCam's plan is kept.

Not changed: frame caps (25 ER / 30 GR), memory rule 347 (X9U has ~3.5 GB free; lower LMC HDR+e frames if it
struggles), staging (Experimental item 7, off), all processing.

Test (tester): each lens, 50 MP GR3 ZSL and HDR+e, day and night; send `Download/x96.txt`. Expect
`X9U_001 full-res … mode_index=…`, `X96 RAW50 frame 8160x6128` (main) / `8192x6144`, `FM_MATCH ratio=1.0…`,
no `invalid_vf`. Night HDR+e brightness should now be close to the stock / Ray level, not +2 EV.

`python3 build_x9u_001.py XENIUS_X96_356_UNSIGNED.apk XENIUS_X9U_001_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal; disassembly read.
- classes5 SHA256 `98758792b5806dd112e1bb41bc37a1d76fd2e48989ec72f4b2ddff0f4ca7f81d`
- APK SHA256 `b206e4b323dd93ce6f9001f38c0132f639b79435307e40c9e35a44bc712e2a9e`
