# X96_501: no colour patches in dark skies and walls

Parent: X96_500. Owner, 27 Dec 21:43: "zip file 2, with x96 - on mine, sky is really off, artifacts" (four night photos, 85 mm, normal mode, LUT), and three street photos of another user (85 mm, HDR+ Enhanced, LUT).
Changed in the APK: classes5 (`acquire.rg` one call, start line; `X96Glow497` tells the light at the press; `X96Saved495` one call for the log; `X96Sky501` and `X96Report501` are new), `libx96sky501.so` is new. No other file.

## What was wrong in his skies
17 equal frames, 125 ms ISO 3200, merged well (even grain, brightness smooth). Only the colour is off: from one end of the sky to the other Cb and Cr take three or four whole steps (Cb 126 to 129, Cr 126 to 128), and 70 to 90 % of neighbouring
pixels have exactly the same value. So the sky falls into patches, brown, grey, violet, green, 100 to 1000 px wide, each with an edge. Two things together:
- soft clouds of colour noise that are left over, about 100 px wide, sd 0.3 to 0.5 of a step (0.8 where few frames were merged, as in the street photos),
- rounding to whole steps: our noise reduction makes the colour smooth, then GCam's JPEG (4:4:4) and the JPEG of the LUT (4:2:0) round it, twice.

The orange streak at the top of his first photo is a reflection of the street lamp in the lens. That stays.

## What is new (`native/sky501.c`, `X96Sky501`): the last step on GCam's finished picture
1. Mean colour of each cell (16 x 16 px at 50 MP, 8 x 8 at 12 MP). The grain in the brightness keeps the parts of a step in it.
2. That colour is taken together with cells 1, 2, 4 to 32 away: only dark ones (under 70 of 255, fading out to 100), not full of detail, alike in brightness (20) and in colour (3 steps; up to 5 where the colour noise of the place is high).
3. The difference goes on every pixel (4 steps at most), with a noise of one step up or down in places of 2 x 2 px. Finer or weaker noise does not survive the JPEGs:

| Noise added | off by, after GCam's JPEG (Cb, Cr) | after the LUT's JPEG |
|---|---|---|
| none | 0.28, 0.17 | 0.51, 0.27 |
| +-0.5, single pixels | 0.17, 0.09 | 0.32, 0.16 |
| +-0.5, 2 x 2 | 0.09, 0.07 | 0.22, 0.14 |
| **+-1, 2 x 2** | 0.06, 0.05 | 0.13, 0.09 |
| +-1.5, 2 x 2 | 0.07, 0.06 | 0.13, 0.09 |

Brightness, detail and everything bright stay. All lenses, 50 MP and 12 MP / DCG, normal and HDR+ Enhanced. Not in daylight (the rule of 497: light at the press under 0.8e9 ns x ISO): those photos stay as in 500 to the last digit.
Dark photos get about a fifth larger, as the colour of the sky is no longer flat.

Off: `x96_sky501_off.txt`. Log: `X96_501 even colour in the dark: 187545 places, 48500000 pixels, .. ms (reading .., evening .., writing ..)` or `... daylight, nothing changed`.

**Log only:** the LUT step writes a new JPEG without GCam's own report. `X96Report501` reads it before that (only while the log is on) and writes one line: `X96_501 GCam's report of IMG_...: 20 frames, average merge factor 0.537, SNR of the reference 2.53, merged 11.33, noise at the end ...`.

## The street photos (other user, 85 mm, HDR+ Enhanced)
The coloured clouds in the sky go here too (simulated on his photos). What stays: in parts of the sky (up to 3600 x 850 px, one straight edge at x = 4670) the grain is 2 to 2.5 times as strong as beside it, as if only a few of the frames were in it. Not explained yet:
- none of the owner's 85 mm HDR+ Enhanced photos has it (merge factor 0.94 to 1.0, one indoors 0.54); GCam's noise values there fit the measured noise.
- Simulated: an XML in which the 85 mm noise model still ends at ISO 800 gives patches with 1.3 to 2.2 times the grain, but only with a regular reference of ISO 2500 to 3100. His photo info says ISO 309 to 389, so that alone does not fit.
- Needed: his log, his XML, the build, and one photo without LUT.

## Build
```sh
sh java/build.sh d8.jar apktool.jar                                                       # java/src -> smali/
python3 build501.py XENIUS_X96_500_UNSIGNED.apk XENIUS_X96_501_UNSIGNED.apk apktool.jar   # patch501.py, native/build.sh
```

## Checks
Reproducible (built twice). outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `test/native501.py`: the finished ARM code in an emulator gives the picture of the plain C (50 and 12 MP, RGB, RGBA, planes, gaps, odd sizes, halves in any order), writes nothing round it, refuses what it does not know. Made-up skies with a known colour: off by 0.10 of a step
  instead of 0.33, with the strong clouds of the street photos 0.31 instead of 0.82; brightness the same to 0.05 of a level. Two dark walls 8 steps apart, a roof against the sky, small coloured lights: nothing runs. A bright picture: not one value changes.
- `verify501.py`: the package; all other code letter by letter that of 500; `acquire.rg` from both APKs with the real libraries, 12 and 50 MP, four lenses: everything before the step as in 500, nothing after it; off file, library missing, no thread, late, interrupted, unknown picture; when it runs.
- `test/san501.c`: address, undefined behaviour and thread sanitizers: nothing. `test/report501.sh`: the report of eight photos byte for byte that of `tools/hdrp_decode.py`; the test of X96_495 with the new classes: ALL OK.
- 187 of his photos taken in the evening or indoors, before and after: mean colour change 0.2 to 0.7 of a step, at most 0.5 % of a photo more than 2.8; the ones with the largest changes looked at: no colour runs, dark corners cleaner.

About 0.35 G instructions, so an estimated 0.1 s per 50 MP photo. Not checked: a real phone.
