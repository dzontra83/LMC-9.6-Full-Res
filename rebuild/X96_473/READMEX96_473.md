# X96_473 — each lens uses only its own patcher values, nothing of the last lens stays in GCam's library

Parent **X96_472** (his log of 25 Dec 07:14: all 8 photos saved, 472's fix works). Owner, 25 Dec 07:23: "I want to each lens use their patcher, no leftovers".

## Why
LMC's patcher (`com.RamPatcher`, classes4) writes the values of the selected lens into the loaded `libgcastartup.so` and skips every setting that is empty for it. LMC restarts the app for a new lens; since the fast
lens switch (441 / 442) the app goes on, so a value that only one lens has stayed for the next ones. In his XML two settings exist only for the 14 mm: "Global Shadow Brightness" (`lib_ColorSatParamsShadow_key_2`
6666A63F = 1.30, stock 1.67) and "DenoiseParams Level Chroma" (`..._Level_Chroma_key_2` 0010241E = 8, stock 6), the same in profile 2. His logs show them on 35 and 85 mm after the 14 mm: 24 Dec 14:56 (2 photos)
and 22:57 to 23:00 (4 photos), with builds up to 469; 472 has the same code. The values are his config's: already in the first config saved in this repo (29 Nov).

## Change
`camera_fast_restart.lmc` (classes7) calls `X96Clean473.UpdateData` instead of `mod.update_data.UpdateData`, which it then calls itself. Before that, every place that some lens has a value for and the new
lens has not gets the library's own bytes back. They are read from the library file this process has loaded (path from `/proc/self/maps`), so it is right for custom libraries (J0qZ) too.
- The list of LMC's 456 patches is not copied: `X96Keys473` is a subclass of the patcher, `PatchOneSuffix` runs on it and `Patch` only takes notes.
- Also covered: the switches (unlimited payload, JPG quality, ultrashort, resampling, Bento always on), tone and gamma curve, the free address / value entries. The rest of LMC's per-lens settings (colour, AWB gains, black level,
  noise model) is read new for each lens by LMC and has a default.
- When a photo of the last lens is still in work, all of this waits for it, as the patches do since 442.
- Only the code and constants of the library are touched, and only if the file is the library in memory. Any error: log line, then as in 472.

Log at each switch: `X96_473 lens '_3': 2 value(s) of another lens taken out of GCam's library, 7 checked, 1 ms: lib_... 6666A63F -> 8FC2D53F, ...`. Off: `x96_clean473_off.txt` in Download.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                           # only after a change in java/src: writes smali/
python3 build473.py XENIUS_X96_472_UNSIGNED.apk XENIUS_X96_473_UNSIGNED.apk apktool.jar       # needs ../X96_467, JDK, apktool 2.12.1
sh java/test/run.sh RamPatcher.java libgcastartup.so settings.xml 2500                        # LMC's patcher decompiled, GCam's library, an XML (none of them in this repo)
```
Reproducible (built twice). Only classes5 (three new classes, version text) and classes7 (one string) differ. outsck / dexlayck / refck 0, tyck = the 3 old notes.
`java/test`: the library is mapped into memory as on the phone, LMC's own patcher code writes into it. After every switch each byte the patcher can reach must be as after a fresh start of the app on that lens. His XML and 2500 random
ones, both profiles, 45018 switches: 0 wrong; with the off file 44974 wrong. Slowest clean-up 19 ms, with his XML 1 to 3 ms.

Not checked: a real phone.

**Correction (474):** the Bento-always-on part above is not in this APK, and its log line counts unchanged places ("NOT back to"); see X96_474.
