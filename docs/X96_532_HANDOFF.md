# Handoff: X300 Ultra line at X96_532 (1 Jan 2027, morning)

Start here when you go on with the vivo X300 Ultra. How a 50 MP photo gets its brightness, outdoors at dusk and how to work on a build are in the [handoff of 515](X96_515_HANDOFF.md), sections 3, 4 and 8, and still hold.
More: [every release](RELEASES.md) · [switch files](OFF_FILES.md) · [building](BUILDING.md) · [OPPO](X9U_HANDOFF.md) · [X200 Ultra](X200U_HANDOFF.md)

## 1. State

| Line | Newest build | State |
|---|---|---|
| X300 Ultra | **[X96_532](../rebuild/X96_532/READMEX96_532.md)** | on the owner's phone, three photos and a log of 1 Jan 09:11 looked at: does what it should, no crash |
| its 200 MP mode | gone since [516](../rebuild/X96_516/READMEX96_516.md) | his decision, [513](X96_513_HANDOFF.md) is history |
| Find X9 Ultra, X200 Ultra | X9U_029, V3.0 | as in the handoff of 515. Nothing of 519 to 532 is in them |

APKs, unsigned: the SHA-256 of each is the last line of `SHA256SUMS.txt` in its folder; 532 is `2cac7beb7b82e256b3367d9f888f571657134d63c9e0768ca4407a5b72f8ac39`.
**Do not use 524**: it closes the app at the shutter, its off file does not help.

## 2. What 519 to 532 changed

| | Where | Off |
|---|---|---|
| 519: haze of the lens off by day | `X96Haze519`, `libx96haze519.so`, last step on the finished picture | `x96_haze519_off.txt` |
| 519: light for people by day | `X96Face519`, in `acquire.zsl186` | `x96_dayface519_off.txt` |
| 520: 85 mm by day with the contrast of the 35 mm | `X96Tone520`, `libx96tone520.so`, in place of 154 | `x96_tone520_off.txt` |
| 521 to 523, 529: light over white is bent, not cut | `X96Light521`, `libx96light521.so` leads six calls inside GCam's finish through itself; newest text `X96_529/native/light529.h` | `x96_light521_off.txt`; dark places only `x96_dark522_off.txt` |
| 523: the last point of the tone curve | `X96Top523`, called in LMC's `RamPatcher.setToneCurve` (classes4) | `x96_top523_off.txt`, restart |
| 524, 525: exposure taught with his photos | `X96Learn524`, `libx96learn524.so`, a longer list of scenes in memory; since 526 under lamps only | `x96_learn524_off.txt`, restart |
| 525: last step of merge 1 for quad frames | `X96Res525`, `libx96res525.so` | `x96_res525_off.txt` |
| 526: near things lined up | `X96Near526`, `libx96near526.so`, after GCam's own alignment | `x96_near526_off.txt` |
| 526: 35 mm lens table without a tint | `X96Tint526` | `x96_tint526_off.txt` |
| 527: a room by day | `X96Day527`, asked in `X96Corner502.plan`: height of the sun from clock and time zone | `x96_day527_off.txt` |
| 528: rooms under lamps calmer | `X96Calm528` (`lamp` 0 to 100 is what the later builds ask), `native/ae528.c`, `native/fin528.c` | `x96_calm528_off.txt` |
| 529: the light changed during the burst | `X96Base529`, in `X96Dark483.release` | `x96_burnt529_off.txt` |
| 530, 531: bright hair from a frame with half the light | `X96Bright530.base`, `.half`, `.keep`; `native/ae530.c` plans the photo as on the regular frame | `x96_bright530_off.txt` |
| 532: bright highlights not lifted under lamps | `X96Bright530.stretch`, asked in `X96Soft496.y` | `x96_lift532_off.txt` |

## 3. What was learned

- **Burnt lamps and sun** came from GCam's finish, which cuts red, green and blue at white one by one, and from the settings' tone curve, whose last point never arrived. Not from the merge.
- **GCam plans the exposure by examples** (28847 scenes), not with a network. So it can be taught with more examples.
- **The white beard under lamps** (528 to 532), in the order found: glitter taken for a lamp; a television that changed the light during the burst; and the larger part, our own lift of the finished picture.
- **A step can fail on the phone without a trace in the picture.** 530 called a private method of another class. Android looks at that only when the line runs, and our own `try` hid it. Since then `tools/dex/accck.py` stops the build, and the phone model throws the same error. Look in every log for `photo as in`.

## 4. Open

- **532:** other rooms under lamps (too dull without the lift?), a darker photo that keeps it.
- **527:** rooms by day, living room and kitchen.
- **528:** the gnome in GR3, the living room with the 35 mm in GR1, a photo with a lamp in the picture.
- **Hair and threads are harder than Ray's:** more grain in the brightest hair, small pink and grey specks in it. They are there before the lift, with both reference frames.
- **The red hat changes its hue from photo to photo** (14 and 8 degrees; Ray 17): the phone gives another colour matrix. Seen right after the start of the app. Not looked into.
- **Merge, full places of brighter frames:** GCam's Sabre has `green_clipping_point` for them and sets it to infinity. Light just over the regular white comes out 1 to 2.6 % too low on the desk. A fade between 72 and 88 % of a brighter frame's white, in our merge text, takes that to 0.3 %. Small; not built.
- **A start that closes the app now and then**, older than these builds: cause not found.
- From 518: the lamp limit with faces; GR3's burnt patch under a lamp and `x96_bento10ms518_on.txt`; 515 at sunset and dusk.
- 14 and 200 mm still have both shadow boosts that made the 85 mm flat (520).

## 5. Rules, unchanged

One change per build, each with an off file. Never in here: APKs, keys, logs, photos, vendor files, settings files, code of others. The owner signs. Push only when he says so.
Leave alone: decision frame 418, AF temperature 404, GR1 / GR3, Bento, GPU priority, manual exposure 420, the daylight look, indoor light as it is, the way zoom is set up; anything there needs his yes.
