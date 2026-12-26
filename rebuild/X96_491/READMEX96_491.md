# X96_491 — DCG photos with lights are saved again, noise reduction follows the shutter

Parent **X96_490**. Owner, 26 Dec 16:06, with the log of 490: "DCG is broken when facing lights".

## 1. DCG merges as set
Seven DCG photos in the log. The five with blown lamps got merge 3 from X96Lamp490 (490, part 3), and none of them was ever finished: no `final RGB`, no `JPEG_EXIF`. The two that kept merge 1 were done after 0.9 and 1.2 s. GCam's own error text is not in the log.

GCam's Sabre is set up for 10-bit frames on this phone. Merge 1 takes the 16-bit frames of DCG only because LMC changes two places: `lib_fix_raw_sensor_key` skips the check "SabreProcessor compiled with wrong assumption about RAW bit depth" (0x34912d8), `lib_merge3_sabre_fix_key` makes the shader read 16 bits (0x34974dc, 0x3497c10). GR3 works because its frames are packed to RAW10 and the second change is off (X96_111 to X96_116; merge 3 with 16-bit frames stopped there with "Input buffer base_frame has type uint8 but type of the buffer passed in is uint16"). 490 did neither. At which step merge 3 stops in DCG is not proven.

X96Lamp490 and its two calls in `acquire.apply` are gone. Every call to GCam's library is that of 489 again. `x96_dcglamp490_off.txt` has no meaning any more.

If lamps in DCG are wanted, then the way of GR3 for the whole DCG session: frames packed to 10 bits, white 1023, black 64, the second change off. One 10-bit step is about 8 of the 14-bit values, as much as the read noise, and 25 frames are averaged.

## 2. Noise reduction (`X96Move490.noisy`, asked by `acquire.freeze212`)
Its strength (212, 242) goes by the ISO of the viewfinder. 490 can take a third of the usual light per frame, and the viewfinder does not show that: 16:05:06, 1/30 s ISO 209 -> 1/100 s ISO 697, viewfinder ISO 488, so part 4 of 490 took it for a clean photo and left the noise reduction out.
The viewfinder's ISO is now multiplied by new ISO / old ISO of the photo: 488 counts as 1627 (colour 88 of 256, brightness 128 of 128). With a longer shutter it is less: ISO 1600 counts as 1110 when 34.7 ms become 50 ms. Photos whose shutter 490 left alone: as before.
Log: `X96_491 noise reduction as for viewfinder ISO 1627 (it shows 488): each frame of this photo has other light than usual`.

## 3. Crash at the start: only the log
The first start after the update crashed before our crash catcher (258) was there; the same is in a log of 25 Dec 10:13, and the next start was fine both times. When the last run ended with an ordinary crash, Android's crash buffer now goes into the log, as 464 does it after a native one.

```sh
sh java/build.sh r8.jar apktool.jar                                                       # java/src -> smali/
python3 build491.py XENIUS_X96_490_UNSIGNED.apk XENIUS_X96_491_UNSIGNED.apk apktool.jar   # patch491.py
sh java/test/run491.sh                                                                    # the new part, and all tests of 490
python3 verify491.py SMALI489 SMALI490 SMALI491 GCAM_SMALI...
```

## Checks
Reproducible (built twice). Only classes5.dex differs from 490, and in it only `apply`, `dump258`, `exit259`, `freeze212`, `run` of acquire, the new `noisy` and X96Lamp490 that is gone. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `verify491.py`: all 33 calls of our code to GCam's library are those of 489, the merge is set only for GR1 and GR3; the crash buffer is read after an ordinary and a native crash, not after four other kinds of ending; 32 whole photos (14, 35, 85, 200 mm, normal and HDR+ Enhanced): the noise reduction follows the shutter.
- `java/test/run491.sh`: the photo of 16:05:06 with its own numbers, and every test of 490.
- As before: `../X96_490/verify490.py`, `../X96_486/verify486.py` (turns485, quick, few, day), whole photos of 472 (plain, kept), `verify477.py`: ALL OK.

On the phone (26 Dec, 16:38 to 16:40, ten photos, all saved):
- DCG with lamps, normal, 35 and 85 mm: done after 1.0 to 1.5 s, the light spot on the wall is blown, with a neutral grey rim. The same scene with HDR+ Enhanced in DCG (25 frames after the press, a third of the light): the wall keeps its texture on both lenses.
- 35 mm 50 MP, a person who moves: 49 and 67 ms -> 20 ms, ISO 987 to 1587, face sharp in two of three, hands and clothes in quick motion are not. DCG at 30 and 40 ms: blurred when she walks.
- Noise reduction with the photo's ISO: 1014 -> 2502, 1284 -> 4281, 1201 -> 4002.
- Blurred frames left out: DCG 2 to 6 of 21 to 25; 50 MP too noisy to compare, all merged.
- One 50 MP press waited 2.5 s: the 17 frames of the photo before were still held (393).
