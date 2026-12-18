# X96_317 — Experimental menu ticks for 314 and 316 now work

Parent: exact X96_316 (`498798a8…980a`). Only classes5.dex changes (`acquire.marker153`, startup marker).

- **Bug (315/316):** `marker153` reads the menu preference `x96x_<name>` only for names on a fixed list (wb250, hp278,
  rawdump214, bright291). The 314 long HDR+e item (since 315) and the 316 `advance_fullsize` item were not on it, so their
  ticks were ignored; only their Download txt files worked. Device log 0ec301f6: 316 switch ticked at 19:12:36, camera
  restarted, but no `X96_316 session key` line and no `advance_fullsize` in the session.
- **Fix:** two name checks (`x96_long314_on.txt`, `x96_afs316_on.txt`) inserted before the list's "not listed" exit.
- Checks: methods equal, only marker153 changed, branches on instructions, tyck 0 problems, APK byte equality, reproducible.
- classes5 `35db7052e4626c795962b765896653c542910b4a722fb3af83b083260750f778`
- APK (unsigned) `e7e01bb57d82c57344c988f006e0df6773bd09dac960f4cc330f43a6ee1d529c`
