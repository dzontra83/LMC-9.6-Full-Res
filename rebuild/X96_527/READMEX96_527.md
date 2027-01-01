# X96_527: a room by day is no longer taken for outdoors at dusk

Parent **X96_526**. Owner, 31 Dec 21:59, on a picture with five of his rooms from that morning, 526 on the left, all alike on the right: he circled the darker one five times (gnome, snowman, painting left; living room, kitchen right).
classes5: `X96Day527` is new, `X96Corner502.plan` asks it, the start line. Everything else in the APK is 526's.

Off, as in 526 (file in Download): `x96_day527_off.txt`

## What was wrong
X96_515 tells "outdoors at dusk" by the colour of the light and the distance in focus. It never asked whether it can be dusk. On 31 Dec:

| | focus | red / blue | taken for | GCam was told |
|---|---|---|---|---|
| living room, 10:44, 35 mm | 12 m | 1.31 | outdoors at dusk | 30 of 255 brighter, no EV offset |
| kitchen, 10:49, 35 mm | 10 m | 1.38 | outdoors at dusk | the same |
| gnome, snowman, painting, 85 mm | 1 to 3 m | 0.98 to 1.15 | rooms | nothing, -0.3 |

So more than a stop apart in the same house, ten minutes apart.

## What decides now
1. **How high the sun stands**: clock and time zone (a table of 518 zones with their places, `test/zones527.py`). No location is asked for.
2. **How much light that gives outside even under dark clouds.** A place with less than 5 % of that is a room, from 9 % on it can be outside. In 127 looked at scenes: outside 10 % and more, rooms by day 0.3 to 13 %, his living room and kitchen 2 %.

Where X96_515 would have said "outdoors" and it is a room: 16 of 255 brighter (20 is daylight) and our EV offset for rooms, -0.3. Large zones: the place can be 5 degrees of sun off, so everything is reckoned with the sun 2 degrees lower.
With the sun over 9 degrees nothing is dusk any more: a dim place that could be outside gets 20 as by day instead of 30 (30 again from 4 degrees down).

| | 526 | 527 | the picture he circled |
|---|---|---|---|
| living room | 253 ms | 151 ms, -0.75 stop | 152 ms |
| kitchen | 686 ms | 348 ms, -1.0 stop | 356 ms |
| gnome, snowman, painting | | the same | 526 |

(The milliseconds are those of GCam's plan for the room at gain 1, with a model of GCam's brightness reading made from 84 of his reports, off by 7 of 255.)

His 39 photos by day of 30 and 31 Dec with the numbers of their own reports: the two rooms change, one more moves by 1 of 255, the other 36 stay. His 50 photos with the sun down: the rule is not asked.
Of the 127 older scenes two "outside" change, 25 Dec 9:22, HDR+E: 200 lux with the sun 15 degrees up got dusk's +35, now +20.

## What it does not do
- The last minutes before sunset and dusk itself: there it can be as dark outside as in a room, so a big room with cool light is taken for outside as before.
- A time zone that is not in the table (GMT+1 set by hand): as 526.

## Why not Google's network
The same evening GCam 11.1 was looked at. Its exposure network (`eclipse_v2`, runs on any processor) was run on 99 of his photos on the desk. By lamps it wants the room 1.2 stops brighter than the 18 photos he called good (GCam's list 0.6, what 526 learned about 0),
outside by day 0.2 to 0.9 darker than now. In rooms by day it treated all alike, which showed the mistake above. Google's file stays out of this repo.

## In the log
`X96_527 a room by day, too dark for outside with the sun 21 degrees up (9.41e+09 ns x ISO, red / blue 1.31, focus 12.1 m): planned 16.0 of 255 brighter, our EV offset for rooms (off: x96_day527_off.txt)`

```sh
python3 build527.py XENIUS_X96_526_UNSIGNED.apk XENIUS_X96_527_UNSIGNED.apk
python3 verify527.py SMALI5_526 SMALI5_527 SMALI2_526 SMALI4_526 SMALI_526 SMALI3_526
```

## Checked
- Height of the sun: 400 times and places against NOAA's formulas, at most 0.01 degrees off; sunrise and sunset in Belgrade; all 518 zones.
- `X96Corner502.plan` out of the finished APK: the five rooms, his seven dusk photos of 29 Dec in both modes, the 127 scenes at their hour, 1500 cases by chance in seven zones against the same rule in Python; no steps along the light or the afternoon.
- As in 526, also the log: off file, dusk of 514 off, night, sunset, zone without a place, clock never set. An error on the way: as 526, said once.
- Whole photos (SR, GR3, GR1; 35, 85, 14 mm; dark, HDR+E, bright; at 10:44 and 19:00): frame for frame as 526.
- Built twice, the same file. dex checkers: 0 problems, the three old notes in `crg212`.
- **Not tested on a phone.**
