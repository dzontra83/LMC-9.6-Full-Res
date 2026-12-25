# X96_475 — 85 mm normal: GCam's plan stays when the viewfinder is above ISO 3200; timer in the log

Parent **X96_473** (not 474: its merge shader is rejected). Owner, 25 Dec 08:16: "do the timer on 473 and fix 85mm brightness".

## 1. 85 mm brightness
Two photos of the hole punch (85 mm, normal, 473 and 474) are too bright. 421b (`balET254` / `balISO254`: viewfinder above ISO 3200 -> ISO 3200 and a longer shutter for the light of the viewfinder) also ran on
exposures that GCam had planned itself; since 469 plans up to 100 ms are accepted on the tele, so it hit them more often.

| | viewfinder | GCam's plan | 473 / 474 took | GCam's own report in the JPEG |
|---|---|---|---|---|
| 473 | 50 ms ISO 4469 | 66.7 ms ISO 1907 | 69.8 ms ISO 3200, x1.76 | wanted 2679 / 3314, had 4037: 51 % lighter than intended, shadows 22 % |
| 474 | 50 ms ISO 4430 | 66.7 ms ISO 1872 | 69.2 ms ISO 3200, x1.77 | 53 % / 24 % |

The other six photos of that test have no such line. In the logs since 471, 8 normal 85 mm photos were hit (x1.16 to x1.77).

`X96Plan475.iso / .et` stand in `zsl186` where `balISO254 / balET254` were: they call them with `on = true`, which skips 421b only. A plan above ISO 3200 keeps its light with a longer shutter (up to 125 ms).
No accepted plan (viewfinder values used): 421b as before. With a dark frame in the plan the photo is now taken as below ISO 3200 (light rule of 469). HDR+ Enhanced, 14 / 35 mm, DCG, manual: not touched.
Log: `X96_475 tele: GCam's plan stays: ...`. Off: `x96_teleplan475_off.txt`.

## 2. Timer
`X96Timer475`: from the first press until the last photo is done, a line every 500 ms: `X96_475 TIMER ... ms: processor N cores (busiest threads) | draws, strips, compute | graphics | clocks`. Only with the log on,
own thread with low priority, at most 25 s after the last press. To find what GR1 waits for (merge 4.3 to 5.5 s cool, 6.7 to 7.6 s at 33 to 36 C; GR3 3.8 to 4.6 s). Values that Android does not let an app read are left out.
Off: `x96_timer475_off.txt`.

## 3. Log text of 473
"NOT back to" counted unchanged places (LMC prints a byte below 0x10 with its digits swapped); corrected, and "Bento always on" is now in the clean-up as 473's note says.

## Build and checks
```sh
sh java/build.sh r8.jar apktool.jar                                                       # only after a change in java/src: writes smali/
python3 build475.py XENIUS_X96_473_UNSIGNED.apk XENIUS_X96_475_UNSIGNED.apk apktool.jar   # needs ../X96_467, JDK, apktool 2.12.1
python3 verify475.py smali_475 smali_473 smali_468 smali_467 [random photos]
sh java/test/run.sh RamPatcher.java libgcastartup.so settings.xml 400
```
Reproducible (built twice). Only classes5 differs. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `verify475.py` (our bytecode on the phone model of 469, 320 logged photos and 250 random ones): 523 as in 473, 47 with the light of the plan, 0 wrong; off file = 473. The two hole punch photos: 66.7 ms ISO 1907 / 1872.
- `../X96_470/verify470.py`: with the new rule switched off the same result as 473; with it on, only tele photos with the viewfinder above ISO 3200 differ.
- Whole photos on the model of 472 (values, net, kept, plain): ALL OK. Lens switches: 7218, 0 wrong. Timer: `java/test/Run475.java`, ALL OK.

Expected, not measured: about 0.6 EV darker in the bright parts and 0.3 EV in the shadows for photos like the hole punch.
Not checked: a real phone.

**Phone (log of 25 Dec 09:06):** timer works (graphics load is not readable for an app). 10 photos, all saved. The 85 mm photos have the light of the plan, but none had the viewfinder above ISO 3200, so the new rule was not
used yet. What GR1 waits for: see X96_476.
