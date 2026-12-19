# X96_431 — soft lens switch v2 (opt-in `x96_lens430_on.txt`, same marker)

430 on the phone (19:27): 10 soft switches, cache reset found every time (hco after ~1155 objects, 230–460 ms), but
GCam reopened the SAME camera (3 -> 3, 9 -> 9). MSL also patches classes2 so GCam's back-camera id follows the
selected lens: `Lpoh;->j()` and `Lkzv;->a()` use `LensValue.CurrentLensID()` (Lpoh wraps the back camera's
characteristics `Lpnu`; ours keeps the id cached at start).
431 does it at runtime instead (classes2 untouched): the same walk collects `hco`, `poi` and `poh` objects; hco.g =
false; every back-facing poh gets `a = poi.a(pnx.b(CurrentLensID()))`, i.e. the new lens's own characteristics.
Log: `X96_431 lens soft switch … hco reset=<n> poh->new lens=<n>/<hits> hits, id=<id> scanned=<objects> … ms`.
Only classes7.dex changes (classes4 hook from 430).
