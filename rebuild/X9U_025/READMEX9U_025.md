# X9U_025 — X9U_024 + viewfinder of 3x and 10x in the kind of session 32943 (OPPO Find X9 Ultra)

**Asked for on 28 Dec:** "Check how MSL runs 3x and 10x and are stable", then "Yup, build".

## What MSL does
Its settings for this phone put the viewfinder of all rear lenses into the kind of session 32943 (0x80AF). 32777, OPPO's "Professional" kind that makes ours grey and flat on 3x and 10x, it uses only for the 50 MP photo: it closes the viewfinder's session, takes the photo in one of its own and opens the viewfinder's again. OIS on, noise reduction, edges, sizes and cameras of its viewfinder are the same as ours; there is no digital stabilisation. Looked up only, nothing taken from it.
`opmode_photo_key` 32943 stood in DB's own settings file too, but LMC 9.6 never hands it to the camera (see X9U_017).

## Now
3x and 10x open their session as 32943, photo mode, 50 and 12 MP. The 50 MP photo stays in the same session, as before, so there is no switching. Not known before DB tries it: whether this kind takes our 50 MP stream, its colours, how steady it is. So every lens has to prove it (`X96Kind025`):

| What happens | Then |
|---|---|
| the camera refuses the session | the same session at once in 32777, GCam does not notice |
| no picture for 5 s | the app starts again by itself, in 32777 |
| not one 50 MP frame 10 s after the press | the same |
| the app ends twice before the first pictures | 32777 |

32777 stays until the phone has been restarted, then 32943 is tried again. A kind that has worked is not blamed for a camera that hangs later.

- The veil step of 023 is off in 32943: DB sees what the camera gives.
- 10x: if the camera hands out the flat colour matrix in 32943 as well, 021's correction works there too; it leaves a normal one alone. The matrix is in the log.
- 1x, 14 mm, video, the other modes: as 024.

Off: `x9u_vfmode025_off.txt` in Download (close the app once): 32777, as 024. Settings file stays v3.

Log: `X9U_025 3x, 50 MP: the viewfinder is in kind 32943`, `the first picture ... ms after the session`, `kind 32943 works in the viewfinder`, `its 50 MP frames come in kind 32943 too`, `colour matrix of camera 4 in kind 32943: ...`, or why it went back.

Changed: classes5 (`X96Kind025` new; `X96Phone` type, colour, burst, moving, kind; one call in `X96View498.seen`; start line), classes2 (`pmz.d` opens the session through `X96Kind025.create`).

```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build025.py XENIUS_X9U_024_UNSIGNED.apk XENIUS_X9U_025_UNSIGNED.apk apktool.jar
```
Checks: `test/kind025.sh` (a made-up camera that takes the kind, refuses it in each way Android knows, is gone, sends no pictures or no frames; app and phone started again), `verify025.py` (kind per lens and mode, photos frame for frame as 024, colours), `verify024.py` and `verify022.py` with this build, dex checks as 024, built twice the same. Not checked: a real phone.
