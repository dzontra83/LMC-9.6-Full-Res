# X96_499: 14 mm 50 MP no longer closes the app

Parent: X96_498. Changed in the APK: `libx96str498.so` (corrected `native/str498.c`), start line in classes5.

498's fast stripe fix loaded the last group of every second set of four rows 4 pixels past the end of the row. The values were left out of the sums, so the pictures were right, but in the last rows of the frame this is memory behind the frame: SIGSEGV in `libx96str498.so` on every 14 mm GR1 photo (27 Dec, two crash reports, fault address = first byte after the frame). Now the end of the row is copied into a small buffer first.

Why the checks of 498 missed it: the test had other memory right after the frame and only looked for writing there. `test/native499.py` puts the frame alone in its memory: 498's library stops at once ("Invalid memory read"), 499's goes through all 17 frames, same result as 289 on every pixel. The 497 steps (14 mm colours and lens, warm light), the highlight step of 496 and the stretch in libtbin were run the same way on a whole 12 and 50 MP photo: they stay inside.

`verify498.py` with the APKs of 497 and 499: ALL OK. Bytecode checks: no new notes. Built twice, identical. Off file as in 498: `x96_fast498_off.txt` (no longer needed).

Build: `python3 build499.py XENIUS_X96_498_UNSIGNED.apk XENIUS_X96_499_UNSIGNED.apk apktool.jar`
