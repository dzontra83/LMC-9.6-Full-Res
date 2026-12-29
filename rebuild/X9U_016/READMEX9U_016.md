# X9U_016: OPPO Find X9 Ultra on X96_499, 50 MP only

Parent: X96_499 (vivo X300 Ultra). Everything of the X300 Ultra build is in; only the way this phone gives its 50 MP frames is its own. Before: X9U_015 on X96_451. No DCG: profile 2 is a second set of 50 MP settings.
Not tested on the phone yet.

| Camera | Lens | 50 MP frame | Sensor mode quad (ER, GR3, GR1) / SR | Lens of our code |
|---|---|---|---|---|
| 2 | 23 mm (1x) | 8160 x 6128 | 13 / 5 | 3 main |
| 3 | 14 mm (0.6x) | 8192 x 6144 | 5 / 0 | 4 |
| 4 | 70 mm (3x) | 8192 x 6144, used 8160 | 8 / none: SR = GR1 | 5 tele |
| 5 | 230 mm (10x) | 8192 x 6144, used 8160 | 25 / 0 | 9 longest tele |

SR is new here: the modes in which the camera itself puts the colours in order (list: RawR, Ed). ER is Ed's Detail remosaic as on the X300 Ultra.

## This phone's own part (`X96Phone`, `X96Key`, `X96Raw10`, `patch016.py`)
- Lens numbers through `X96Phone.put / role / suffix`; LMC's settings go by the lens buttons.
- Burst: `com.oplus.engineercamera.agingtest.mode.select` + `com.qti.sensorbps.mode_index` on every 50 MP request; no vivo key anywhere. All frames at once, as many as GCam needs.
- Session as in 013 to 015: OPPO's two keys among GCam's session parameters (`x9u_oplusis012_off.txt`), kind 32777 (`x9u_ses32777_015_off.txt`), OIS on in the viewfinder (`x9u_vfois007_off.txt`).
- Exposure: ISO up to 12800, a frame at most 200 ms, HDR+E plans over 200 ms become 200 ms with more ISO, 70 mm at most 1/50 s, 230 mm at most 1/125 s in a normal photo. The X300 Ultra's ISO limits (209, 367, 468) are off.
- Frames with the lens on its way stay out and are asked for again, at most 8 (`x9u_lensskip005_off.txt`; 005 only skipped them).
- 70 mm noise S x 8, O x 40 (`x9u_3xnoise013_off.txt`).
- **GCam's small frames in RAW10** (`X96Raw10`, `libx96raw10.so`; RAW on Auto = RAW10, that is what DB uses): the frame a photo is planned on is put in quad order (187; without it GR1 / GR3 photos are planned about 1.5 EV too dark, probably so in 007 to 015 with DB's settings), blown lamps (483) and movement (490) are seen. With RAW16 these steps run as on the X300 Ultra.
- Off: DCG, vivo keys, decision frame (413, 418), AF temperature (404), 14 mm lens correction and colour edges (445, 497: made for the vivo's lens), column fix (283, on with `x9u_stripe283_on.txt`), the quad merge of 015 (the X300 Ultra's is used).
- Zoom chain (classes8) of X9U_007 to 015.

## Checks
- `verify016.py`: whole photos on a simulated phone, X96_499 and this build side by side: 4 lenses, normal and HDR+E, first and second photo, all modes, lens on its way, lost frame, dark plans, small frames in RAW16 and RAW10 (same answers): ALL OK. The phone refuses vivo keys and gives 50 MP only with both mode keys right.
- `test/native016.py`: ARM code of `libx96raw10.so`, every frame alone in its memory: ALL OK.
- Dex checks: no new notes against 499. Built twice, identical.

## Settings file
Made with `tools/xml_port.py X300U.xml x9u OUT.xml` from the owner's X300 Ultra file (not in the repo): main 2, 3, 4, 5; look, library and patches of the X300 Ultra; GCam's streams (RAW, viewfinder format, camera level) as DB has them; 10x black level 64.

## In the log
`X9U_016 session of camera 2, kind 32777`, `X9U_016 50 MP burst: camera 2, sensor mode 13`, `X9U_016 GCam's small frames are RAW10: ours read them too`, `X96_187 GR_METER RAW10 standard->quad ... rc=1`. Trouble: `EX`, `CAPTURE_FAILED`, `RAW10 ...: -2`.

Build: `python3 build016.py XENIUS_X96_499_UNSIGNED.apk XENIUS_X9U_016_UNSIGNED.apk apktool.jar`
