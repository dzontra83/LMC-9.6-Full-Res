# X96_513 — 200 MP from raw frames, put in order by our own code

Parent **X96_512**. Owner, 29 Dec 00:32: "See how RawR pulls unremosaiced 200mp dng from vivo hal ... make Google process 200mp dng into 200mp jpeg"; 10:16: "the textures are too smooth, especially on main"; 13:50: "Why don't you build probe app separate" (`../PROBE200`).

**On the phone (29 Dec, 15:42, four photos):** works from press to file, frames in after 1.6 to 2.2 s, saved after 12 to 16 s, no fallback. The pictures are not good yet: coloured thin lines on coloured walls and jagged blown edges (both from our sorting, causes found), too little gained from 2 or 3 frames, dark shadows in HDR+ Enhanced. Details and plan: [handoff](../../docs/X96_513_HANDOFF.md).

## How the raw frames come
Found with the test app on his X300 Ultra, on both lenses: a session with the viewfinder, the 12 MP RAW stream, the 200 MP RAW16 stream **and a small YUV stream**, none of vivo's 200 MP keys on it, no decision frame; the still carries `vivo.control.forceSensorMode` {0} and nothing else of vivo's. Key 40 as ever.

| | raw | put in order by vivo |
|---|---|---|
| 35 mm, frames after the press | 0.55, 0.83, 0.97 s | 4.7 s for the first |
| 85 mm | 0.60, 0.89, 1.03 s | 1.2 s for the first |

Three at once at most, and never a second burst before the viewfinder has run again: then vivo's camera service falls over (5 at once, 3 + 3 right behind each other). With the viewfinder in between: 9 frames in 3 photos, no trouble.

## What the frames are like
Cells of 4 x 4 pixels of one colour, 10 bits, black 64. **One lens covers 2 x 2 pixels** on both sensors (out of focus the pixels behind one lens see the scene up to 20 pixels apart), so there is no more true detail in them than 50 million lenses can give. On the 85 mm the pixels behind a lens get up to 20 % more or less light towards the corners.

`native/cell513.c` (libx96cell513.so, own work, no imports, memory by mmap, 6 threads), in place, before anything else looks at a frame:
1. each 2 x 2 becomes one value (what the pixels behind a lens disagree about is gone);
2. the 16 places of a cell get the same mean, one smooth bowl over the frame for each place (85 mm: red up to 2.6 %);
3. green at every lens from the smoother of the two directions, red and blue as ratio to green (in the logarithm of the light);
4. back to 200 million pixels in the order R G / G B (Lanczos 3), rounded up or down by chance.

Noise, measured on his frames in room light (power, in parts of what the camera says): 35 mm 0.6 to 1.0, vivo's 1.6 to 2.7; 85 mm 0.2, vivo's 0.5 to 0.9. So one of these frames is as clean as about three of vivo's. Detail in room light: the same. By day vivo smooths far more; not compared yet.

## Falls back by itself
Off: `x96_200raw513_off.txt` = 512. Two photos without a frame, a session the camera refuses, no viewfinder, a viewfinder that comes with more than 10 bits, or a crash while the frames are taken: from then on vivo puts the frames in order, as in 512, until 200MP is chosen in the menu again. Raw photos get 3 frames at most.
The test `X96Raw512` (`x96_200probe_on.txt`) is gone.

```sh
sh java/build.sh d8.jar apktool.jar
python3 build513.py XENIUS_X96_512_UNSIGNED.apk XENIUS_X96_513_UNSIGNED.apk apktool.jar   # patch513.py, native/
python3 test/native513.py libx96cell513.so
sh java/test/run513.sh PHOTO.jpg ...
python3 verify513.py SMALI5_507 SMALI5_513 GCAM_SMALI...                                  # -q: without the comparison of all other modes
```

## Checks
classes5.dex: X96Big508, X96Cell513 in place of X96Raw512, the start line; the new library; nothing else. Dex checks as the parent.
- `test/native513.py`: made-up raw frames with bars, a saturated disc, a thin ring; pixels behind a lens 20 % apart, out of focus by 6 and 20 pixels, red places up to 5 % apart, near black, lamps, edges of the frame: no trace of the cells, light kept, full stays full; the same with 1 to 8 threads; nothing written outside; the finished ARM library = C.
- `verify513.py`: the 512 suite with the off file, call for call; raw: no vivo key anywhere but the one on the still, 3 at once to our stream only, each frame put in order once before GCam gets it, three photos in a row, a lost frame, one that cannot be sorted, no frame twice, camera error, refused session, no viewfinder, crash, memory, no library.
