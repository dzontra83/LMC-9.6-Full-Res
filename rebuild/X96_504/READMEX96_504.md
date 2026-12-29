# X96_504: exposure bar after a tap to focus

Parent: X96_503. The OPPO build with the same change is X9U_026 (parent X9U_025).

**What it does.** A tap to focus puts GCam's own exposure bar on the viewfinder, at the place it has when the panel is open (the 1x / 2 buttons make room for it). After the photo the exposure goes back to 0.

- Not touched: the bar goes after 4 s, or with the photo. The zoom buttons come back.
- With a value it stays until the photo is taken (video modes: 4 s after the last change, the value stays while filming). Pinching to zoom takes it off, the value stays until the photo.
- Back to 0 when GCam has all frames of the photo, so nothing changes in the photo itself. A value changed after the press is for the next photo.
- A value set in the panel (sliders icon) stays after the photo, as before.
- Shutter and ISO both set by hand: no bar, GCam has no exposure to correct then.
- Off: an empty file `x96_tapev504_off.txt` in Download.

**How.** `X96Ev504` (new, classes5) chooses the control Exposure in `jrw` without the panel: `jse.g()`, field `i`, `x(false)`, the same steps as `AmbientModeSupport$AmbientController.c`. `jrw.p()` takes it off, `jse.f()` resets it (as the round button of the bar does; it also ends GCam's exposure lock and gives the metering back to the whole picture).
One line each in: `jrw.B` (controls made), `jrw.z` (panel opens), `ila.T` (HDR+ begins a photo), `ila.x` (all frames in), `mrp.e` (tap to focus), `acquire` (press).

GCam's other slider for this (`EvCompView`, switched by the hidden setting `pref_quick_access_controls_key`) is not used: 335 dp high at the right edge, it would lie on the lens buttons, and it brings a white balance slider along.

**Not known from here:** GCam locks the exposure as soon as the bar is moved after a tap and lets the value work on top of the lock. Whether the camera follows is only seen on the phone (log: `X96_504 exposure n, viewfinder ...`).

**Checks.** `test/ev504.sh`: the class itself against stand-ins of GCam's controls, each situation once and 20000 random rounds per seed. verify503.py with this build: photos of all lenses frame for frame as before (its line "only the start line differs" is meant to fail here: the press has a line of its own now). Built twice, same file.

Build: `sh java/build.sh d8.jar apktool.jar`, then `python3 build504.py XENIUS_X96_503_UNSIGNED.apk XENIUS_X96_504_UNSIGNED.apk apktool.jar`.
