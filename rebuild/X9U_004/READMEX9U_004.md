# X9U_004 — OPPO Find X9 Ultra on X96_362, J0qZ bundled (no restart on lens switch)

Exact parent: **X96_362** (`ec31ce18…375a`). Changes `classes5.dex` and, when the 3rd argument is given,
`lib/arm64-v8a/libgcastartup.so`.

**1. Everything from X9U_003, now on top of 362:** burst with `agingtest.mode.select` + `mode_index`, GCam requests
untouched, lens roles (static metadata, 50 MP sizes), no vivo keys, ISO caps 12800, 209 caps off. The fixed pcs
were re-mapped from 357 to 362 by aligning the two disassemblies (`apply` +24 / +47, `fire150` +5; pv / valid / 209
unchanged), and every assert still runs. So the Oppo now gets the 358 capture work (burst sizing, shutter wait,
progress ring, stand-in colours, viewfinder recovery), 357 / 360 noise (cuts removed), and 362's tele shutter.
358 adds no vivo keys (checked: no new vivo-key string users), and its opt-ins (`novf`, `gfirst`) stay off.

**2. Tele longer ZSL shutter (362) adapted to the Oppo:** both Oppo teles have role '5', so 362's rule applies to both.
The 70 mm keeps the 20 ms (1/50 s) cap; the **230 mm (real camera id 5, read from the session device) is capped at
8 ms (1/125 s)**. Off for both: `Download/x96_teleslow362_off.txt`.

**3. J0qZ bundled, like Jacob's port:** with `build_x9u_004.py 362.apk out.apk J0qZ96x.so`, GCam's own
`libgcastartup.so` is replaced by the owner's `J0qZ96x.so` (SHA256 `d87387adf61585ff32ee…`, byte-identical to the
lib inside Jacob's APK). Set every lens's custom lib to **Default** (XML `pref_custom_lib_selection_key`, `_2`, `_3`,
`_4` = `Default`): LMC then never copies / swaps a library, so switching lens should no longer restart the app
(the cause of the `EXIT_SELF` restarts on both phones). The lib is an input and is never committed.

Not taken from Jacob: his 32+8 pacing, 10 s waits and slot skip (358's burst sizing replaces our old pacing; his skip
only shortens a wait). Test: GR3 and GR1, main / 70 / 230 mm, single and quick double shots, lens switches during
processing; watch for `X9U_004 …` lines, lost frames, and whether lens switches still restart (`X96_259 LAST EXIT`).

`python3 build_x9u_004.py XENIUS_X96_362_UNSIGNED.apk XENIUS_X9U_004_UNSIGNED.apk J0qZ96x.so`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); other methods equal; new 254 block read.
- classes5 SHA256 `ea097f944cb24b52eac51e670371099500080da5294bfea5eb95486aa9984061`
- APK SHA256 (with the J0qZ lib) `a1d0f00296fef40422ecaf94313c175930c758cd9a39fc60616fe47b11474cb0`
- Sign with `apksigner … --alignment-preserved true`.
