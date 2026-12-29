# X96_508 (vivo X300 Ultra): a test, 200 MP photos in the ER slot

Parent: X96_507. The owner, 29 Dec: "See how RawR pulls unremosaiced 200mp dng from vivo hal, pull 3f max, and then over ER try to make Google process 200mp dng into 200mp jpeg [...] Let's at least try to see if it works".
With ER chosen, the 35 mm (camera 3) and the 85 mm (camera 5) take three frames of 200 MP at most from vivo's camera, GCam is told the real size and makes one JPEG of 16320 x 12256 or 16320 x 12288. The 14 and the 200 mm stay ER with 50 MP; SR, GR1, GR3, DCG are as in 507.
Changed in the APK: classes5 (`X96Big508` new; one or two questions each in `acquire`, `X96Hold`, `X96Mem489`, `X96Meta153`, `X96Pro471`, `X96Saved495`, `X96View498`), classes2 (`pox.a`, `lwo.run`, `puq.aY`: one call each).

| File in Download, then start the app again | |
|---|---|
| `x96_200mp508_off.txt` | ER is the old ER |
| `x96_200merge3_on.txt` | merge 3 first instead of merge 0 |

## Where it comes from
- How vivo's camera hands out 200 MP was found by RawR (Ed): keys on the session and on every request, a short "decision" frame at the lowest gain, on which the camera chooses its full sensor mode, then the photos, nothing repeating meanwhile. It was tried on this phone
  with the project's own app P29 (`archive/root/XENIUS_P29_F200_2DNG_SOURCE.zip`). The code here is our own.
- The frames are plain RGGB (vivo's camera sorts the colours itself), 10 bits in 16, black 64, white 1023, 382 MB each.

## What was in the way in GCam
| Problem | Solution |
|---|---|
| Our frames go in as RAW10, a row would be 20400 bytes: wider than a texture may be | RAW16 at 200 MP |
| Merge 1 (Sabre) needs textures of the whole picture | merge 0 (on the processor), then merge 3 |
| vivo's 200 MP results have no white balance and no lens shading (RawR), and black 0 (P29). GCam reads the shading in its library, out of the whole result | colours, shading, noise from the last frame of the viewfinder; black 64 |
| A frame takes up to 4.5 s on the 35 mm (RawR) | 10 s for the first, 8 s for each further one; "you can move the phone" already when the last one is exposed |
| GCam copies a JPEG six times while it saves it; 100 MB each, 512 MB allowed | only the head goes that way, the picture is written straight behind it: same file, byte for byte |
| Memory: 1.2 GB of frames, about 2.8 GB at the end | 3 frames from 2400 MB free on, 2 from 2000, else 1; given back as soon as GCam lets go of them; no LUT and no watermark on a 200 MP photo |

Our own colour, noise and highlight steps are made for 50 MP and are left out; only the shadow curve every photo gets runs.

## It looks after itself
Merge 0 with 3 frames, merge 3 with 3, merge 0 with 1: when GCam makes no picture or the app is ended while it works, the next photo takes the next way. When none is left, or when the camera refuses the stream, the app starts again with the old ER.
Choosing ER in the menu forgets that and starts anew. The stills go to GCam's small RAW stream too, as in both recipes known to work; without an answer only to the 200 MP one, in the same photo.

## Checks here (it has not run on a phone yet)
- `verify508.py`: phone model with vivo's 200 MP mode as RawR and P29 describe it, on the compiled classes and GCam's own frame code: both lenses, normal and HDR+ Enhanced, slow camera, late results, lost pictures, small pictures, refused stream or session, little memory, GCam without a
  result, killed app, change of lens, second photo; every other mode on every lens call for call as in 507.
- `verify508save.py`: GCam's own saving code on photos with their HDR part, 507 against 508: the same file.
- `../X96_507/shots507.py`: GR1 on four lenses, frame for frame as in 507. Dex checks as the parent, built twice the same.

Only the phone can show whether vivo's camera delivers in GCam's session (four streams), whether the memory lasts and what the picture is like.

Log: lines with `X96_508`: size asked and answered, times, memory, what the camera says about its frame, noise by brightness, what GCam made of it.

## Build
```sh
sh java/build.sh d8.jar apktool.jar          # java/src -> smali
python3 build508.py XENIUS_X96_507_UNSIGNED.apk XENIUS_X96_508_UNSIGNED.apk apktool.jar
```
