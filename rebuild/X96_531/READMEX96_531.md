# X96_531: the step of 530 for bright hair runs

Parent **X96_530**. His log and five photos of 1 Jan 2027 08:27 to 08:28.
classes5: `X96Base529.light` is no longer private, `X96Bright530.half` has two other numbers, the start line. Nothing else. Off file as in 530: `x96_bright530_off.txt`.

## What was wrong
At every photo with 530:
```
X96_530 photo as in 529: java.lang.IllegalAccessError: Method 'double X96Base529.light(double[])' is inaccessible to class 'X96Bright530'
```
`X96Bright530.half` called a private method of `X96Base529`. Android looks at access rights when the line runs, not when the class is loaded. The step's own try caught it, so the photos were those of 529, with only the first part of 530 (the highlights).
Neither the checkers nor the phone model knew access rights. Now:
- `tools/dex/accck.py` is new: private, package and protected members, static or not, private with invoke-virtual. It finds exactly these two calls in 530, none in 528, 529, 531 and none in GCam's own 78 000 methods. `build531.py` stops at any.
- The phone model throws the same error. With it the classes of 530 do in his five bursts what the log says.

## Also changed
The frame with half the light may have up to 0.01 % over its white, a third of what the regular one has at most (530: 0.003 %). A few sparks of the hat burn in any frame; in his bursts it was 0.001 to 0.002 %, too near to the old limit.

## The first part of 530, which did run
| Top of the beard | over 235 of 255 | brightest 1 % |
|---|---|---|
| 529, 07:54 | 18 % | 253 245 238 |
| 530, off file, 08:28:48 | 14 % | 249 238 222 |
| 530, four photos, TV on and off | 6 to 10 % | 240 231 216 to 249 239 222 |
| Ray | 3 % | 242 230 214 |

## Build and checks
```sh
python3 build531.py XENIUS_X96_530_UNSIGNED.apk XENIUS_X96_531_UNSIGNED.apk              # no JDK, no apktool
python3 verify531.py SMALI5_529 SMALI5_530 SMALI5_531 SMALI2 SMALI4 GCAM_SMALI...        # the phone model, 4 minutes
```
- All checks of 530 again. His five bursts: 530 takes a regular frame after an error, 531 the frame with half the light, planned as bright as on the regular one. The native part is that of 530.
- Built twice, the same file. outsck, dexlayck, refck, accck 0; tyck the three old notes.

Not checked: a real phone.
