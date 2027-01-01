# X96_532: no lift of bright highlights under lamps

Parent **X96_531**. Owner, 1 Jan 2027 08:44: photos with the TV off; 09:03, asked whether the highlight lift may go off in rooms under lamps: "Yes".
classes5: `X96Bright530.stretch` and the start line. Nothing else; no native part.

Off (file in Download): `x96_lift532_off.txt`, the lift as in 531. `x96_bright530_off.txt` still gives 529.

## What was found
The step of 530 for bright hair ran in 531: 0.013 % over white, laid on a frame with half the light, the wall as bright as with the off file (124 106 74 against 124 105 74). The beard hardly got better. The reason is our own lift of the finished picture (122, 496): it goes by the brightest 0.1 % of the whole photo (204), but the beard lies above that. 530 let 204 go to 216, and the beard from 225 to 240 and into the soft end.

His photo with the lift taken off again on the desk:

| TV off | flat | over 235 of 255 | brightest 1 % | white table |
|---|---|---|---|---|
| 531, off file of 530 | 0.80 % | 15 % | 250 234 212 | 222 207 177 |
| 531 | 0.73 % | 11 % | 252 236 211 | 218 201 171 |
| 531 without the lift | 0.06 % | 4 % | 239 224 201 | 208 192 164 |
| Ray | 0.03 % | 2.5 % | 242 230 214 | 209 210 192 |

## The rule now
Under lamps (`X96Calm528.lamp` 100) the lift ends at 200 instead of 215:
- brightest 0.1 % at 200 or more: nothing is lifted;
- darker photos: as before, up to 200 at most. His two photos with a bright TV (179, 180) stay as they are. Without the lift their white table would be 188, with it 197; Ray has 205.
- weak lamp light: in between. By day, or with a file in the way: as before.

```
X96_532 a room under lamps: highlights (brightest 0.1 % at 204 of 255) are not lifted (off: x96_lift532_off.txt)
```

## Seen on the way, not changed
- The merge (GCam's Sabre) has a number for the level at which green is full, `green_clipping_point`; GCam sets it to infinity. With a darker reference frame the full places of the regular frames are only thrown out because they differ. On the desk light just over the regular white comes out 1 to 2.6 % too low for that. Letting a brighter frame fade out between 72 and 88 % of its white takes the error to 0.3 %. Hardly to be seen in a photo, so it is not in here.
- The darker reference frame halves what is flat (0.14 > 0.06 %) and costs a little grain in the brightest hair (2.4 > 2.8).
- Small pink and grey specks in the brightest hair come from before the lift. They are there with both reference frames.

## Build and checks
```sh
python3 build532.py XENIUS_X96_531_UNSIGNED.apk XENIUS_X96_532_UNSIGNED.apk              # no JDK, no apktool
python3 verify532.py SMALI5_531 SMALI5_532 SMALI2 SMALI4 GCAM_SMALI...                   # the phone model, half a minute
```
- Every level with six strengths of lamp light, both off files: as the rule in Python says. The whole step with the levels of his photos of 1 Jan. An error inside: as in 529, with a line in the log.
- Built twice, the same file. outsck, dexlayck, refck, accck 0; tyck the three old notes.

## On the phone, 1 Jan 09:11 to 09:12, TV off

| | over 235 of 255 | brightest 1 % | white table |
|---|---|---|---|
| 532, two photos | 4.5 and 4.3 % | 239 224 200 | 209 194 161 |
| 532 with `x96_lift532_off.txt` | 10 % | 250 236 211 | 216 203 171 |
| Ray | 2.5 % | 242 230 214 | 209 210 192 |

The wall is the same in all three (124 106 74). No crash. Tiny flat spots in the hair stay, 0.09 and 0.17 % against 0.14 % with the file: they do not come from the lift.
Not seen yet: other rooms under lamps, a darker photo that keeps its lift.
