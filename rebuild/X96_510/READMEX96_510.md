# X96_510 — more light for the 200 MP frames, clean dark places on the 35 mm

Parent **X96_509**. Owner, 29 Dec 08:49: the log of 509 and two photos, no words. 200 MP mode (slot ER, 35 and 85 mm) only.

## What 509 did on his phone
Merge 3 worked on both lenses at the first try, HDR+ Enhanced, 3 frames, daylight, ISO 50. The dark frame (Bento) was off, the frames were used to 0.83 to 1.00, no ghosts on people and cars, lettering can be read at 100 %.

| | 85 mm | 35 mm |
|---|---|---|
| all frames in after | 3.5 s | 11.8 s (the camera hands one over every 3.4 s) |
| GCam's picture after | 16.5 s | 21 s |
| JPEG | 17.3 s, 55 MB | 58 MB; 37 s, because the app was left for 13 s and vivo froze it |
| memory free, at the press / lowest | 3.3 / 0.45 GB | 3.3 / 0.64 GB |
| edges (10 to 90 %) at 200 MP / halved | 3.3 / 2.1 px | 3.0 / 1.8 px |

What was wrong, all on the 35 mm:

1. **Coloured patches in dark places** (black jacket, grilles, windows: purple, green, brown). The brightest thousandth of the frames was at 364 of 1023: GCam plans the frames of a bright scene that dark, and at the same shutter and ISO a 200 MP frame of the 35 mm has only 3/4 of
   the light of a viewfinder frame. Black cloth gets 1 to 3 steps of the 10 bits, times 11, 5 and 7 (red, green, blue) on the way to the photo. In 50 MP the noise hides the steps; here vivo's camera smooths the frames so well (0.2 of a step) that they stay visible. Neighbouring blocks of 16 px
   differed by 1.8 to 2.6 of 255 in colour, 0.7 to 0.9 in his 50 MP photos. A simulation with these numbers gives 1.85.
2. **Smoothed more than needed.** Real noise 0.15 of what the camera says; GCam was told 0.5, the lowest value 509 allowed.
3. **A black line on the right edge**, 5 px: the last columns of the camera's frame are black.

## What is new
- **More light** (`room`, `more`, `look`). The RAW frame of the viewfinder on which GCam measures the light (five a second) tells how bright the brightest thousandth of the picture is; where green is full already, red and blue tell it by the white balance, up to 2.4 x a full pixel. When there is
  room, the frames of the photo are taken with up to twice the planned light: longer shutter, 6.5 ms at most on the 35 mm, 5 ms on the 85 mm. No room (sun in the picture), a frame of 5 ms or more, exposure set by hand: as planned.
- **Brought back before GCam sees it** (`level`). Every value over black is divided by the same factor; what is lost in rounding goes on to the next pixel of the same colour in the row, with a little chance in it. The mean over a few pixels is exact (32 x 32 px: within 0.007 of a step), so dark places
  get the finer steps, and the photo gets half the noise power. GCam is told the planned shutter (`said`), so brightness and look stay as they were; the photo info shows the real one. Where green was full, it is worked out from red and blue (`refill`): a white cloud stays as white and as bright.
- **Noise told**: from 0.25 of what the camera says (0.5 in 509). The 85 mm (0.51) does not change.
- **Black columns** at the right edge are found and filled with the pixels beside them, in every frame.
- 3 frames with merge 3 need 2800 MB free now, 2 frames 2400 (509: 2600, 2200): 3 frames took 2.9 GB.
- Messages: "ready in 15 to 25 s, please stay in the app".
- The log also says what colour the darkest places have, and which grey would be: is black really at 64 in this mode?

In the simulation the wrong colour in dark places goes from 2.4 to 0.6 of 255, from block to block from 1.85 to 0.66.

| File in Download | |
|---|---|
| `x96_200light510_off.txt` | the light as GCam plans it, as in 509 |
| `x96_200merge0_on.txt`, `x96_200mp508_off.txt` | as before |

It looks after itself as before: if the app dies the first time it writes into a frame, the next start leaves the light as planned (merge 3 stays); choosing ER in the menu tries again. A frame that cannot be written to is left alone and GCam is told its real light.

Log: `X96_510 light: the brightest thousandth of the viewfinder is at 1.45 of what a pixel holds, with 8.35 ms at ISO 50; GCam plans 2.40 ms: the frames get 2.00 x that`, `X96_510 2.00 x the planned light, brought back; brightest 664, green full in 0 cells of 50 million; 4 black columns at the right edge filled; 150 ms`.

```sh
sh java/build.sh d8.jar apktool.jar                                                       # java/src -> smali/
python3 build510.py XENIUS_X96_509_UNSIGNED.apk XENIUS_X96_510_UNSIGNED.apk apktool.jar   # patch510.py
sh java/test/run510.sh PHOTO.jpg ...                                                      # everything done to the pixels, on made up frames; the report out of real photos
python3 verify510.py SMALI5_507 SMALI5_510 GCAM_SMALI...                                  # phone model
```

## Checks
Not run on a phone yet. Only classes5.dex differs from 509: X96Big508, and `run` (the start line) and `apply` (one call on the viewfinder frame) of acquire. Dex checks as the parent, built twice the same.
- `java/test/run510.sh`: 200 MP frames of black cloth with a bright cloud and a black edge, brought back from 1.25, 1.6 and 2 x the light: mean of every colour in every block, no pixel further off than 1.5 steps, the same whatever thread does it, cloud within 0.6 % of the truth where green was full, colour within
  1.3 %, edge filled. The brightest thousandth found on nine made up viewfinder frames (grey day, clouds, blue sky, sun, red lamps, 14 bits). The noise as in 509, with the new lower limit.
- `verify510.py`: the 509 suite, and: 3 frames with twice the light on both lenses and in both kinds of photos, all brought back by the same factor, GCam told the planned shutter both ways it asks; switched off, no room, by hand, dim light, an old look at the viewfinder: as planned; the camera wanting a second try
  gets the same light, not more; a camera that takes the planned light all the same; a frame that cannot be written to; the app dying in it. Every other mode on every lens call for call as in 507.
- `../X96_509/verify509save.py`, `../X96_507/shots507.py`: as for 509.

Writing into the camera's frames is nothing new: GR1 and GR3 do it with every 50 MP frame (hot pixels, stripes, packing), from a reader of the same kind.
