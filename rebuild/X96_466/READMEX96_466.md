# X96_466 - photo info of DCG shots shows the real ISO

Parent: X96_465. Changed: classes5.dex (`exif162`, version text). XML: `Test_10_for_462.xml` (no change).

## Why
In DCG mode the vivo driver reports (and expects) an ISO that is 8 times too high on the 35, 14 and 85 mm (docs/X96_DCG_FINDINGS.md). The exposure code already
divides by 8, but GCam still copied the driver's number into the photo: 35 mm, 23 Dec 21:49, same scene: DCG "ISO 10133" at 40 ms, 50 MP ISO 685 at 66.7 ms.
10133 / 8 = 1267, and then both photos have the same light: exposure time x ISO differs by 1.1. Same check on his other DCG / 50 MP pairs: 0.9 (14 mm), 1.3 (85 mm).

## What
`exif162`, after its `X96_162 JPEG_EXIF` log line (which keeps the driver's number) and before `exif163`: ISO tag = (ISO + 4) / 8, at least 1, only if
- the reference frame has a black level over 512 (14-bit DCG frame; 50 MP and normal 12 MP frames have 64),
- the lens is the 35, 14 or 85 mm (the 200 mm has a single gain: x1, stays as it is),
- no manual ISO is set (then the photo keeps the number chosen on the slider).
Log: `X96_466 DCG photo info: ISO 10133 / 8 = 1267`. Only the number in the photo changes: no change to exposure, frames, merge, noise or brightness.
GCam limits the ISO tag to 65000 before this step, so a DCG photo in near darkness shows at most 8125 (1 of his 82 logged photos).

Off: `x96_dcgiso466_off.txt`.

## Checks (host only)
verify466.py interprets the built method: his 35 / 14 / 85 mm DCG photos, 200 mm, front, 50 MP and normal 12 MP on every lens, missing metadata / ISO, manual ISO,
off file; every case without DCG equals the parent. Reproducible, only classes5.dex differs, tyck / outsck / dexlayck / refck same as the parent.
Not tested on the phone.
