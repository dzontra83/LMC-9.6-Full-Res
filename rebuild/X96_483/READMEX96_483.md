# X96_483 — GR1 in dark places: a few dark frames in the burst, so that lamps keep their texture

Parent **X96_482**. Owner, 25 Dec 16:14: "since we are now changing the Gcam from inside, could we maybe implement something similar how Ray merges frames for great highlights", with the same dark room and salt lamp in both apps.

**Fault, found on the phone (25 Dec 20:56):** GCam never took the reference frame chosen here, it writes its own "no choice" over it; and with a dark reference frame the room can get much too dark. Put right in [X96_484](../X96_484/READMEX96_484.md).

**Own code.** The idea (frames of different light, the dark ones for the lamps, the bright ones for the room) is as old as HDR. Nothing here is taken from Ray: no code, no shader, no tables, no names. GCam's own merge does the
work; what is new is which frames it gets, which one it lays the others on, and one line in our merge kernel.

## Why ours blew the lamp
Photo of 24 Dec 21:15 (468), from GCam's report in the file: all 22 frames 66.7 ms at ISO 905, 0.26 % of every raw frame over the white. GCam planned no dark frame ("AE does not anticipate clipping"), wanted a white of 596 ms and could only
get 1097 ("highlights will be blown out"). What no frame holds, no merge can bring back.

## What it does
- **Burst:** the first six frames get 1/8, 1/8, 1/4, 1/4, 1/2, 1/2 of the light: same shutter time, lower ISO (from ISO 50 down: shorter). The rest as in 482, same number of frames.
- **Reference:** the first eight frames are held back and looked at (share of the picture over 1x, 2x, 4x the regular white, read from the 1/8 frames). The *brightest* kind of frame that still holds the lamps becomes GCam's reference
  frame, the sharpest of that kind (`ShotParams.base_frame_override_index`), and its white the white of the photo (the byte of 469). Not simply the darkest: too much room above the lamps makes them dull, GCam lifts highlights by 1.7 at most.
  Nothing over the regular white: a regular frame is the reference, the white stays.
- **Merge:** GCam scales every frame by its true exposure and leaves out what is blown. Our kernel (`glsl/merge483.glsl`, one line more) lets bright frames count more, as their light deserves.
- **Noise values:** GCam's read noise for low ISO is far over the measured one; for the dark frames it is scaled with the ISO, or the finished photo would be smoothed too much.
- The merge self-check of 478 now also draws two frames of another light. New text -> the phone tests once again.

## When
50 MP, photo mode, GR1, normal and HDR+ Enhanced, automatic exposure, viewfinder over 5e9 ns x ISO (the limit of 469 / 470; daylight is untouched), at least 0.05 % of the viewfinder picture blown in the last 3 s, 12 frames or more, shutter 1 to 200 ms.
**Not** when GCam plans a dark frame itself: then the rule of 470 stays (all frames as dark as that one) and only the reference is chosen here, the sharpest of the first five.
Off: `x96_dark483_off.txt`. Log: lines `X96_483`.

## What it costs
Simulation with his noise values, his plan (66.7 ms, ISO 905, 17 frames) and GCam's rejection as read in its library: noise x 1.07 in the room, x 1.13 in the shadows; lamps right up to 8 times the old white, colour ring included.
The quick preview is made from the reference frame alone and can look grainy until the photo is ready.

## Safety
A frame whose own light does not fit its data (0.6 to 1.7) is never the reference. A frame missing: the clock lets the others go after 1.2 s + 8 shutter times. Next photo, closed camera, stopped burst: the frames go back. Any error: photo as in 482.

## Files
`java/src/X96Dark483.java` (new), `X96Merge478.java` / `X96Text478.java` (test frames, text); ten calls in `acquire` (`patch483.py`); the text in `libx96cfa187.so`, same length, no code.

```sh
python3 -B java/gen.py; sh java/build.sh r8.jar apktool.jar                               # writes smali/
python3 build483.py XENIUS_X96_482_UNSIGNED.apk XENIUS_X96_483_UNSIGNED.apk apktool.jar
sh java/test/run483.sh                                                                    # X96Dark483 on a JVM
sh java/test/run478.sh libgcastartup.so                                                   # the self-check on Mesa; then Run478 as it says
python3 -B test/lib483.py libx96cfa187.so libgcastartup.so                                # unicorn
python3 -B verify483.py SMALI470 SMALI483 GCAM_SMALI...                                   # whole photos on the phone model of 472
```

## Checks
Reproducible (built twice). Only classes5 and libx96cfa187.so differ from 482; in `acquire` ten calls and the start line. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `run483.sh`: the class with made-up frames of a room with a lamp (0.9 to 30 times the white): the reference is the kind that is needed, the sharp one of the two, normal and HDR+ Enhanced; frames with wrong light, lost frames, stopped bursts,
  next photo, closed lens, ISO floor, manual, GR3, 12 MP, portrait, daylight, off file. Then six runs of 250 photos with real threads: every frame ends in one place, once; nothing hangs.
- `verify483.py`: whole photos through the compiled classes and GCam's own frame code (model of 472, GCam's library rules included), all four lenses, normal and HDR+ Enhanced: every frame with its own data, the reference second,
  the white set and taken back; lost frames, camera stops, quick second press, GCam's own dark frame, plan too long for the lens, off file. 96 jobs ALL OK.
- Self-check of the merge on Mesa: all eight texts right with frames of three kinds of light; a fault in the new line is found; `lib483.py`: the phone's library makes exactly the program that is tested.
- As before: whole photos (values, net, kept, plain), `../X96_477/verify477.py`, threads of 472, 1818 lens switches: ALL OK.

## Known
- **Brightness of the room:** GCam decides it on the reference frame, now a dark one. In 25 of his photos with a reference 2.5 to 9 times darker than the viewfinder it chose 0.96 of the viewfinder's value (median), 4 of 25 under 0.8.
  If the room moves too much on the phone: the library has a developer value for exactly this ("Overriding final long TET"); what is missing is the plan's own number. To be looked at with real photos first.
- GCam looks for hot pixels on the reference frame; at low ISO it finds fewer of them.
- 14 mm, normal mode: a plan longer than 50 ms is not used (186), such a photo has no dark frames. 35, 85 and 200 mm take up to 100 ms (468, 469).

Not checked: a real phone.
