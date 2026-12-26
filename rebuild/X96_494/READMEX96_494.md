# X96_494: every lens reads its own settings at the start of the app too (zoom jump in DCG)

Parent: X96_493. Changed in the APK: classes (`ikh`), classes2 (`pnt.l`, `tbt`), classes4 (`LensValue`, `update_data`, `c2a.getC2apiPref`) and classes5 (`X96Side494` is new; `acquire`: 448d suffix step, camera open, start line).

## The fault
85 mm in DCG: after switching FILTERS on or off the picture was sometimes zoomed. The log shows why: the camera key `vivo.control.forceSensorMode` was 17 (the 35 mm's value) instead of 19.
FILTERS closes and starts the app. At every start GCam goes through all cameras twice, rear ones first, front one last (data sheets in `tbt.x`, converters in `ikh`). LMC has one switch for the whole app, `base.sCam` (0 rear, 1 front), and it follows the camera GCam looked at last. A lens setting read in those milliseconds by another thread gets the front camera's name, which has no lens in it, so it gets the 35 mm's value.
The LUT has nothing to do with it. It happened now and then before 492 too; FILTERS just restarts the app much more often.
448d set the lens suffix for all threads while a data sheet was made; that was wrong in the same way.

## The fix (`X96Side494`)
- While a data sheet or a converter is made, side and lens suffix belong to that thread only. Everyone else keeps reading for the lens in use.
- In the list over all converters LMC's settings step, with the patcher in it, runs only for the side in use. Before, the front camera ran it last and left the 35 mm's patcher values behind (then 473 had to take them out).
- When a camera opens, and before its camera keys are read, the switch is checked and put right.

Off: file `x96_side494_off.txt` in Download, then start the app again.

Log: `X96_494 start list: settings of the front side left out, the other one is in use` (normal, at each start), `X96_494 camera 5, opens|camera keys: switch stood on front, put right` (the safety net had to step in).

## Checks here
- `verify494.py`: LMC's own code in the simulator, DCG, 85 mm, a second thread reads the lens settings at every single step of the start. 493: 209 of 270 reads wrong, 17 left standing at the end. 494: 0 of 442 wrong, always `_p2_3` and 19. The patcher runs for the 85 mm only. Also: front camera and back, a wrong switch, off file as 493.
- The build compares every method: only the ones named above changed. Bytecode checks: no new notes. Built twice, identical.

On the phone (26 Dec): 16 starts of the app, the 85 mm had its own sensor mode every time; owner: "All good".

## Build
`sh java/build.sh d8.jar apktool.jar`, then `python3 build494.py XENIUS_X96_493_UNSIGNED.apk XENIUS_X96_494_UNSIGNED.apk apktool.jar`
