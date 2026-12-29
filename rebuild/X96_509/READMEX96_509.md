# X96_509 — 200 MP photos with GCam's merge 3

Parent **X96_508**. Owner, 29 Dec 07:55, with the log of 508: "It's fast as hell, but probably merge 0, let's do next, merge 1 or 3".

## What 508 did on his phone
Two photos with the 85 mm, HDR+ Enhanced, dark room, merge 0 (the Wiener filter, on the processor), 3 frames each: the camera took the 200 MP stream on both lenses, last frame exposed 1.2 s after the press, all frames in after 3 s, GCam's picture (16320 x 12288) after 7 to 7.6 s, JPEG after 8.1 and 8.9 s, files of 96 and 104 MB. Memory free: 3.0 and 3.8 GB at the press, 1.5 GB at the lowest. The camera gives ISO 800 at most in this mode (1640 asked for).

## Merge 1 or 3
Read out of GCam's library, for 16320 x 12288:

| | graphics memory | besides |
|---|---|---|
| Merge 3 (spatial_rgb) | 1.7 to 2.1 GB while it finds the shift of the frames, then given back | the merge itself runs on the processor and writes a picture of 1.2 GB |
| Merge 1 (Sabre) | about 4.3 GB (a target of 1.6 GB and one of 0.8 GB in full size) | 1.2 GB |

So merge 3. Merge 1 does not fit into this phone in one piece.

## What merge 3 needs with frames of 16 bits
GR3 hands its 50 MP frames over packed to 10 bits. A row of 200 MP would be 20400 bytes long then, and a texture may be 16384 wide, so the frames stay 16 bits wide. `lib509.py` checks the places in the library.

1. **LMC's "Sabre fix" stays on** (`lib_merge3_sabre_fix_key`, on for all lenses). 508 would have switched it off for merge 3, as GR3 does it for its packed frames: `x96_200merge3_on.txt` of 508 could not have worked. `acquire.equals` is that of 507 again.
2. **GCam's dark frame (Bento) has to be off.** With merge 3 it runs a search for blown tiles that takes frames of 10 bits only (0x348f7a0: `mov w1, #0xa`; "Input buffer base_frame has type uint8 but type of the buffer passed in is uint16", X96_111). This is also why DCG never finished a photo with merge 3 in X96_490.
   `ShotParams_bento_enabled_set(false)` does not do it on his phone: the library he uses (J0qZ96x) has "Bento always on" built in at 0x32af8a4, the setter writes 1 whatever it is given. (73 of 145 photos in which X96_369 wrote "off" had it on.) The byte is now written by the setter of its neighbour, `bento_use_separable_merge_set(address - 1)`, and read back by `cyclops_use_psl_for_base_frame_get(address + 1)`. Only for 200 MP photos.
   Without it GCam also plans no short frame of its own: all 3 frames have the same light.

## The rest
- **Which merge a photo gets** is chosen when the shutter is pressed: 3 frames with merge 3 from 2600 MB free memory on, 2 frames from 2200 MB, below that merge 0 as in 508. The file name says it: `..._9.6-200MP-M3.jpg` or `-M0`.
- **When merge 3 fails** (no photo 25 s after GCam gave the frames back, or the app was ended meanwhile), the next photo gets merge 0 by itself. Choosing ER in the menu starts with merge 3 again.
- **Noise.** In HDR+ Enhanced GCam was told half of what the camera says (X96_131). In the two photos that was 0.8 and 1 x of what there is, too little for merge 3: with that ratio it left out tiles in 50 MP (X96_112 to X96_131). The noise of the first frame is measured anyway (508); GCam is now told 1.5 x that, as in the 50 MP photos, within 0.5 to 1.2 x of what the camera says. For both kinds of photos.
- **GCam's report in the log.** Every photo carries GCam's own report. After a 200 MP photo its lines about the merge (method, frames, how much of each frame was used) and every step of 0.2 s or more go into the log, so that the log alone tells how it went.

| File in Download | |
|---|---|
| `x96_200merge0_on.txt` | merge 0 first, as in 508 |
| `x96_200mp508_off.txt` | no 200 MP, ER is ER |

Log: `X96_509 GCam: merge 3, dark frame (Bento) off, against the library`, `X96_509 ... that is 0.66 of what the camera says, GCam is told 0.99 of it`, `X96_509 DONE: JPEG 16320x12288, merge 3, 3 frame(s), ...`, `X96_509 GCam, ms: ...`, `X96_509 GCam: Merge method: spatial_rgb`.

```sh
sh java/build.sh d8.jar apktool.jar                                                       # java/src -> smali/
python3 build509.py XENIUS_X96_508_UNSIGNED.apk XENIUS_X96_509_UNSIGNED.apk apktool.jar   # patch509.py
python3 lib509.py libgcastartup.so                                                        # what it relies on in GCam's library
sh java/test/run509.sh PHOTO.jpg ...                                                      # the noise on made up frames, the report out of real photos
python3 verify509.py SMALI5_507 SMALI5_509 GCAM_SMALI...                                  # phone model
python3 verify509save.py CLASSES2_507 CLASSES2_508 CLASSES5_509 PHOTO.jpg ...             # the saved file
```

## Checks
Not run on a phone yet. Only classes5.dex differs from 508: X96Big508, and `run` (the start line), `apply` (noise), `equals` (that of 507 again) of acquire. Dex checks as the parent, built twice the same.
- `lib509.py`: every place in GCam's library named above. The settings of a photo that `ShotParams` holds (0x1e2) are the ones the merge asks (0x952 of the shot); the merge of 3 has a kernel of its own for 16 bits; all graphics steps are the same functions as those of merge 1, which takes the 16 bit frames of ER in 50 MP every day.
- `java/test/run509.sh`: noise on six made up 200 MP frames (known noise, 0 to 80 % of the picture full of detail), GCam's report out of real photos (GR1, GR3, DCG).
- `verify509.py`: the 508 suite on the phone model, changed for the new order: merge 3 with his library and with that of the app (bytes of the settings before and after, nothing else touched), merge by free memory, name of the file, way back to merge 0 after a failure, a crash or lack of memory, noise told in both kinds of photos; every other mode on every lens call for call as in 507.
- `verify509save.py`: the saved file is the same, byte for byte, as with GCam's own way. `../X96_507/shots507.py`: GR1 on four lenses, frame for frame as in 507.

Only the phone can show whether the graphics memory lasts, and what the picture is like.
