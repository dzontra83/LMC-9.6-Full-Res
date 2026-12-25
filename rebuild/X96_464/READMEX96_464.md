# X96_464 - the running app keeps the old profile until it is closed

Parent: X96_463. Changed: classes4.dex (3 methods), classes5.dex (exit259, dump258, version text). XML: `Test_10_for_462.xml` (no change).

## Problem
85 mm, profile switch full res <-> DCG: 3 of 6 switches on X96_462 / 463 ended with SIGSEGV (exit record status=11) instead of our own kill (status=9).
The last log line was each time a viewfinder RAW frame, 12 / 96 / 133 ms after the profile key changed, before the kill at 300 ms.
The two crashes on 463 never reached System.exit, so the cause given in READMEX96_463 was wrong for them.

## Likely cause (not proven, there is no native trace)
ModeButton stores the new profile first; the old process runs on for up to 300 ms. Viewfinder frames in that time read the settings of the NEW profile
(Sensor ID 14 / 17, noise model, merge options, levels, HEX patches) in a GCam session started with the old one.
Against it: about 17 switches on 23 / 24 Dec were clean with the same settings, so timing plays a part.

## Change
- classes4 `Pref.setKeyStringSync`: for `pref_lib_profile_selection_key` the current profile + 1 goes into `mod.add.camera_restart` (int, used nowhere else).
- classes4 `LensValue.getCurrentProfileTag`: uses that value while it is set. The stored profile is the new one, so the new process starts with it.
- classes4 `mod.add.onRestart`: restart refused because a photo is processing -> value cleared.
- classes5 `exit259` / `dump258`: newest exit record has status=11 -> `logcat -b crash` and the last lines go into x96.txt. It can be empty. Off: `x96_logcat258_off.txt`.
- No off switch for the classes4 part; go back to X96_463.

Not covered: direct reads of the profile key outside getCurrentProfileTag, and settings that change live on a lens switch (`pref_aux_key`).

## Checks (host only)
verify464.py (simulated switch in both directions, refused restart, other settings), build reproducible, tyck / outsck / dexlayck / refck same as the parent, only classes4 / classes5 differ.

## On the phone (24 Dec, 13:57:14 - 13:58:17)
10 profile switches (9 on the 85 mm, 1 on the 35 mm), all closed by our own kill (status=9), no SIGSEGV. In 6 of them a viewfinder RAW frame was processed after the tap (70 - 306 ms).
4 fast lens switches 35 <-> 85 mm and one 85 mm DCG photo fine. No full-res photo in this log. The crash capture had nothing to save, so it is untested.
