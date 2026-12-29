# X96_517: lamps in GR1 keep their shape, SR and GR3 leave blurred frames out in little light

Parent **X96_516**. Owner, 29 Dec 19:56: "One thing still bugs me, why is GR3 better handling light sources then Gr1"; 20:02: "Would it break the thing we used for good highlights on Gr1?"; 20:06, to the limits below: "Yup, and fix SR and GR3 frames as GR1 on 516".
Changed in the APK: classes5 (`X96Dark483.ask` / `.told`, `X96Sharp490.dim`, start line; `X96Room517` is new) and `libx96cfa187.so` (`native/ae517.c`, `native/look517.h`).

| Part | Off (file in Download) |
|---|---|
| 1 GR1, a lamp in the picture: the room is planned at most 6 times over the white of the photo | `x96_lamproom517_off.txt` |
| 2 SR and GR3: blurred frames are found in little light too, as in GR1 since 516 | `x96_dimblur517_off.txt` |

## 1. Why GR3 did better
Two pairs of the same lamp, 29 Dec 19:53 to 19:55, numbers from GCam's reports in the photos:

| | 85 mm GR3 | 85 mm GR1 | 35 mm GR3 | 35 mm GR1 |
|---|---|---|---|---|
| white of the photo | 47.3 ms | 47.3 -> **15.6** | 21.5 | 20.3 -> **9.1** |
| room | 152 | 269 | 58 | 90 |
| room : white, for the tone mapping | 3.2 | **17.2** | 2.7 | **9.9** |
| lamp shade against the wall beside it | 92 : 1 | 38 : 1 | 81 : 1 | 39 : 1 |

GR1 does hold the lamp: its reference frame is darker than GR3's darkest one. But the white of the whole photo follows that frame, and GCam's tone mapping lifts at most 6 times. What is missing it makes up by brightening everything, and the lamp gets flat and pale.
GR3 can lay a dark frame into the lamp alone (Bento), GR1's merge can't. In the 35 mm pair Bento was not applied either, and GR3 was still better, so the lifting is the main thing.
The television in the picture changed between the shots; part of GR1's brighter room can be the scene.

**Now:** when one of our dark frames is the reference because of a lamp, the room ("final long TET") is planned at most 6 times over the white, but never taken down by more than
- 1.7 in rooms up to 400 ms (time x gain),
- less in the dark, 1.3 from 1200 ms on: before 484 dark places came out much too dark, and that must not come back.

Not after a tap or a long press, not with faces in the picture (`X96Tap500.floor`), not by day (505 has its own limit, 12). The dark frames, the choice of the reference frame, the white, the soft end (496) and the warm lamps (497) are as before.

| Photo of 29 Dec | room | room : white |
|---|---|---|
| 35 mm, 19:55:06 | 89.8 -> 54.5 ms (GR3: 58) | 9.9 -> 6.0 |
| 85 mm, 19:53:32 | 268.7 -> 158 ms (GR3: 152) | 17.2 -> 10.1 |

At 85 mm it stays over 6 : 1, so less is to be expected there. How the lamps look can only be seen on the phone. A less dark reference frame would go further, but then the inside of the bulb burns out: not done.

## 2. Blurred frames of SR and GR3
516 looked only at quad frames of 16 bits. The others still went by GCam's number less the noise it was told. SR photo of 19:54:29: the reference frame only 0.4 x that noise over nothing, and 7 of 16 frames thrown out; by the same numbers they had 70 % and more of its detail and noise together.
`look517.h` reads GR3's packed frames too (10 bits, four pixels in five bytes): the same pixels give the same numbers to the last bit. SR needs nothing new, a cell of 4 x 4 pixels holds every colour as often in both patterns. Rule and limits are those of 516: under 0.6 of a good frame's detail = blurred, half stay, the reference frame stays, dark frames stay.
12 MP and DCG photos: as before. GR1: as in 516, number for number.

Simulated bursts (`test/sim517.py`, 35 mm photo as the scene, light 14 and 60 steps over black): SR and GR3 let the same frames go as GR1, but for one frame in 2 of 12 bursts; calm hand: none.

## Log
- `X96_517 lamp in the picture: room planned 1.65 times darker, 6.0 times the white of the photo instead of 9.9 (off: x96_lamproom517_off.txt)`
- `X96_517 lamp in the picture: the room is not over 6 times the white of the photo, it stays`
- `X96_490 .. (little light: X96_516 looked at the frames themselves, N ms)` now also in SR and GR3. `(X96_516 did not look at the frames: -1)`: 12 MP, or switched off

## Seen on the way, not changed
GCam looks for the reference frame among frames with a face if any has one. In the first photo after the app starts nine frames come at once and the rest one by one with the viewfinder running again, so only the last four have a face. GR3, 35 mm, 19:54:51: reference frame 12 with under half the detail of frames 0 to 8, the phone was moving already. SR 19:54:29 the same way, there without harm.

## Build and checks
```sh
python3 build517.py XENIUS_X96_516_UNSIGNED.apk XENIUS_X96_517_UNSIGNED.apk                      # no JDK, no apktool
python3 test/native517.py libgcastartup.so libx96cfa187.so                                        # the finished ARM code, through ../X96_516/test/arm2c.py
python3 test/sim517.py PHOTO.jpg [light]
python3 verify517.py SMALI5_516 SMALI5_517 GCAM_SMALI...                                          # whole photos on the phone model
```
On the phone since 29 Dec 20:27: SR not tried, GR1 and GR3 save. Part 1 was not seen at work yet: both GR1 photos had a face in them (the television), and with faces the limit is off. Put right in [518](../X96_518/READMEX96_518.md). Part 2 looked at one GR3 photo, 191 ms, and left out the frame that 516 would have left out. Built twice, the same file; two files changed. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `native517.py`: 31 checks. The room: the two photos above, 600 results without the limit bit for bit as in 516, 600 with it. Frames: GR1 as in 516, packed frames as GR1, guard pages around every frame, SR 8160 wide, 1500 bursts in good light as in 516.
- `verify517.py`: SR, GR3, GR1 on four lenses, normal and HDR+ Enhanced, call for call as in 516; what is handed over for a lamp, in which order; tap, faces, day, switched off; the log. `../X96_507/shots507.py`: GR1 outdoors and in the evening frame for frame; the limit is there for lamps in the evening and never by day.
- GCam's own exposure function was not run this time (no unicorn here); that our step acts on its finished numbers was shown with the real library in `../X96_505/test/native505.py`.
