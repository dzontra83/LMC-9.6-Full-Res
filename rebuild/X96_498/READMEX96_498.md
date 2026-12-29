# X96_498: sharper viewfinder, faster 14 mm

Parent: X96_497. Changed in the APK: classes2 (`nip`, `nrj`, `pne`, `pdn`), classes5 (`X96View498`, `X96Str498` new, one call in `acquire.stripe283`, start line), `libx96str498.so` new.

## 1. Viewfinder 1920 x 1440 (was 1440 x 1080)
- GCam picks the size itself (`nip.b`): from the camera's list, the one next to the width of the screen, but in 4:3 never more than 1080 lines. The X300 Ultra's screen is 1440 wide, so the picture was enlarged by a third. Only that limit is raised (to 1440).
- Only the rear lenses, Photo, 4:3. Front camera (it gave CAMERA_ERROR with this size in `tools/x300u_front_probe`), video, 16:9, Portrait, Night Sight: as before. Photos are not affected: they come from the RAW stream.
- It follows the display setting of the phone: 1440 wide -> 1920 x 1440, standard setting (1260 wide) -> 1632 x 1224 (seen in the first log, 27 Dec), 1080 wide -> 1440 x 1080 as before. The log line `offers in 4:3: ... used` names the largest size that is allowed, `viewfinder pictures` the one GCam took.
- Whether a lens takes the size together with the 50 MP stream only the phone can tell. Each lens and profile (50 MP / 12 MP) proves it once with 30 pictures. Until then: session refused = old size for good and the app starts again by itself (not while a photo is processed); camera error, no picture for 6 s, or the app died = the same after the second time. After two camera errors on lenses that have worked: old size until the app is closed. Kept in the app's own settings file `x96view498`; clearing the app's data forgets it.
- Off: `x96_view498_off.txt` in Download (close the app once).

Log: `X96_498 camera 3 offers in 4:3: ...` (the camera's own list, time per picture), `viewfinder pictures 1920x1440, the first one .. ms after the session`, `camera 3, 50 MP: the larger viewfinder works`, and when the lens is left: `viewfinder 1920x1440: n pictures, .. ms apart, n times more than 60 ms, longest .. ms`. The last line comes with the old size too, for comparing.

## 2. 14 mm stripe fix in fast code
- X96_283 / 289 takes the fine columns and rows out of every 50 MP RAW frame of the 14 mm. It took 175 to 192 ms a frame (other lenses 5 to 14), so a 17-frame photo waited about 3 s longer.
- `native/str498.c`: the same sums, 8 to 16 pixel pairs at once, three passes over the frame in place of four. **The result is the same bit for bit.** Expected on the phone: roughly a fifth of the time; the log has it (`X96_394 RAW ... columnNs`).
- ER, GR3, SR, 12 MP and the other lenses: the old code or none, as before. Off: `x96_fast498_off.txt`.

## Checks here
- `test/native498.py`: the finished ARM code against 289 on whole 8192 x 6144 frames: two of his photos turned into RAW with stripes, plain, dark, bright, noisy and random frames, 17 in all; every pixel and the answer are the same, also against the phone's own old library. The 14 made-up frames again with traps for undefined behaviour and array limits built in: nothing.
- `verify498.py`: package, code letter by letter, GCam's own size choice from both APKs (it gives 1440 x 1080 for 497, as the phone's log says), which lens and mode gets the stripe fix.
- `java/test/run498.sh`: the fallback rules on a simulated phone, from run to run.
- Bytecode checks (`tools/dex`): no new notes. Built twice, identical.
- Only the phone can show: whether vivo's camera takes the size on every lens, how smooth it is, and the real time per 14 mm frame.

## Build
`sh java/build.sh d8.jar apktool.jar`, then `python3 build498.py XENIUS_X96_497_UNSIGNED.apk XENIUS_X96_498_UNSIGNED.apk apktool.jar`
