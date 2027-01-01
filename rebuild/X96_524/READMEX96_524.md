# X96_524: GCam's example scenes, taught with the owner's good photos

**Do not use this build.** `X96Learn524.press` keeps its lock in v5, the second half of the 64 bit number in v4. Android refuses such a class, the app closes at the first press of the shutter and the off file does not help. X96_525 has everything below with that repaired.

Parent **X96_523**. Owner, 30 Dec 22:15: "is it possible to build same as Ray, to train the gcam from the samples we got, how to perfectly catch the scene"; 23:23: photos in folders, good and not so good in low light.
classes5: `X96Learn524` is new, `X96Top523` (says a curve once, it stood 41 times in his log), one call each in `acquire.apply` and `X96Soft496.y`, the start line. `libx96learn524.so` is new. GCam's file stays as it is.

Off (file in Download, then start the app again): `x96_learn524_off.txt`

## How GCam finds the exposure
By example. Its library holds 28847 scenes with the brightness that people chose for them (`start_release.dat`, trained 2024/08/27): 5008 for the highlights, 23839 for the room. A scene is 28 numbers, the light in slices from dark to bright. The scenes most alike count, by how alike they are; the mean of their brightness (T, 0 to 255) is what the photo is to get. Every photo's report says it: `long AE: conf 4.9/40 .. T-value: 100.9`. So it can be taught without a new network: with other examples.

Ray's networks (1483, looked at the same evening) do quad colour and noise. There is none for the scene or the exposure in it.

## What his photos say
| Photos in little light | brightness they got, on GCam's scale | GCam wanted |
|---|---|---|
| good, 18 | 95 (60 to 107) | 112 |
| not so good, 5 | 108 (78 to 124) | 111 |
| his others, 37 | 109 (84 to 163) | 118 |

No good one is over 107. (Two of the 18 are very dark night photos, there the longest exposure decides and not the list; the 16 others got 98, GCam wanted 111.)

## What is taught (`native/learn524.h`), in memory only
1. **His taste, in GCam's own examples.** Scenes with lights in little light: 115 becomes 106, 0.35 of every difference stays, never brighter than it was, nothing under about 101 changes. Lights: the brightest 2 % stand 1.9 (not at all) to 2.4 (fully) over the mean, in the natural logarithm. Little light: scene brightness 1.8 (fully) to 3 (not at all). Two thirds of it with faces.
2. **His photos as examples** (`native/own524.inc`): 16 good ones and 4 that were only too bright (living room lamp and kitchen: they get what the good ones of the same place got), 12 cut-outs of each, 276 with the ones for faces. Those come only from photos with people in them.

One example alone would not do it: 1 photo makes up 12 % of the decision, 6 make up 45 %, 20 make up 68 %. So both parts are needed.

`test/scene524.py` makes the examples out of finished photos: tone curve, HDR gain map and colour matrix undone, then cut into the 28 numbers. Against the reports of 84 photos it is off by 3.4 levels of 255.

| With the photo itself and its neighbours left out | GCam alone | taught |
|---|---|---|
| off from what he wants, typical / worst / mean | 10.9 / 28.4 / +8.9 | 3.6 / 18.0 / +1.5 |

| What changes on his 84 photos | mean | most |
|---|---|---|
| daylight | -0.2 levels | -1.6 |
| little light, no strong lights | -0.8 | -2.4 |
| with lights | -7.1, about 0.3 stop | -13.9 |
| with lights and faces | -6.7 | -10.2 |

The highlights (sun, lamps) keep GCam's list. What a lamp looks like is 521 to 523.

## In the log, after every photo
`X96_524 scene, room: 20.00 ms, light 0.05, lights over it 3.59; GCam's list 118, taught 106; alike 7.4, your photos 8.4, they count 31 %; numbers <88 bytes>; look 1 of 4`
These are the exact numbers GCam works with. The next photos can be learned from without the way back from the JPEG: `python3 test/scene524.py log X96.TXT`.

## How it gets in (`native/learn524.c`)
- At the press of the shutter, before GCam measures for the burst. The list object (made by `0x5afd2f8`) gets the place and the number of a longer list of ours, 24115 scenes. No code of GCam is changed for that.
- For the log one call (`0x5a84140`) goes through four free words at `0x5a881a0`; nothing is changed there.
- 27 words and the list's own data are checked first. Another library: nothing happens, exposure as in 523, the log says so.

## Checked
- `test/check524.py APK`: GCam's own search in the ARM64 interpreter with both lists, 248 scenes: the same brightness as our arithmetic within 0.0001; likeness, 12000 pairs, within 0.000002; off again: as before; 16 cases of a changed word, no write access or no memory: nothing changed.
- `verify524.py`: whole photos frame for frame as in 523 (SR, GR3, GR1; 35, 85, 14 mm; evening, HDR+E, day), the class with everything that can go wrong on the way.
- Built twice, the same file. dex checkers: outsck, dexlayck, refck 0 problems; tyck: three old notes in `crg212` and three real ones in `X96Learn524.press` (see the top; overlooked at first).
- **Not tested on a phone.**

## Not in it
- The hard borders of sun and lamps in his "not so good" photos: those are from builds before 521 to 523.
- Two 12 MP photos of the living room lamp (26 Dec 07:37:47, 16:39): all their frames had the viewfinder's exposure, 2.7 to 3.1 times too much for the patch of light on the wall. It is burnt in the RAW, no list can bring it back. It would need darker frames for 12 MP.
