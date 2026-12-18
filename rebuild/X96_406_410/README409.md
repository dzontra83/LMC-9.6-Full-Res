# Xenius X96 409 — larger initial RAW group
## Evidence and rationale
Main ID3 GR1, 50 MP, 17-frame single-shot comparisons (one sample each):
* 407 with staging OFF (406 behavior): initial group 6, 11 paced, longest measured SF presentation gap 2.812 s, RAW first-last timestamp span 1.801 s, last pick 2.607 s after arm, EXIF entry 8.989 s after arm.
* 408: initial group 3, 14 paced, longest gap 1.253 s, but repeated ~0.66 s gaps, ~4.59 s combined long presentation gaps, RAW first-last span 3.870 s, last pick 4.368 s after arm, EXIF entry 10.546 s after arm. All 17 picks/draws. RAW timestamp pattern repeats ~560 ms pauses every three frames. This is consistent with a costly transition between groups, but the HAL mechanism is not confirmed.
* 409 tests 9 initial + 8 paced, keeping total and all processing unchanged; potentially fewer group-related delays but possibly longer uninterrupted preview freeze and/or higher buffer pressure. This is not yet a stable baseline.
## Modification
Rebuild from exact 406, not 408. In classes5.dex method 188 Lacquire.fire150, shorten goto/16 at 2654 to goto and relocate subsequent code units 2656..2672 one unit earlier, adjust incoming branches, insert const/16 v4,9 at 2672. No method size change, no new registers, no changes to try range, debug info, total arithmetic (earlier constant 6 preserved), or legacy scheduler. Existing memory guard and 329 first-frame protection unchanged. 356 staging remains off. 404 temperature correction and 390 GCam-first-off inherited. This changes the active shared 358 scheduler, not solely GR1. No new changes to AF/OIS, GPU, exposure, animation, preview crop or firmware.
## Verification
Host checked parent APK and DEX hashes, all method disassemblies against expected relocation, all tables, exact allowed byte changes, DEX checksums, arithmetic totals 1..28, every APK entry CRC/equality and stored native library 16KiB alignment (2565 entries).
classes5 SHA256 7e4e5cc89f56c90d7f0c077ead9190cd8040c1ab563152a091c0fbcf3accd268
APK SHA256 144ae765f0830321e0b0147e14aedbdabd3a5f26ad962ff1c9bd9297279144bd
Unsigned. Not installed or runtime verified. 
## Test
Sign with usual key, upgrade. Remove stage356_on, gentle329_off, burst358_off and vfpause191_on markers (full filenames in trace). Force-stop snapcam. Run the provided root trace, open Xenius at READY, select same GR1 35 mm 50 MP 17-frame settings, one shot ~12 s after READY. Keep preview open till DONE. Upload x96.txt and x96render409_PID.txt; report perceived pause and framing jump. Compare actual 9+8 (unless existing memory guard reduces it), 17 picks/draws, SF first/last gap, RAW timestamps, memory, saved image. Revert to 406 if unstable. No global system setting changes, only reading SF/proc/properties. SELinux enforcing.
## Rebuild
python3 build409.py XENIUS_X96_406_UNSIGNED.apk XENIUS_X96_409_UNSIGNED.apk
