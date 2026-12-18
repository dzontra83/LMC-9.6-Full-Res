# X9U_004 — OPPO Find X9 Ultra on X96_362, burst 32 + 8

Exact parent: **X96_362** (`ec31ce18…375a`). Changes only `classes5.dex` (the J0qZ lib is not bundled; it stays LMC's custom lib as before).

**1. Everything from X9U_003, now on top of 362:** burst with `agingtest.mode.select` + `mode_index`, GCam requests
untouched, lens roles (static metadata, 50 MP sizes), no vivo keys, ISO caps 12800, 209 caps off. The fixed pcs
were re-mapped from 357 to 362 by aligning the two disassemblies (`apply` +24 / +47, `fire150` +5; pv / valid / 209
unchanged), and every assert still runs. So the Oppo now gets the 358 capture work (burst sizing, shutter wait,
progress ring, stand-in colours, viewfinder recovery), 357 / 360 noise (cuts removed), and 362's tele shutter.
358 adds no vivo keys (checked: no new vivo-key string users), and its opt-ins (`novf`, `gfirst`) stay off.

**2. Tele longer ZSL shutter (362) adapted to the Oppo:** both Oppo teles have role '5', so 362's rule applies to both.
The 70 mm keeps the 20 ms (1/50 s) cap; the **230 mm (real camera id 5, read from the session device) is capped at
8 ms (1/125 s)**. Off for both: `Download/x96_teleslow362_off.txt`.

**3. Burst 32 + 8, as in Jacob's port:** 32 requests at once, then 8 paced (40), instead of 358's "6 at once, then one per
arrived frame", which was measured on the vivo driver (it keeps 6 full-size buffers ready). The Oppo driver behaves
differently, and X9U_003 (355's 20 + 8) and Jacob's 32 + 8 both captured fine on it. `fire150` pc 2003 `const/16 v4, 20 -> 32`
(the PACE log now says `initial=32 paced=8 total=40`), and the `x96_burst358_off.txt` branch is flipped, so 358's sizing is
opt-in: `Download/x96_burst358_on.txt`. GCam merges the same number of frames as before; the extra frames are released.
The shutter wait, ring, stand-in colours and viewfinder recovery of 358 stay on.

Not taken from Jacob: the bundled lib, 10 s waits and slot skip (his skip only shortens a wait). Test: GR3 and GR1, main / 70 / 230 mm, single and quick double shots, lens switches during
processing; watch for `X9U_004 …` and `X96_158 PACE base initial=32` lines and lost frames.

`python3 build_x9u_004.py XENIUS_X96_362_UNSIGNED.apk XENIUS_X9U_004_UNSIGNED.apk`
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); other methods equal; new 254 block read.
- classes5 SHA256 `8eff778e0911b90b9a2107ff8fc7706588fd356152831bdf213d06a247272c38`
- APK SHA256 `b47ab75c39d3192f8fde5203d6c977427c1c16bb09b3268d7432db902d8c987f`
- Sign with `apksigner … --alignment-preserved true`.
