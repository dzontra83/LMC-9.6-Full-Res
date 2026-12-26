# X96_488 — shared white balance: also from a lamp to a dark corner; 85 mm evened out

Parent **X96_487**. Owner, 26 Dec 07:39: eight photos (four pairs) and x96.txt of 487.

## What the test of 487 showed
- Three of four pairs have the same red, blue and matrix to the last digit, in both directions, across the restart of the app. No crash.
- The fourth (dark table, DCG first) was refused as "other light": 50 MP had taken part at the lamp two scenes before, and the table was more than 2 stops darker. The camera's colours were only 4 % apart.
- With equal values, 50 MP against DCG in the finished pictures (places matched, all colours): 35 mm red -1 %, blue -3 %; **85 mm red +7 / +10 %, blue -4 / -10 %**.
- 486: no dots any more in the dark parts (one photo with the dark frame of 1/4 as reference, one HDR+ Enhanced with 1/2); the lamp of 07:37:34 shows its rings; in DCG the same wall is burnt white (DCG has no dark frames), white and not tinted.

## The 85 mm
Not the black level: worked back to the sensor, DCG has too little red and too much blue at the same time and in bright places too; an offset cannot do that. It is a constant difference of the two readouts:

| Left over after equal gains, all places | none | red x 1.03, blue x 0.98 for DCG |
|---|---|---|
| 26 Dec 07:36 | 10.5 % | 6.1 % |
| 26 Dec 07:37 | 14.8 % | 9.2 % |
| 26 Dec 07:38 | 8.6 % | 5.6 % |
| 23 Dec 21:30 (older build and black level) | 10.9 % | 12.6 % |

On the 35 mm (five pairs) and 14 mm (two) equal values are the best already, so nothing there. Only measured in lamp light.

## Change (`X96Wb487`)
- The light rule asks only for a step into or out of daylight (one of the two under 1.5 ms x ISO 1000 in the viewfinder and 2 stops between them), against the last photo with these colours; the 12 MP viewfinder's ISO is divided by 8 first.
- 85 mm (camera 5): what 50 MP and DCG use differs by the factors above, whichever comes first. Off: `x96_wb488_off.txt`. Everything off: `x96_wb487_off.txt`.

Open: DCG is brighter than 50 MP in dark rooms (about twice the light in the finished picture). 50 MP gets -0.3 to -0.7 EV there (230 / 468), DCG on the 85 mm nothing, on the 35 mm a fixed -0.3 from the XML. A darker picture also looks a little warmer.

```sh
sh java/build.sh r8.jar apktool.jar                                                       # java/src/X96Wb487.java -> smali/
python3 build488.py XENIUS_X96_487_UNSIGNED.apk XENIUS_X96_488_UNSIGNED.apk apktool.jar   # patch488.py
sh java/test/run488.sh
```

## Checks
Reproducible (built twice). Only classes5.dex differs from 487: `X96Wb487` and the start line. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `run488.sh`, 6068 checks: all of 487; the six 85 mm photos of this test with the camera's own values, the refused one now takes the colours over; into and out of daylight; the file of 487; both off files.
- As before: `../X96_486/verify486.py` (turns, quick, few, day), whole photos of 472, `verify477.py`, threads, 1818 lens switches: ALL OK. (The model cannot read decimal field constants: take the values out of its copy of `X96Wb487.smali`.)

## On the phone (26 Dec 07:56, two pairs, 85 mm, HDR+ Enhanced)
Both pairs shared, either profile first, no crash. 50 MP against DCG in the pictures: gnome red -3 %, blue +3 %, light x 0.75; cup red -3 %, blue +7 %, light x 0.48. **Without the 85 mm factors they would have been closer** (left over
with equal gains: red 0 / 0 %, blue +1 / +5 %). All six pairs so far, left over with equal gains: normal photos red +7, +10, +4 %, blue -4, -10, -1 %; HDR+ Enhanced red +5, 0, 0 %, blue -5, +1, +5 %. So the factors belong to normal photos only;
in HDR+ Enhanced there is no steady difference. Not changed yet. Why normal photos differ is not known.
