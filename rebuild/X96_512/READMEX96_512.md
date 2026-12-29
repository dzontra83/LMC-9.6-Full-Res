# X96_512 — 200 MP: safe memory limits, and a second test for the unsorted sensor cells

Parent **X96_511**. Owner, 29 Dec: "Is this 200mp remosaiced or unremosaiced from vivo?" (12:08), two photos and a log (12:35), the two zips of the first test (12:53).

## What 511 showed
- **One photo was lost.** 85 mm, dim light, 3452 MB free: 511 took 4 frames, Android ended the app 9 s after the press (reason 3, memory; 393 MB at the last look). 3 frames went down to 249 MB from 2814 and lived.
- Longer shutter (30 ms ISO 56 for 8.3 ms ISO 204), right edge, detail step (0.8 s): as planned.
- **First test of the camera** (`X96Raw511`, both lenses): every frame comes with its colours in order (plain RGGB), with vivo's keys, without the six keys RawR found unneeded, and with sensor mode 0 on the still. Same noise in all three.
- **vivo's own list of sensor modes** (came with the zips, not in this repository) tells why: each lens has exactly one mode of full size (35 mm 16320 x 12256 at 10 pictures a second, 85 mm 16320 x 12288 at 7). It is asked for as "QuadCFA, full field", with no word about sorting, while the 50 MP modes come in kinds with
  and without. So the sensor gives cells, and software of vivo's camera sorts and smooths behind it: 3.7 s a frame on the 35 mm.

## What is new
- **Memory** in MB for 2, 3, 4 ... frames: 35 mm 2200 2700 4200 5000, 85 mm 2200 2700 4000 4400 4800 (511: 35 mm 2200 2600 3400 4200, 85 mm 2200 2600 3200 3650 4100). About 1 GB is left at the lowest point with 4 and more.
- **Second test** (`X96Raw512` in place of `X96Raw511`), only with `x96_200probe_on.txt`: once per lens, the first press takes no photo. It goes through these ways and stops at the first that brings raw cells:

| way | session | still |
|---|---|---|
| now | GCam's | as every 200 MP photo, to compare |
| small+mode | GCam's, the camera told to stay in its small mode | as now, sensor mode 0 |
| bare+mode | the same | none of vivo's keys, sensor mode 0 |
| ai+mode | the same | the keys of the 50 MP still, sensor mode 0 |
| own | our own, GCam's is closed | sensor mode 0 only |
| own+mode | our own, sensor mode 0 on it | sensor mode 0 |
| own+keys | our own, vivo's 200 MP keys and mode 0 on it | the same |

  In our own session three stills at once: how fast do they come when nothing sorts them? Pieces go into `Download/X96_200MP_probe2_35mm_TIME.zip`. When our own session was opened the app starts its camera anew after 3 s. Choosing 200MP in the menu, or a start without the file, allows the test again.

`own` is what RawR (Ed) does for the 85 mm of the X200 Ultra (separate photo session, only `forceSensorMode` 0 on the still, 1/7 s a frame, small YUV stream beside it), `own+keys` his early experiment on the X300 Ultra (docs/vivo-fullres.md). No code of his is in here.

```sh
sh java/build.sh d8.jar apktool.jar
python3 build512.py XENIUS_X96_511_UNSIGNED.apk XENIUS_X96_512_UNSIGNED.apk apktool.jar   # patch512.py
sh java/test/run512.sh PHOTO.jpg ...
python3 verify512.py SMALI5_507 SMALI5_512 GCAM_SMALI...                                  # -q: without the comparison of all other modes
```

## Checks
Not run on a phone yet. Only classes5.dex differs from 511: X96Big508, X96Raw512 in place of X96Raw511, the start line. Dex checks as the parent.
- `verify512.py`: the 511 suite with the new limits, and the second test on both lenses: cells at none, the second, third, fifth, sixth way; the keys of every request and session; what is kept; our session refused; no answer; a camera error inside and in our own session; another lens; GCam clearing its photo meanwhile; the photo after it,
  also after a new start; once per lens. Every other mode on every lens call for call as in 507.
- `java/test/run512.sh`: the 511 tests with the new limits; what lies in the file is what was in the frame.
