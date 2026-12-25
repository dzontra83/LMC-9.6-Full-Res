# X96_484 — the dark frames of 483 really work now; HDR+ Enhanced keeps its frames

**On the phone (25 Dec 22:08):** GCam's library takes the changes, no error. None of the eight test photos got dark frames, though: GCam planned one itself (4), lit rooms under the limit (3), nothing blown (1). See [X96_485](../X96_485/READMEX96_485.md).

Parent **X96_483**. Owner, 25 Dec 20:56: test of 483 (eight photos, x96.txt). 21:09: "HDR+E when you set 20f in full res gets 12f sometimes, it's a bug".

## What the test of 483 showed
No crash, no error. The dark frames come with exactly the light they should have (0.96 to 1.00), looking at eight frames takes 11 to 33 ms, the self-check passes. But:

| Photo | chosen by us | GCam's reference frame | Room, photo / plan |
|---|---|---|---|
| 18:00 street lamp | number 2, 1/8 of the light | the same, by its own score | **0.46** |
| 18:03 window star | number 8, regular | 1/4 | 0.89 |
| 18:05 table with star | number 2, 1/8 | a regular one: **middle of the star still blown** | 0.82 |

1. **GCam never took our choice.** 483 set `ShotParams.base_frame_override_index` when GCam's exposure settings were made. That is too late: `ila.T` makes the settings (`M`, our hook at its end), writes "no choice" (-1) over the value and starts the
   photo with a copy; only then comes the plan. The phone model of 483 called our two hooks one after the other and could not see it.
2. **The room gets darker.** GCam measures the light anew on the reference frame. On one with 1/8 of the light it found 1123 ms for the room, the plan had said 2427.

## What is new
- **`native/ae484.c`**, 1128 bytes, added at the end of `libx96cfa187.so` (`X96Cfa187.d(int, long, int)`). It changes GCam's library in memory, once per start, in the first dark place with GR1; the file stays as it is:

| Place in `libgcastartup.so` | before | after |
|---|---|---|
| `0x32af674`, setter of the reference frame, 3 words | stores every value | leaves the value alone when it is given a negative one |
| `0x3308cac`, `0x33077cc`, the last call before GCam looks at the value (two versions of its choice) | `bl 0x5f00b84` | through us: the value is taken back if the photo got no dark frames of ours, GCam chooses itself |
| `0x5a870d8`, call of "finalise the exposure" for plan and viewfinder | `bl 0x5a8784c` | through us: the result is noted |
| `0x5a871f4`, the same call for a photo's reference frame | `bl 0x5a8784c` | through us: if it is our dark frame, the measured brightness of the room is replaced by the plan's |
| `0x5a88134`, 16 words of a block that never runs (a developer switch) | | the way to our code |

  Sixteen words around these places are compared first; if one is different, or the memory may not be changed, nothing is touched and photos are as in 482. All limits after our value are GCam's own. Words are written whole, with the
  instruction cache kept in step (`dc cvau`, `ic ivau`), the way in before the calls.
- **Photos without dark frames of ours are as in 482 in every respect.** 483 also meant to pick the reference frame when GCam plans a dark frame itself; that is gone: nothing is held back there, and GCam chooses, faces and all.
- **Which reference frame:** GCam brightens a reference frame 26.5 times at most (`max_post_capture_gain`). So the frame must not be darker than white / room of the plan allow, or the room would get dark again: street lamp 1/4 instead of 1/8.
- **HDR+ Enhanced, 12 frames instead of 20:** a rule of ours from 260 / 263 against low memory: under 3000 MB free 12 frames, under 2000 MB 8. His phone often has 2500 to 3000 MB free at a photo. Now as many as fit, `(free - 300) / 96`, at least 8:
  20 frames from 2220 MB on. Normal photos take 17 frames without any such rule, also at 1971 MB (25 Dec 14:18, no problem). `x96_framecut263_off.txt` still switches the rule off.

Off: `x96_dark483_off.txt` (no dark frames, GCam's library untouched if it is there at the start). Log: lines `X96_483` and `X96_484`, among them "room as bright as planned: 2427.3 (GCam measured 1123.3 on the dark frame)". In GCam's own report: "Overriding base frame index", "Base frame index: 1".

## Files
```sh
sh native/build.sh OUT                                                                    # clang, ld.lld, llvm-objcopy (LLVM 18)
sh java/build.sh r8.jar apktool.jar                                                       # java/src/X96Dark483.java -> smali/
python3 build484.py XENIUS_X96_483_UNSIGNED.apk XENIUS_X96_484_UNSIGNED.apk apktool.jar   # patch484.py: X96Dark483, X96Cfa187 (one declaration), acquire.cap260, start line; the library
python3 -B test/native484.py libx96cfa187.so libgcastartup.so                             # the native part and GCam's code in unicorn
sh java/test/run484.sh                                                                    # X96Dark483 on a JVM
python3 -B verify484.py SMALI470 SMALI484 GCAM_SMALI...                                   # whole photos on the phone model, in GCam's real order
```

## Checks
Reproducible (built twice). Only classes5 and libx96cfa187.so differ from 483; in `acquire` only `cap260` and the start line. outsck / dexlayck / refck 0, tyck = the 3 old notes.
- `test/native484.py`, both real libraries in an emulator, far apart: GCam as it is writes -1 over our choice and measures the lamp photo's room at 908; after the changes the choice stays, its own code takes frame 1 ("Overriding base frame index"),
  chooses itself when the photo has no dark frames of ours, and the room comes out at the plan's 1962. Its own given numbers (0, 3) work as before; plan, viewfinder and other reference frames are not touched; registers are kept; a library with
  another word or memory that may not be changed: refused, nothing written; 23 words written in all, each inside the pages asked for, at three load addresses.
- `run484.sh`: the class in GCam's real order (settings, hook, -1, copy, measurement, plan), lamps of 0.9 to 30 times the white, plans with a room of 2 to 18 times the white, a lens with ISO 72 as its lowest, GCam's own dark frame, its own choice,
  photos given up; six runs of 250 photos with real threads; a refused library: photos as in 482.
- `verify484.py`: whole photos through the compiled classes and GCam's own frame code (model of 472), all four lenses, normal and HDR+ Enhanced: everything 483 was checked with, now in the real order, and the new cases. 171 jobs ALL OK.
  Photos where GCam plans a dark frame itself: frame for frame as without 483. 20 frames set: 20 at 4000, 2900 and 2300 MB, 17 at 1971, 12 at 1500, 8 at 900.
- As before: whole photos of 472 (values, net, kept, plain), `../X96_477/verify477.py`, threads of 472, 1818 lens switches, texts of the merge (`lib483.py`), highlight stretch (`lib481.py`: nothing changed): ALL OK.

## Known
- When GCam plans a dark frame itself (candle, tree with lamp: three of the eight photos), the rule of 470 stays: all frames as dark as that one, a noisier room. The mix of 483 could help there too; not in this build.
- 5e9 ns x ISO remains the limit to daylight; two of the eight photos (lit rooms with the star) were under it and got regular frames only.

Not checked on a real phone: a photo with these dark frames, HDR+ Enhanced with 20 frames.
