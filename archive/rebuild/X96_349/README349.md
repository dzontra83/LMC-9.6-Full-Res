# X96_349 — XML load keeps the selected lens too

Exact parent: X96_348 (`785bc250…ed11`). Only `classes4.dex` changes (`ModeButton.applyConfigFromPath`).

Owner 2026-12-13 11:32: "when I load xml, it switches the lenses". 343/344 kept stream + HDR mode; the selected lens
(LMC `pref_aux_key`, read by `LensValue.CurrentLens` / `AuxButtonsLayout`) still came from the XML. Now kept as well:
read before the copy (in-memory prefs), written back with the other two keys after the reload, before the restart.

Also found (no build needed): main DCG `refBoost` stayed 200 with 348 (driver ignores the request). GCam's
`tbt.w` builds FrameMetadata digital gain from that boost unless LMC's per-lens **Disable Digital ISO Gain**
(`pref_disable_digital_iso_gain`, main = no suffix) is on → set it ON for main in the DCG XML.

`python3 build349.py XENIUS_X96_348_UNSIGNED.apk XENIUS_X96_349_UNSIGNED.apk`
- other classes4 methods byte-identical; tyck findings = stock (5), outsck/dexlayck/refck 0.
- classes4 SHA256 `7dbe2599370d2759cae4d4beee696fbe9519d26fbc052d6886e3712ce6267281`
- APK SHA256 `b01a5101428fad8948a18256810fe76c446aa74d3c32a319333df3c2e58285d4`
Unsigned; the owner signs.
