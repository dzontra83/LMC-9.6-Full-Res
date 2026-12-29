# X96_518: the lamp limit of 517 also with faces, and a test switch for GR3's dark frame

Parent **X96_517**. Owner, 29 Dec 20:30, with four photos and a log of 517: "GR1 same, you messed up GR3 somehow". classes5 only: `X96Room517.limit`, `acquire.zsl186`, start line; `X96Short518` is new.

## GR1: why nothing changed
517 kept its limit off when there are faces in the picture. That was not agreed with the owner, and both photos had one: the actor on the television. No line `X96_517` in the log, room to white 10.4 and 11.3 : 1 as before.
**Now** only a tap or a long press switches it off. The two photos would get 6.1 and 6.6 : 1 (room 94 -> 56 and 102 -> 60 ms).
Price: people under lamps get darker too, by 1.7 at most, and part of what 500 did for faces on a television (never under 0.85 of the viewfinder) is taken back there. Off: `x96_lamproom517_off.txt`.

## GR3: what was found
Both photos of 517 have a burnt, grey patch on the wall under the left lamp; GR3 of 19:54:51 (516, 22.4 ms x gain, tonight 21.8 and 21.6) kept the wall there.
- **517 did not do it.** GCam's numbers of both photos, put through the finished code of 516: the same frames stay out (13 to 17, and 12). At 20:28:35 the new check did not even run. Nothing else in 517 touches GR3.
- In the patch green is cut off, red and blue are not: that is the regular frames, GCam's one dark frame was not used there.
- **20:28:35 was HDR+ Enhanced** (the GR3 photos of 516 were all normal). There the dark frame counts 0.28 against 1.00 for each of 14 others, and "Bento applied: false".
- **20:28:47, normal:** "Bento applied: true". GCam's mask (its OpenCL text is in the library, `Mask_AdjustHighlightMaskAndGenerateInpaintingMask`) trusts the dark frame less where it is darker than the regular frames say, and what it does not trust is filled from the burnt ones.
- **Possible reason, not proven:** the dark frame is 8 ms, four fifths of a flicker of mains light. Under lamps that flicker fully it can be up to 23 % darker or brighter, depending on the row. The regular frames had 10 ms, a whole flicker. Then it is chance which photo comes out well.

**Test switch `x96_bento10ms518_on.txt`** (without it nothing changes): GR3's dark frame gets 10 ms and less ISO, the same light: 8 ms ISO 72 -> 10 ms ISO 58. Normal mode only. Not where ISO 50 would make it more than 15 % brighter.
Log: `X96_518 dark frame of GR3 for a whole flicker of the lamps: 8000000 ns ISO 72 -> 10000000 ns ISO 58`

## Build and checks
```sh
python3 build518.py XENIUS_X96_517_UNSIGNED.apk XENIUS_X96_518_UNSIGNED.apk          # no JDK, no apktool
python3 verify518.py SMALI5_517 SMALI5_518 GCAM_SMALI...                             # whole photos on the phone model
```
Owner, 29 Dec 22:26: "All is good, push 518"; no photos or log of 518 were looked at. Built twice, the same file, one file changed. outsck / dexlayck / refck 0, tyck = the 3 old notes.
`verify518.py`: without a file SR, GR3, GR1 on four lenses, normal and HDR+ Enhanced, call for call as in 517; the limit with a face, after a tap, by day, switched off; the plan of the photo of 20:28:47 with the test file: the dark frame differs, the rest frame for frame; GR1 and SR with the file as without.
