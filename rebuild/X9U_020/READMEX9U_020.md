# X9U_020 — X9U_019 + no grid and more detail on 10x, clean ultrawide, brighter corners (OPPO Find X9 Ultra)

DB on 019 (28 Dec): exposure better, 1x and 3x good, 10x much worse than MSL with a "quad like" pattern, ultrawide pattern still there; the owner: "remove vignetting".

| What | Found | Now | Off file (Download) |
|---|---|---|---|
| Grid, 14 mm and 10x | four pixels share one micro lens; next to edges the left / right (upper / lower) two differ with changing sign, 019's lines step takes out only what is the same along a whole row or column | measured field by field in the finished picture, taken out where it is (columns, rows, both diagonals); `native/grid020.c`, two threads. Pictures without it are only asked | `x9u_grid020_off.txt` |
| 10x merge | GCam was told far too little noise and threw much of the burst away: merge factor 0.55 to 0.67, MSL 0.996 | told noise up in daylight (S + 4e-3, O + 5e-5, fading out as the ISO rises); 14 mm a tenth of it (0.95, MSL 0.994) | `x9u_merge020_off.txt` |
| 10x detail | half of MSL's contrast at 0.10 to 0.13 cycles per pixel | sharpened after the grid is gone, full in daylight, less than half in the dark, bounded by the neighbourhood | `x9u_sharp020_off.txt` |
| 14 mm colour edges | red and blue up to 3.8 px too far out at the short sides | measured and moved back (X96Uw497 of the X300 Ultra, without vivo's lens data) | `x9u_edges020_off.txt` |
| GCam's vignette | on by default, acts only in little light | off | `x9u_corner020_off.txt` |
| Corners in daylight | 0.6 to 1 stop darker than MSL's near the corners, the middle set equal (018, same minutes, all lenses) | the camera's lens correction gets up to 0.65 stops more in the corner on its way to GCam (10x 0.3), 0.1 at half the way, less in little light; `X96Phone.even`, called in `tbt.q` (classes2) | `x9u_even020_off.txt` |

On DB's photos, computed here: 10x contrast from about half to 0.8 to 0.95 of MSL's, grid gone; 14 mm grid gone, colour edges about halved; 1x and 3x nearly untouched. Settings file stays v3.

Not proven here: what the higher told noise does on the phone (look for "SABRE: Average merge factor" in the report) and how the corners look; a stronger correction also lifts the noise there.

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build020.py XENIUS_X9U_019_UNSIGNED.apk XENIUS_X9U_020_UNSIGNED.apk apktool.jar
```
Checks: `verify020.py` (photos frame for frame as 019 on four lenses and both modes, told noise, vignette, lens correction, order of the steps, every off file), `test/native020.py` (ARM code = plain C, known grid goes, no seams, untouched without it), `test/san020.c` clean, dex checks as 019, built twice the same.
