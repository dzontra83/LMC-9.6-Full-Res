# X200U_V3_0: vivo X200 Ultra on X96_499, 50 MP only

Parent: X96_499 (vivo X300 Ultra). Everything of the X300 Ultra build is in; only the way this phone gives its 50 MP frames is its own. Before: V2.4 / V2.6 on X96_174 + 281. No DCG: profile 2 is a second set of 50 MP settings. Three lenses, no 200 mm.
Not tested on the phone yet.

| Camera | Lens | 50 MP frame | `forceSensorMode` quad / SR |
|---|---|---|---|
| 3 | 35 mm | 8192 x 6144 | 4 / 0 (SR: untested) |
| 4 | 14 mm | 8192 x 6144 | 0: the camera puts the colours in order itself, GR1 = SR there, GR3 = merge 3 on these frames. Try as quad: `x2_uwquad_on.txt` (mode 4) |
| 5 | 85 mm | 8160 x 6144 | 1 / none: SR = GR1 |

## This phone's own part (`X96Twin`, `X96Phone`, `X96Hold`, `patch200.py`)
Nothing may run beside its 50 MP stream (probes v10, v11), so a photo needs a camera session of its own. V2.4 did it with fixed waits of 300 ms and one thread for the copies. Now:
- GCam's requests wait in `X96Hold` (472), its viewfinder session is closed, a session with the 50 MP stream alone is opened as soon as the camera says it is closed (as RawR does, Ed), the whole burst goes out, every frame is copied by four threads (`libx96twin.so`) and given back at once (the camera has four buffers), then GCam's session is made again exactly as GCam made it. GCam is not told.
- vivo keys 1 = 1, 33 = 2, 40 = 1 before every session, reader with GPU data buffers only, `forceSensorMode` with the session and on every request: V2.4.
- Focus distance of the viewfinder, OIS on, white balance and lens shading of the viewfinder, because the photo session has measured nothing yet. Frames with the lens on its way are asked for again (at most 8).
- Something goes wrong: frames that never come are taken back (`abortCaptures`), a refused viewfinder is tried again for 9 s, then the screen is made new; after any failure 300 ms more after every session (always: `x2_wait300_on.txt`). A second press and a change of lens wait for the photo.
- Off: decision frame (413, 418), warm-up (282), retry burst (272), DCG. On as on the X300 Ultra: ISO limits, 14 mm lens correction and colour edges (445, 497; same lens numbers), column fix, here also for the 35 mm (same sensor as the 14 mm).

## Checks
- `verify200.py`: whole photos on a simulated X200 Ultra (every thread by itself, four buffers, sessions that take time): 3 lenses, normal and HDR+E, all modes, lens on its way, lost and missing frames, refused and hanging sessions, change of lens, second press, GCam closing the camera at any moment: ALL OK. There: first frame 0.57 s after the press, 17 frames after 1.3 s, viewfinder back after 1.6 s (HDR+E 20 frames 1.5 / 1.8 s).
- `test/native200.py`: ARM code of `libx96twin.so`, source and copy alone in their memory: ALL OK.
- Dex checks: no new notes against 499. Built twice, identical.

## Settings file
Made with `tools/xml_port.py X300U.xml x200u OUT.xml` from the owner's X300 Ultra file (not in the repo): main 3, 4, 5; places 4 and 5 hidden and set to the main camera, so that cameras 8 and 9 are never asked for.

## In the log
`X200U_V3_0 50 MP burst: camera 3, sensor mode 4`, `X200U_V3_0 50 MP photo: viewfinder closed after .. ms, 50 MP session after .., first frame .., 17 of 17 frames after .., copied in .. us each`, `X96_471 viewfinder session again after .. ms`. Trouble: `X200U_V3_0 50 MP session: ...`, `viewfinder session refused`, `camera started again`.

Build: `python3 build200.py XENIUS_X96_499_UNSIGNED.apk XENIUS_X200U_V3_0_UNSIGNED.apk apktool.jar`
