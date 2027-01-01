# X96_528: rooms under lamps look calmer

Parent **X96_527**. Owner, 31 Dec 23:06, the gnome under lamps with ours and with Ray: "Would you say Ray beats us I think in more natural look"; 23:23, after a picture with three versions (1 ours, 2 ours calmer, 3 Ray): build it like number 2.
classes5: `X96Calm528` is new; one call each in `acquire.apply`, `X96Dark483.choose` and `.few`, `X96Fine507.go`, `X96Soft496.y`, one look in `acquire.pres469`, the start line. `libx96cfa187.so` (`native/ae528.c`) and `libx96fin507.so` (`native/fin528.c`) exchanged, the names stay. GCam's file stays as it is.

Off (file in Download): `x96_calm528_off.txt`

## What made ours look worked over
Same place, 23:00:52 Ray, 23:01:19 ours (527, GR1, 85 mm):

| | ours | Ray |
|---|---|---|
| light, dark to bright, ours against Ray | wall and corners up to 0.8 stop brighter, beard and table 0.3 darker: evened out | |
| finest detail (threads, hair), 1 pixel | 1.4 to 2.1 times as strong | 1 |
| red hat, hue (23 to 25 in the daylight photo of that morning) | 35 | 43 |

1. **Glitter was taken for a lamp.** GR1 lays the photo on a darker frame when more than 0.02 % of the picture is over white (483). Here it was 0.025 %: sequins on the hat, bright hair in the beard. The white of the whole photo went from 345 to 146 ms with it, room : white from 1.7 to 4.1, and GCam's tone mapping evened everything out.
2. That tone mapping is off up to 1.2 : 1 and full from 1.5 : 1 on.
3. Our detail step for the 85 mm (507) ran with 93 %.

## What is new
Only in a room under lamps: red / blue of the light 0.80 and less (none over 0.92, as in 526), in focus up to 7 m away (none from 11 m on). His rooms: 1.2 to 7.6 m, his streets at night: 7.2 to 19 m. By day and in the street 527.

1. **A lamp or glitter** (`X96Calm528.glitter`). A lamp is many times brighter than white, glitter and hair less than twice. At most 0.1 % over the white of the regular frames and at most 0.003 % over that of the next darker ones: a regular frame is the reference, and the white is GCam's own.
   In 46 photos since 29 Dec: lamps 0.012 to 2.5 % in the darker ones, tonight's gnome 0.001 %. Under lamps it is the only one of the 46 with another reference now.
2. **Less evened out** (`native/ae528.c`), SR, GR3 and GR1: the room at most 1.35 times over the white, but never more than 1.27 times (a third of a stop) darker than GCam plans it. Not with a lamp in the picture: GCam's own number for the highlights (T, the mean brightness it wants for them) is 51 to 84 in his photos with a lamp and 98 to 165 without (full from 98 on, nothing under 88). Two with small lamps have 105, a shop window and a car at night: in GR1 517's limit is on there and this one is not asked. One without a lamp has 71, dark bottles before a lit table: it stays as in 527. Faces and a tap keep the limit of 500.
3. **85 mm: no extra sharpening** (`native/fin528.c`), GR3 and GR1.

Tonight's photo: white 146 -> 345 ms, room 594 -> 467, 4.1 : 1 -> 1.36 : 1. His 18 good lamp photos: the light of all of them stays.

## In the log
```
X96_528 a room under lamps (red / blue 0.53, focus 3.5 m): calmer look 100 % (off: x96_calm528_off.txt)                 at the press
.. X96_528 no lamp in it, glitter at most; reference: number 5 of the burst, 1/1.0 of the light                          in the line of X96_483
X96_528 no lamp in the picture: room planned 1.27 times darker, 1.36 times the white of the photo instead of 1.72        at the end
X96_528 85 mm, a room under lamps: that much less extra sharpening: 100 %
```

## Build and checks
```sh
python3 build528.py XENIUS_X96_527_UNSIGNED.apk XENIUS_X96_528_UNSIGNED.apk             # clang, ld.lld, llvm-objcopy, llvm-readelf (LLVM 18); no JDK, no apktool
python3 test/native528.py libgcastartup.so libx96cfa187.so                              # the finished ARM code
python3 test/fine528.py PHOTO.jpg ..
python3 ../../tools/dex/pysmali.py dir classes5.dex DIR                                 # for both APKs, then:
python3 verify528.py SMALI5_527 SMALI5_528 SMALI2_526 SMALI4_523 SMALI_526 SMALI3_526
```
Built twice, the same file; three files changed. dex checkers: 0 problems, the three old notes in `crg212`.
- `native528.py`: 517's own 30 checks on the new code; switched off 1500 results as in 517, bit for bit; 1500 with it as the rule says, the white never touched, no steps along the highlights.
- `fine528.py`: without the new number byte for byte as in 523 (85 mm, 14 mm, clouds); all of it less: not one pixel changes.
- `verify528.py`: 3000 colours and distances; his scenes; whole GR1 photos with GCam's plan of tonight, normal and HDR+E, with and without a dark frame of GCam's own: glitter, a lamp, a lit wall, nothing, a big bright thing; seven photos one after the other; by day, in the street, switched off: frame for frame as in 527, also the log. SR, GR3 and GR1 on three lenses: frame for frame.
- The picture he chose was made on the desk with GCam's own finish: his photo turned back into light (off by 1.3 of 255), then with the white and the room above and without the detail step.
- **Not tested on a phone.**

## Not in it
- The colour: ours is nearer to daylight in the red, Ray in the wall. Left alone.
- A film on the television counts as movement (490): 1/100 s and ISO 1603 instead of 1/31 s and ISO 508, so more grain. Left alone.
