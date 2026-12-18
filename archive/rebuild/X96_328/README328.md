# X96_328 — opt-in "gentle" HDR+e burst (fixed 327)

Parent: exact X96_326 (`9f54b792…d07b`). Only classes5.dex changes. Same design as [327](../X96_327/README327.md),
which failed on device: `X96C.result150` got a 4-argument `captureBurst` but kept outsSize 3, so ART rejected the
whole `X96C` class and no 50 MP burst could start (only GCam's own 1-frame picture).

Fix: `result150` outs 3 → 4. The build now asserts every invoke fits its method's outs, and the new
`tools/dex/outsck.py` reports 1 problem on 327 and 0 on 328, 326 and 324.

Experimental item 5 "Gentle HDR+e burst", `Download/x96_gentle328_on.txt` (new name; the 327 file does nothing),
default OFF. With it on, for HDR+ Enhanced bursts of 2+ requests: first request alone, the rest (`X96R328`) from
`result150` when the first result arrives; the watchdog heartbeat is cleared then, so a stall of the rest is caught.
Logs: `X96_328 gentle HDR+e: first frame alone, rest after its result`, `X96_328 rest of burst submitted`.

Test: item 5 on; cold starts with a night HDR+e first shot; check 50 MP JPEGs, the two X96_328 lines per HDR+e shot,
and `X96_324 STALL` count. Also confirm no `VerifyError` / `fire EX` lines.

Checks: methods equal; only fire150, X96C.result150, two X96E onClick, marker153 changed; branches; outs (build
assert + outsck 0); tyck 0; refck 0; APK byte equality/alignment; reproducible.
- classes5 `03e0b0186d9568a1dbbb68137869813625c85183554e8ff839b616b6e01414f7`
- APK (unsigned) `3eb52ceb9a26549b43edf7c408f561506dddaca652cbba38b37659c25eedadfe`
