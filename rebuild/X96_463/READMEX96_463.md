# X96_463 — no crash when the app restarts itself (profile, lens, front camera, XML load)

> **Correction (24 Dec, X96_464):** the cause given below is wrong for the profile-switch crash. On 463 it crashed again twice, both times before System.exit was reached. See READMEX96_464.md.

Parent **X96_462**. Owner 2026-12-24 13:36: "85mm dcg crashed upon switching profile up dcg". XML unchanged (`Test_10_for_462.xml`).

## What happened (log 13:36:58)
- P1 (50 MP) → P2 (DCG) on the 85 mm, 1.0 s after a photo was saved. `X96_076 Resolution toggled`, 96 ms later the last log line, new process
  after 1.7 s (usually 0.6). `LAST EXIT`: reason SIGNALED, **status 11 (SIGSEGV)**. The DCG photo right after it was fine.
- One tap starts two restarts: ours (`chk` → `rst`: 300 ms, new activity, `killProcess`) and LMC's (`mod.add.onRestart`: new activity,
  `System.exit(0)`). In 18 logged switches: 16 × our kill (status 9), 1 × LMC's exit (status 0), 1 × this SIGSEGV.
- **Most likely cause:** LMC's exit came first. `exit()` runs the C++ static destructors while GCam's threads still process the viewfinder.
  No tombstone, so this is from the timing, the exit status and the code, not proven. 461, 462 and the HEX patches do not run in that moment.

## Change (classes5)
- `install258` (first camera session, once per process): `Runtime.addShutdownHook(new Thread(new acquire()))`, kept as `X96EXIT463`.
- `run()`: when the current thread is that hook → log, `Process.killProcess(myPid())`.
- Android's `Runtime.exit` starts and joins the hooks before `nativeExit` (libcore source, Android 14), so the destructors never run. This covers
  every `System.exit` of the app: profile, lens (430 legacy), front camera, XML load, reset.
- Off: `x96_exit463_off.txt` (read at the first camera session). Log: `X96_463 exit hook installed …`, `X96_463 System.exit called …`.
- `LAST EXIT` now shows SIGNALED / 9 instead of EXIT_SELF / 0 for these restarts, so 262's dump after EXIT_SELF no longer starts there.

```sh
python3 build463.py XENIUS_X96_462_UNSIGNED.apk XENIUS_X96_463_UNSIGNED.apk
unzip -p XENIUS_X96_463_UNSIGNED.apk classes5.dex > c5.dex && python3 verify463.py c5.dex
```
Reproducible. Only `install258` and `run` change; only classes5.dex differs. outsck / dexlayck / refck 0, tyck = 455's 3 old notes.
Not run on the phone yet.
