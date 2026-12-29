# X9U_029: no spots of grain in the darkest places of night photos

Parent: X9U_028. Off: `x9u_dark029_off.txt` in Download.

**What was wrong** (OPPO, 27 build, 1x, HDR+E, no LUT, 28 Dec, 21:40): round spots of grain on pure black, and colour blotches, in the darkest parts of the photo. GCam took 20 frames of 10 ms at ISO 288, so these places got almost no light (0 to 7 of 255). The grain is stronger than the picture there, and everything below black is cut off, so grain is left only where a place is by chance a little above black. The merge itself is fine, and bright parts are clean.

**What it does**: the last step of the finished 50 MP picture (`X96Dark029`, `native/dark029.c`). In cells of 8 x 8 pixels that are under 12 of 255 and hold more grain than picture, the pixels get the smoothed colour of the surroundings. Edges stay, cells with a part of a light in them keep all their pixels, brightness stays the same. Only at night (viewfinder over 1.5 ms x ISO 1000), only 50 MP. Two threads, 25 MB for a moment.

**Price**: the faintest texture just above black (leaves at 3 to 5 of 255) gets smoother.

| Test | What |
|---|---|
| `test/native029.py lib.so` | ARM code in an emulator = plain C, sizes, RGB / RGBA, nothing written outside, lights, edges and bright places stay |
| `test/san029.c` | every read and write inside the picture and the room |
| `java/test/run029.sh` | the real class with the real JNI: night yes; daylight, off file, 12 MP no |
| `test/dark029.py h.so IN OUT.png` | on a photo |

Build: `java/build.sh`, then `build029.py` (compiles the library itself).
