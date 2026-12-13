# X96_347 — no memory wait before a 50 MP burst (342 fix)

Exact parent: X96_346 (`e0ed8567…3f59`). Only `classes5.dex` changes (`acquire.fire150`, startup marker).

Owner 2026-12-13 10:45, log 56ec8852: the session's first 50 MP GR1 ZSL shot waited 15 s in 342's memory check
(`X96_342 WAIT avail=2939 MB need=2988 MB`, then `still short after 15 s … sending anyway`). GCam had already timed
out: 272 retry, NO_MATCH, ~35 BUFFER_LOST, JPEG ~26 s after the tap. 342 counted all 28 frames (20 at once + 8 paced)
although paced frames are requested one per arriving RAW.

New block before the 342 code (342's wait is skipped and never runs):
- need = at-once frames × 96 MB + 300 MB. Enough memory: sent at once, no log (this shot: 20 → 2220 MB < 2939 MB).
- Not enough: **no waiting**. At-once frames cut to `(avail − 300) / 96` (min 6); the rest is added to the paced
  frames (X96N), like 341. Log `X96_347 low memory: avail=… MB need=… MB, at once 20 -> N, paced +M`.
- Main-thread guard and X96N type check as in 342; no MemAvailable line → unchanged.

`python3 build347.py XENIUS_X96_346_UNSIGNED.apk XENIUS_X96_347_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck 0; other methods equal.
- classes5 SHA256 `fc486b5fcf9be63369befe78af511806e80ea4e59d0f51bbababe12fe1830999`
- APK SHA256 `92ef0c2e886a90edd10284937c6726289795c5d4e1157a49916eedd79991182e`
Unsigned; the owner signs.
