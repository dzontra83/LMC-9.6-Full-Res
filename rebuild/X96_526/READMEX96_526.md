# X96_526: near things lined up too, 35 mm without a tint, lamp lessons under lamps only

Parent **X96_525**. Owner, 31 Dec 11:21: "Blotches on the red star".
classes5: `X96Near526` and `X96Tint526` are new, `X96Learn524` asks for the colour of the light, one call each in `acquire.apply` and `X96Soft496.y`, the start line. classes2: GCam's `tbt.q`, two calls. `libx96near526.so` is new, `libx96learn524.so` is changed. GCam's library stays as it is.

Off (files in Download):

| File | What | Asked |
|---|---|---|
| `x96_near526_off.txt` | near things lined up as in 525 | at every press of the shutter |
| `x96_tint526_off.txt` | 35 mm lens table as vivo gives it | with every frame |
| `x96_learn524_off.txt` | nothing taught at all (from 524) | at every press; start the app again |

## 1. The blotches on the star (GR1, 50 MP)
Not new in 525: 524 and before have them too. A star hangs before a painting. When the hand moves a little, the star moves against the painting, by up to ten pixels in a burst.
GCam lines the frames up in tiles of 16 x 16 pixels, on a grey picture. Red threads and a grey painting are equally bright in it, so many tiles come out 1 to 9 pixels wrong. Its test for moved things allows a lot where there is much texture, so those frames are mixed in: frayed edges, dark blotches, threads that go soft.

What is done now, right behind GCam's alignment (`native/near526.h`):
1. A quick look at every frame: does it fit the first one, moved as GCam says? What fits stays, to the bit.
2. What does not fit is lined up again, on red, green and blue apart. First the ways of the tiles around it, then all steps up to 12 pixels, then exactly. The new way is taken only when it fits clearly better.
3. A thread shows its way only across itself, so neighbours that go the same way share what they know.

### Numbers
Desk, GCam's own alignment, merge and last step, bursts of 16 made-up frames, so the right picture is known. Off from it near the near things:

| Scene | brightness | colour |
|---|---|---|
| Red star before a painting | -29 % | -31 % |
| Red star, less movement | -14 % | -14 % |
| Twigs before a wall, day | -2 % | -2 % |
| Flowers before a wall | -3 % | -4 % |
| The four together | -16 % | -13 % |
| (with the exact ways) | -17 % | -23 % |

- Still scenes, 13 pieces of the owner's photos: as before (brightness -1 %, colour and grain 0), 0.5 to 8 % of the tiles are changed.
- Things that walk through a still scene, 8 cases: inside brightness -1 %, colour -1 %; their border -4 % and -4 %; around them -1 %.
- Drawn threads, across the thread: more than a pixel off in 7.8 % of the tiles before, 0.3 % now.
- A stricter test for moved things was tried too. Alone it brings little, with the right ways nothing. Left alone.

### Cost
At most 512 blocks of 128 x 128 pixels a frame get the exact step, the loudest first. Expected on the phone: under a second for most photos, about two with twigs all over it. After 4 s in one photo the other frames stay as GCam lined them up. The log says the real time.

### In the log, after every GR1 photo (this one is from the desk)
`X96_526 near things: 4 frames gone through; 167 places of 128 x 128 did not fit, 7646 vectors new; 1500 ms, at most 749 at a time; tiles begin up to 0 0 off`

### How it gets in (`native/near526.c`)
One call, that of the alignment (0x35cebc4), goes through four words of a block that never runs (0x35cee1c). GCam's own alignment runs first, with the same arguments. 56 words are checked before anything is changed. Only calls of merge 1 with quad frames are looked at; SR, GR3, 12 MP: GCam's own way.

## 2. 35 mm: green corners, pink middle (all 50 MP modes)
Measured in 42 of the owner's photos in two ways: red is missing in the corners by 6 %, blue by 4 % (day) to 9 % (lamps). It comes from vivo's table of the lens shading. `X96Tint526` puts it right in GCam's copy of the table, frame by frame, by the colour of the light.
The white balance of the whole photo stays. A table that GCam would refuse after the change is left alone. 85 mm has nothing to correct, 14 mm and 12 MP were not measured: left alone.
A white wall taken with the 35 mm would make the numbers exact.

## 3. What the lamp photos taught counts under lamps only
The owner's examples for 524 were 16 photos under lamps and 2 at dusk. 525 used them in rooms by day too and made those darker. Now the colour of the light decides: red / blue of 80 % and less, all of it; 92 % and more, nothing; in between in proportion. By day the exposure is as before 524.
In the log: `X96_526 learned: red / blue of the light 110 %, what your evening photos taught counts 0 %`

## Checked
- `test/check526.py APK`, near: GCam's own alignment in the ARM64 interpreter with the library of the APK, alone and out of the whole of AlignRawFrames. Switched off, other merges and Bayer frames: bit for bit GCam's. Quad: exactly the vectors `near526.h` makes on a desk, all four patterns, with and without threads. Registers, stack, memory, no memory, too much time; 17 cases of a changed word or no write access: nothing changed. 840 frames between forbidden pages: no read beyond.
- `test/threads526.c`: six threads make the same vectors as one, no races.
- `test/check526.py APK`, learn: GCam's own exposure search with 0, 5, 50 and 100 % of what was taught.
- `test/tint526.py APK`: GCam's own check takes every changed table that it took before.
- `verify526.py`: whole photos frame for frame as in 525 (SR, GR3, GR1; 35, 85, 14 mm; evening, HDR+E, day), the lens table value for value, the classes with everything that can go wrong on the way.
- Built twice, the same file. dex checkers: 0 problems in classes5, the 81 old notes in classes2.
- **Not tested on a phone.**
