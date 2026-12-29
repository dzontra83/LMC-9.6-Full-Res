# X96_516: 200 MP and ER out, GR1 leaves blurred frames out in little light too

Parent **X96_515**. Owner, 29 Dec 19:01: "Drop 200mp totally, delete that stream, so I'm only left with SR, GR1 and GR3. Do a fix for GR1. See the code before building, see if it's by design, if we reject blurry frames to have clear picture".

## Why 200 MP goes
The pair of photos the plan of 513 asked for (85 mm, a dim room, 29 Dec 18:11 and 18:12): GR1 merged 17 frames, 200 MP 2.1 of its 3. At the same size the 200 MP photo has 2.3 to 3.3 x the grain, and nothing in it is finer than 50 MP: above that its cloth and fur hold what a plain wall holds.
With both planned repairs it would still be 2.4 x. At f/2.67 the lens passes 681 lines a millimetre, 200 MP would need 933. The two photos were not focused at the same distance (2.65 and 2.39 m), so sharpness was not compared; a pair in daylight does not exist.

- **Undone:** the repository's own patches 508 to 513, backwards (`patch516.back`). classes2 is byte for byte that of 507. The restored classes5 is the same as its sources, and 508 to 515 applied to it again give 515, method for method.
- Gone: `X96Big508`, `X96Big511`, `X96Cell513` (166 methods), `libx96big511.so`, `libx96cell513.so`, the 200 MP stream, its YUV stream and its keys.
- **ER** is out of the menu. SR 1, GR3 2, GR1 3 as before. Whoever still has 0, or nothing, gets GR1, and it is written down once (`X96Mode516.get`, asked in all 39 places). ER's own code is still in the APK, nothing calls for it.

## GR1: was it by design?
Leaving blurred frames out: yes, since 490. Giving up in dim rooms: a rule of 490 too (no detail over 0.4 x the noise, no verdict), but fed with a wrong number. GCam's detail is the mean over the whole picture less the noise it was **told**, and for GR1 that noise is raised on purpose, for the merge (345 / 346).
In the owner's photo: detail and noise together 1.4e-5, told noise 3.4e-5, so "-0.6 x the noise". All five GR1 photos in the log of 29 Dec gave up like that, and every frame was merged.

**Now** (`native/look516.h`, `dim516` in `native/ae516.c`): where GCam's number is under 3 x the told noise, the frames themselves are looked at.
- Cells of 4 x 4 pixels, difference of neighbours, along the rows and along the columns apart; only the fifth of the tiles with the most detail counts; the noise is taken from the calmest tiles.
- Under 0.6 of a good frame's detail in either direction = blurred. A good one is the reference frame or the middle one of all, whichever is better. At most half go, five stay, the reference frame always stays, dark frames for lamps stay, as in 490.
- Only quad frames of 16 bits, that is GR1. SR, GR3, DCG, and GR1 in good light: as in 515.

Off: `x96_dimblur516_off.txt` (then as 515), `x96_blur490_off.txt` (no frame is ever left out).

Simulated bursts of 17 frames, 85 mm GR1 photo as the scene, noise as measured (`test/sim516.py`):

| Hand | Frames that go | Detail left in waves of 4 to 7 px | Detail to error, coarse / middle / fine |
|---|---|---|---|
| calm | 0 | .95 -> .95 | 1 / 1 / 1 |
| normal | 2 to 2.5 | .83 to .86 -> .88 to .89 | 1.2 to 1.5 / 1.1 to 1.4 / 1.1 to 1.2 x |
| shaky | 3.5 to 6.5 | .70 to .77 -> .81 to .82 | 3.5 to 5 / 1.8 to 2.6 / 1.1 to 1.3 x |

## Log
- `X96_490 3 of 17 frames were blurred and stay out, detail against the reference frame: 0.31 0.44 0.58; its detail is 5.1 x the noise (little light: X96_516 looked at the frames themselves, 142 ms)`
- `.. all 17 frames are sharp enough ..`, `.. too little detail in the scene to compare ..` (a wall)
- `.. (X96_516 did not look at the frames: -1)`: not quad, as it should be in SR, GR3, DCG. In GR1: -2 the frames are not laid out as expected, -3 a frame could not be measured. Then all frames are merged, as before.

## Build and checks
```sh
python3 build516.py XENIUS_X96_515_UNSIGNED.apk XENIUS_X96_516_UNSIGNED.apk                      # no JDK, no apktool: ../../tools/dex/pysmali.py
python3 ../../tools/dex/pysmali.py selftest classes5.dex classes2.dex                             # the parent's files, written again byte for byte
python3 test/native516.py libgcastartup.so libx96cfa187.so                                        # the finished ARM code, through test/arm2c.py
python3 test/sim516.py GR1_PHOTO.jpg [-half] [light]
python3 verify516.py SMALI5_515 SMALI5_516 GCAM_SMALI...                                          # whole photos on the phone model
```
On the phone since 29 Dec 19:47: no crash, SR, GR3 and GR1 save; GR1 found 2 of 11 and 2 of 14 frames blurred, 67 to 108 ms. Built twice, the same file; three files changed, two gone. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `native516.py`: 28 checks, with guard pages around every frame: which frames go = the same C code compiled here; 1500 made-up bursts in good light and 600 in the other modes = 505, number for number.
- `verify516.py`: SR, GR3, GR1 on four lenses, normal and HDR+ Enhanced, call for call as in 515; old settings; menu, tile, log. `../X96_507/shots507.py`: GR1 frame for frame. `../X96_515/verify515.py`: everything about exposure passes; its last two checks compare the text of `acquire` and the files of the 200 MP classes and must fail here.
- This time unicorn and apktool were not at hand; `arm2c.py` and `pysmali.py` stand in for them.
