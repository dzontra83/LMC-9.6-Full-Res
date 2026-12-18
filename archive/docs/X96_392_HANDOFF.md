# 392 on unsigned 391

Main camera, standard HDR+ with the 391 GCam-first Bento path armed. Only the movement toast is advanced. Keep 391 for comparison. No GPU, AF, shutter gate, merge, request or pacing changes. No Android test yet.

accept150 tracks accepted frames starting with the tagged exposure, with increasing timestamps. clear150 removes new counters. next150 checks the generation, target, queue plus actual picks and exhausted submission budget on each successful pick. Missing tag, dropped frame, retry or inconsistent state leaves the original last-pick path available. The 365 off switch still suppresses both. Look for X96_392 RAW set retained followed by X96_365 done toast posted before LAST_PICK_MS. The old LAST_PICK_MS still measures consumption. The toast means you may move, not that the JPEG is saved or the shutter ready.

Host replay uses recorded 391 arrivals and mapping events as a proxy for pick times, modeled queue and zero outstanding submissions at completion. No simulation of Android toast delivery or thread scheduling. First shot no gain. Next six projected gains 169–407 ms. First-shot driver gaps still need separate investigation.

Test from fresh launch and repeat five times with 20 frames. Pan on cue and check sharpness, preview and x96.txt. For old timing put x96_early392_off.txt in Download and force-stop and reopen.

Python 3.11+ from extracted root

    python3 -I rebuild/X96_392/build392.py XENIUS_X96_391_UNSIGNED.apk XENIUS_X96_392_UNSIGNED.apk
    python3 -I rebuild/X96_392/verify392.py XENIUS_X96_391_UNSIGNED.apk XENIUS_X96_392_UNSIGNED.apk

The unarmed control in the older replay uses 391 without the ordering hook armed. The patch requires the original unsigned parent.
