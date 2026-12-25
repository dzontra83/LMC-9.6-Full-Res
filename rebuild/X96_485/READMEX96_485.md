# X96_485 — dark frames for the lamps also where GCam plans one itself, and in lit rooms in the evening

Parent **X96_484**. Owner, 25 Dec 22:08: eight photos and x96.txt of 484.

## What the test of 484 showed
GCam's library takes the changes of 484 on the phone ("GCam takes our reference frame and the planned brightness"), no crash, no error. But **none of the eight photos got dark frames of ours**, and none was HDR+ Enhanced:

| Photos | light in the viewfinder (ns x ISO) | why not |
|---|---|---|
| 4: kitchen with its lamps (35 and 85 mm), wall lamp | 7.9e9 to 7.8e10 | GCam plans a dark frame itself: left to the rule of 470 on purpose |
| 3: living room, lamp from above, lamp from below | 1.8e9 to 4.6e9 | under 5e9, "no dark place"; the lamps from below: 3.4 % of the photo burnt to white |
| 1: cat and tulips | 1.9e11 | nothing blown, right so |

How good is 470's rule in the first group? It takes *all* regular frames down to 0.43 to 0.64 of the light of GCam's plan, by GCam's own dark frame, and that one is simply 1/6 of the viewfinder's light, whatever the lamp is like.
In the finished photos the lamp discs are still flat white (0.05 to 0.43 % of the picture at 250 and more in all colours). GCam's "saturated pixels" say nothing about lamps near the edge: they count the middle quarter of the picture only
(found with our own count in the photos of 483: 1.30 against 5.0 %, 0.51 against 2.1 %).

## What is new
- **GCam plans a dark frame itself:** the regular frames keep the light of the plan, and the first ones are our dark frames, as in 483. The one that is needed becomes the reference, by what is in the frames. GCam's own dark frame stays in the burst, in its place.
  Simulation with the measured noise, against the rule of 470: 2 x 1/4, 2 x 1/2, 12 regular frames give 1.7 to 2.6 times more room above the lamps with x 0.80 to 1.05 of the noise in the room, x 0.70 to 0.96 in its dark parts.
- **Lit rooms:** from 1.5e9 ns x ISO on (daylight is below, also at a window in the morning) instead of 5e9.
- **Only dark frames that can be used.** The reference frame's white is the photo's, so the darkest frame decides how far room and lamps are apart in the photo (GCam: 9.8 usually, 24 when it is told to keep highlights): at most 16 in these photos,
  20 in the dark places of 483. Two to six dark frames, two of a kind, the darkest never under 1/4 in the new cases, 1/8 in the old ones.
- **None shorter than one flicker of the lamps** (10 ms, 8.3 ms with 60 Hz; the viewfinder's shutter tells which): lower ISO first, a multiple of it where that costs little. A lit room at ISO 50 has one kind left, 10 ms: 1/2 to 1/2.4 of the light.
- **A blurred frame is not the reference** when another kind has a sharp one: contrast is compared across all kinds, blown parts and noise taken out.
- **Brightness of the room:** 484 gave GCam the plan's value in any case. Now its own measurement on the dark frame stays unless it is under 0.9 of the plan. Living room of 22:04:15 with the television on: plan 57.7 ms, measured 136; the plan's would have been 1.2 EV too dark.
- When GCam plans a dark frame, "keep highlights" (the byte of 469) is on for these photos also with a regular reference: what the raw frames hold, the photo shows.

Off: `x96_dark485_off.txt`: only the dark places of 483, 470's rule where GCam plans a dark frame. `x96_dark483_off.txt`: no dark frames at all. Log: lines `X96_483` as before; "it plans a dark frame itself"; "none fits"; `X96_485 room as GCam measured it`.
The photo info (shutter, ISO) is that of the reference frame, as always in GCam: 1/50 s and ISO 50 in a dark kitchen are right.

## Changed code
`X96Dark483` (new version); `acquire.hl469` asks it first (`ours`): the regular frames of a photo with our dark frames are not darkened; `acquire.bracket149` (HDR+ Enhanced, two exposures in the plan) calls `X96Dark483.plan` as its other end does; start line.
`native/ae485.c` = `ae484.c` with one comparison more (`if (m < w)`), in its place at the end of `libx96cfa187.so`.

```sh
sh native/build.sh OUT                                                                    # clang, ld.lld, llvm-objcopy (LLVM 18)
sh java/build.sh r8.jar apktool.jar                                                       # java/src/X96Dark483.java -> smali/
python3 build485.py XENIUS_X96_484_UNSIGNED.apk XENIUS_X96_485_UNSIGNED.apk apktool.jar   # patch485.py
python3 -B test/native485.py libx96cfa187.so libgcastartup.so                             # the native part and GCam's code in unicorn
sh java/test/run485.sh                                                                    # X96Dark483 on a JVM
python3 -B verify485.py SMALI470 SMALI485 GCAM_SMALI...                                   # whole photos on the phone model, in GCam's real order
```

## Checks
Reproducible (built three times). Only classes5 and libx96cfa187.so differ from 484; in `acquire` only `hl469`, `bracket149` and the start line. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `test/native485.py`: everything 484 was checked with, in GCam's own code; and a room that GCam finds brighter on the dark frame than asked for stays as it is to the last digit.
- `run485.sh`: the class in GCam's real order, normal and HDR+ Enhanced: the dark places of 483; the light and plans of the eight photos of 22:04 to 22:06, with and without a dark frame of GCam's; 60 Hz; plans with room / white from 2 to 18; blurred frames of one
  kind or all; the camera's data late or never, also those of GCam's own dark frame; frames lost, wrongly exposed, unreadable; the next photo, closed lens; daylight, both off files. Six runs of 250 photos with real threads, a third of them with GCam's own dark frame: every
  frame ends in one place, once. A refused library: photos as in 482.
- `verify485.py`: whole photos through the compiled classes and GCam's own frame code (model of 472), all four lenses: 226 jobs ALL OK. The reference is the second frame GCam gets, its own dark frame stays in its place, room and white as wanted;
  ten photos in all kinds of light one after the other; frames lost; off file: frame for frame as without this class; daylight: GCam's library not even touched.
- Simulation of the merge (measured noise, GCam's rejection as read in its library), against 484: kitchen as above; lit rooms: noise x 1.06 to 1.12 in the room, x 1.11 to 1.25 in its dark parts, the light around the lamp right to 1.5 % instead of 35 % (95 % of the places).
- As before: whole photos of 472 (values, net, kept, plain), `../X96_477/verify477.py`, threads of 472, 1818 lens switches, texts of the merge (`lib483.py`): ALL OK. Highlight stretch (`lib481.py`, 484 against 485): the same to the last digit, no brighter pixel comes out darker (its line begins with WRONG when the older library has the fix of 481 already, as here).

## Known
- A lamp seen right from below is some 25 times brighter than the white of a lit room's frames (estimate): its disc stays white. What gets better is its rim, the glass and the light around it.
- Shorter frames than 10 ms would hold more in lit rooms, if the lamps do not flicker. The log now says how much is still over the white of each kind; to be decided with real numbers.
- With a plan that already needs a wide range (room / white over about 10) no dark frame fits: 470's rule.

Not checked: a real phone.
