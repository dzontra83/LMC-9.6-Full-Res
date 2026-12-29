# X96_497: warm lamps keep their gold tone, clean 14 mm corners

Parent: X96_496. Owner, 27 Dec: "If you feel it's ok, go on to 3 and 4" (3 and 4 of the list of 27 Dec; his photos and log of 496 were fine).
Changed in the APK: classes5 (`acquire.rg` two calls, `acquire.apply` one, start line; `X96Uw497` and `X96Glow497` are new), `libx96fin497.so` is new. No other file.

| Part | Where | Off (file in Download) |
|---|---|---|
| 3 Warm light keeps its tone up to white | all lenses, 50 MP and 12 MP / DCG, not in daylight | `x96_glow497_off.txt` |
| 4 Colour edges out of the 14 mm picture, sharper lens correction | 14 mm, 50 MP and 12 MP / DCG, day and night | `x96_uwca497_off.txt` |

Order in `rg`: highlights (496), **14 mm step**, noise reduction (GPU), **warm light**, shadow curve.

## 3. Warm light (`native/glow497.h`, `X96Glow497`)
A warm lamp is red > green > blue. Near white red reaches 255 first and stays there, green goes on rising: gold turns lemon yellow, then white. Measured in his photos: light on the wall under the lamp (27 Dec 07:14) hue 42 up to level 235, 50 at 242,
57 at the top; salt lamp 30 > 46.

- The tone h = (G - B) / (R - B) is read next to such a place, from what is warm, bright and not at the top yet (nearest first, then wider: 1.5, 4, 10, 26 cells of 16 x 16 px at 50 MP).
- Near the top green goes back to that h. Red and blue stay. Only from yellow back to gold, never the other way.
- Left alone: real red and orange things as a source, places where several colours are mixed (flowers, a toy, a TV), and whole neighbourhoods that are too far off (all or nothing, so no patches).
- After: wall 42 to 43 all the way up, salt lamp 33. 60 of his photos looked at: lamps, candle and lit walls better, everything else as before.
- Gate: viewfinder light **at the press** over 0.8e9 ns x ISO (the ISO of DCG divided by 8, not on the 200 mm). His daylight photos are at 0.5e9 and less, his wall lamp close up 2.8e9. Daylight stays as it is to the last digit.

Log: `X96_497 warm light keeps its tone: 285458 pixels, 30 ms (2770000000 ns x ISO)` or `... daylight, nothing changed`.

## 4. 14 mm (`native/uw497.h`, `X96Uw497`)
The lens draws red and blue further out than green: green rims on one side of a branch, purple ones on the other. Two findings, from 27 of his photos:

- **The real shift is up to 4 px of a 50 MP photo, but only in what is coarser than about 3 px.** The finest detail has none: GCam takes it from green for all three colours. (Strength by size of detail 0.75 / 1.5 / 3 / 6 / 12 px: 12, 31, 64, 94, 100 %.)
  Moving whole colours, as usual, would put new colour noise into the fine detail. So: new red = red + S(from further out) - S(here), S = red - green + smoothed green.
- **It depends on the light**: daylight 1.7 to 3.1 px red and 1.3 to 2.3 px blue at the short sides, lamps 0.6 to 1.8 and 0.2 to 0.6. So it is measured in every photo: quarter-size picture, up to 1300 tiles, two numbers per colour (a x table + b x distance), a few wrong
  tiles do not count. Plain, dark or burnt-out pictures: nothing to measure, nothing moves. Steady up to 16 levels of added noise.

Left over after it, coarse detail, his photos: +-0.1 to 0.2 px (before up to 3.3).
Lens correction: same factory calibration as X96_445, but 4 x 4 pixels for each new one instead of 2 x 2. Contrast of the finest detail 90 to 95 % instead of 74 to 84 %.
Everything in place, two halves at the same time (second thread), whole numbers. About 2.0 G instructions per half at 50 MP; the old correction took 0.84 s in one thread.

If the library is missing, the picture has another layout, or the off file is there: the correction of X96_445 as in 496.
Side effect: libx96hl382 is no longer loaded by a 14 mm photo, so the pink check of X96_382 no longer starts for DCG photos taken after a 14 mm one. They look like DCG photos without a 14 mm one before.

Log: `X96_497 14 mm: red was 2.92 and blue 2.1 px (50 MP) too far out at the short sides, measured in 730 places; lens correction 6144 rows; 200 ms (measuring 30, colours 40, lens 130)`.

## Build
```sh
sh java/build.sh d8.jar apktool.jar                                                       # java/src -> smali/
python3 build497.py XENIUS_X96_496_UNSIGNED.apk XENIUS_X96_497_UNSIGNED.apk apktool.jar   # patch497.py, native/build.sh
```

## Checks
Reproducible (built twice). outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `test/native497.py`, the finished ARM code in an emulator on made-up pictures with a known answer: lens correction against an exact calculation (2 levels at most); a scene with the shift of daylight and of lamps: found to 0.2 px, rims 6 to 9 % of what
  they were (lamps, where they are small, 14 to 31 %), green untouched; no shift, noise, grey, black, burnt out: nothing moves; halves in any order; gaps, guards round the picture, refusals. Warm light: wall, salt lamp, bulb get the tone of the light to 0.01;
  red, green, blue and white things not one pixel, a lemon stays as yellow as it is; green only down, red only up, blue never.
- `verify497.py`: the package; all other code letter by letter that of 496; `rg` from both APKs with the real libraries, 12 and 50 MP, four lenses: order of the steps, off files and missing library = picture, calls and numbers of 496; no thread to be had,
  a late one, interrupted while waiting: the same picture; when the warm light step runs (light at the press, DCG, 200 mm).
- Whole photos on the phone model of `verify490.py`, 496 against 497, four lenses, normal and HDR+ Enhanced, lamps, nothing blown, daylight, lit room: the same 32 photos, frame for frame.
- `test/san497.c`: whole photos with the address, undefined behaviour and thread sanitizers: nothing.
- His photos (turned back into what the lens saw, for the 14 mm ones): 27 with 14 mm, 60 with lamps, before and after side by side.

Not checked: a real phone; the times are estimates.
