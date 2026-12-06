# X96_237 — no scene-light EV offset in manual-shutter shots

Base is X96_236 (`../history/X96_236.md`). Owner 11:00: "Does it make sense to remove -ev in custom ss/iso mode?"

The 230 / 231 ZSL EV offset (main −0.2 … −0.7, tele −0.1 … −0.3 by scene light) is an automatic brightness choice.
With GCam's manual shutter the user sets the exposure, and the offset was still added (EXIF of the 10:56 / 10:58
manual 1/8 s GR1 shots: −0.67). From 237 the offset is skipped while a manual shutter is set; the user's own EV
slider still applies.

- Manual shutter = Properties `X96MANUALNS` (X96_144: GCam Pro shutter slider above 100 ms). A manual shutter of
  100 ms or shorter, and manual ISO alone, are not detected there and keep the offset.
- Marker `x96_manualev237_keep.txt`: keep the offset in manual shots (236 behaviour).
- No log line in manual shots (the offset line is written only when an offset is applied).

## 236 test result (10:56–10:58 set, indoor, handheld)

| Shot | 236 changes | Sawtooth per tile |
|---|---|---|
| 10:56:31 manual 1/8 s | on | 6–12 % (few tiles with detail) |
| 10:58:28 manual 1/8 s | off | 3–7 % |
| 10:56:50 auto | on | 4–6 % |
| 10:58:40 auto | off | 4–6 % |

The manual pair is handheld at 1/8 s: soft, framing differs, only 3 tiles comparable (9.2 % on vs 3.4 % off). No
benefit of 236 is shown; if anything the gate looks worse. 236 stays as built; the owner can keep both 236 markers
(235 behaviour) until a braced dusk pair decides.

## Build

- `python3 patch237.py` on the X96_236 helper_gen.py (2dab32fc…) → e81b6c89…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_237.dex`; tyck / refck: 208 methods, 0 problems.
- Tests: `test_237.py classes5_237.dex` 56 checks (234's 52 + manual shutter main / tele unchanged, user slider kept,
  keep marker); native unchanged from 236.
- `python3 sysz_run.py build_x96_237.py rebuilt_174.apk XENIUS_X96_237_UNSIGNED.apk`
  → SHA-256 1d40eb3ad5eb90dfbcff3df60c8aeacc8023ec4e131af51fd1aa995c1064bbee (unsigned).
