# X96_315 — Experimental menu: 314 switch in, 250 dark-scene AWB out

Exact parent: X96_314 unsigned APK `af3de8ea…9781`. Only `classes5.dex` changes: the two `X96E.onClick` methods
(the Experimental checklist and its toggle handler) and the startup marker text.

Checklist item 0 was "Auto white balance in dark scenes (250)" (`x96_wb250_auto.txt`). It is now
**"Long HDR+e frames, tripod only: up to 0.5 s (314)"** (`x96_long314_on.txt`). Ticking it writes the LMC pref
`x96x_x96_long314_on.txt`, clears the cached flag and restarts the camera on Done, exactly like the other items.
The 250 marker is no longer in the menu; a `Download/x96_wb250_auto.txt` file or an already-saved pref still works
(its readers, `crg212` and `marker153`, are unchanged). Other items unchanged: 278, 214, 291.

Startup marker: `… X96_314 long HDR+e opt-in; X96_315 menu; NO WARMUP`.

Checks: parent hash; old instructions asserted; label and startup strings each had one user; all other methods
equal; tyck 0 problems; DEX checksums; APK CRC, other entries byte-equal, alignment. Not run: ART, device.
Note for future builds: `reloc306` treats `REPL` string ids as **old** ids (they are remapped); `IN` blocks use new ids.

classes5 SHA256 `f1944b278df888a5293467d51825753bb103a24742bba2686e82f316c7fd49af`
Unsigned APK SHA256 `891c0bf17cf937a1c7474fdc9891201c76df37d5467300e9d531edd480b93e6e`

Build: `python3 build315.py XENIUS_X96_314_UNSIGNED.apk XENIUS_X96_315_UNSIGNED.apk`
