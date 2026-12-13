# X96_344 — no double restart when an XML is loaded

Exact parent: X96_343 (`bfee1b18…0e151`). Changed APK entries: `classes4.dex`, `classes5.dex`.

Owner 2026-12-13 09:03 (343 x96.txt): every XML load that switched 12 MP <-> 50 MP restarted the app twice.
Cause: 343 reloads the copied XML into the old process's preferences (to put the stream / HDR mode back). The old
process's X96_076 check (`acquire.chk`) then saw the new Resolution and logged
`X96_076 Resolution toggled ... -> restarting the camera app`, a second restart next to LMC's own.

- classes4 `ModeButton.applyConfigFromPath`, before 343's reload: reflection
  `Class.forName("acquire").newInstance().apply("installed_config", null)`, in its own catch-all (if it fails, the
  load goes on as in 343).
- classes5 `acquire.apply`: event `installed_config` sets System property `installed_config` and returns.
- classes5 `acquire.chk`: returns at once while that property exists. Only the process that is about to exit has it.

Expected log per XML load: one `X96_305 exact ...` start line, no `X96_076 Resolution toggled` line just before it.

`python3 build344.py XENIUS_X96_343_UNSIGNED.apk XENIUS_X96_344_UNSIGNED.apk`
- tyck/outsck/dexlayck/refck: no new findings. Other methods byte-identical (string ids remapped in classes5).
- APK SHA256 `f9ef15306b8984083f6dc717dfc4e9b19990fdf417e94323f64008607eca95fc`
- classes4 SHA256 `8b203785bb3c79a54dfa1685e8de9cc3d5659a81e8ac41babf77cc7c04e5ff5a`
- classes5 SHA256 `ce9dd93caceaece67d5daf622b59b66e65265728c6d05311b6699d210337ea4d`
Unsigned; the owner signs.
