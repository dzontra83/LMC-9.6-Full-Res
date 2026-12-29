# PROBE200 — a small app of its own that asks vivo's camera for unsorted 200 MP frames

Owner, 29 Dec: "Why don't you build probe app separate". The test inside GCam (X96_511, X96_512) hung in GCam's own camera session before the ways that matter had their turn.

**Version 6**: as 5, and the 12 MP RAW stream is measured too. The recipe that came out of all this is in X96_513, see [the handoff](../../docs/X96_513_HANDOFF.md).

**Version 5** (`Photo.java`): 3 photos of 3 frames in a row with the viewfinder in between for 1.5 s, and 3 + 3 with only a moment of it: two bursts right behind each other make the camera service fall over.

**Version 4** (`Photo.java`): as GCam has it, viewfinder, 12 MP RAW, 200 MP RAW and a small stream in one session, the sensor mode on the still only; 3 at once, 3 + 3, 5 at once.

**Version 3 (2)** (`Photo.java`, after the find): a viewfinder, two lenses, Shoot. The same scene in 200 MP cells (6 frames one by one, in pairs, 3 at once: a burst of 5 made the camera service fall over after 2), 50 MP cells (sensor mode 3 / 4), 200 MP as vivo sorts it; how long the camera takes to change from the viewfinder and back; and whether the mode on the still alone, or a session together with the viewfinder, is enough. `Download/X96_cells_35mm_TIME.zip` with three places of the picture. Test: `test/Run2.java`.

**Found on 29 Dec, both lenses:** cells of 4 x 4 come in a session of our own with the 200 MP RAW16 stream **and a small YUV stream**, `forceSensorMode` 0 on session and still, no other keys of vivo's but key 40 (and 33 = 2, perhaps not needed): first frame after 0.35-0.45 s, the next every 0.29 s. RAW alone: camera error 4.

**Version 1** (`Probe.run`, no button any more):

- One button. 35 mm (camera 3), then 85 mm (camera 5): viewfinder for exposure and focus, then 16 ways (`src/xenius/probe/Way.java`), each with a freshly opened camera. A way that hangs costs 9 s and nothing else.
- Ways: stream or photo, RAW alone or beside a small YUV stream, `forceSensorMode` 0 on session and / or still, vivo's 200 MP or 50 MP keys, 16 or 10 bits, key 33 = 2 (leaves out vivo's picture layer), platform / engineer remosaic, Android's pixel mode, without key 40.
- Tells from the pixels whether the colours come in order or in cells of 2 x 2 / 4 x 4. `Download/X96_probe_TIME.zip`: `info.txt` (a line for each way), a report, the camera's result and a piece of the middle for each, 9 pieces and the places table of the first with cells on each lens, everything the cameras say about themselves and the names of all their keys.
- Keys 33 and 40 of vivo's store are put back at the end, or at the next start.
- The recipes of `photo` (X200 Ultra) and `stream_33` (test on the X300 Ultra) are what RawR (Ed) found; no code of his is in here.

`sh build.sh jadx-all.jar apktool.jar test.keystore OUT.apk` (key for tests only, not in the repository). `test/Run2.java` runs the whole app against a pretend Android (`fake/`).
