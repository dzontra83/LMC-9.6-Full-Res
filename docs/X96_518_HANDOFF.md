# Handoff: X300 Ultra line at X96_518 (29 Dec 2026, night)

Start here when you go on with the vivo X300 Ultra. How a 50 MP photo gets its brightness, outdoors at dusk and how to work on a build are in the [handoff of 515](X96_515_HANDOFF.md), sections 3, 4 and 8, and still hold.
More: [every release](RELEASES.md) · [switch files](OFF_FILES.md) · [building](BUILDING.md) · [OPPO](X9U_HANDOFF.md) · [X200 Ultra](X200U_HANDOFF.md)

## 1. State

| Line | Newest build | State |
|---|---|---|
| X300 Ultra | **[X96_518](../rebuild/X96_518/READMEX96_518.md)** | owner, 29 Dec 22:26: "All is good, push 518". No photos or log of it were looked at. No crash in the logs of 516 and 517 |
| its 200 MP mode | gone since [516](../rebuild/X96_516/READMEX96_516.md) | his decision, after a pair of photos: 2.3 to 3.3 x the grain of GR1 at the same size, nothing finer than 50 MP. [513](X96_513_HANDOFF.md) is history |
| Find X9 Ultra, X200 Ultra | X9U_029, V3.0 | as in the handoff of 515 |

APKs, unsigned, SHA-256: 518 `40d66e7f99e99a5ae6d60f330fc2ecdaa6d3d9642f034e36245c8cb7d78d22a2`, 517 `b63cf269eabe5c78a63cb09f11540f4af7123bd2a6ede4f5563bfb131980cbd5`, 516 `4736566ed69313551902e4b8713f2ee75c3189cfd662d65fbb750c41bbb96827`.

## 2. What 516 to 518 changed

| | Where | Off |
|---|---|---|
| 516: 200 MP and ER out | the patches 508 to 513 backwards (`patch516.back`); menu SR 1, GR3 2, GR1 3; an old 0 becomes GR1 (`X96Mode516`) | |
| 516: GR1 finds blurred frames in little light | `native/look516.h`, `left490` in `ae516.c`: the frames themselves are looked at where GCam's number for the detail is under 3 x the noise it was told | `x96_dimblur516_off.txt` |
| 517: SR and GR3 too | `native/look517.h`, also for packed frames | `x96_dimblur517_off.txt` |
| 517: GR1 with a lamp in the picture | `X96Room517`, `base` in `native/ae517.c`: the room at most 6 times over the white of the photo, never taken down by more than 1.7, in dark places 1.3 | `x96_lamproom517_off.txt` |
| 518: that also with faces in the picture; only a tap or a long press switches it off | `X96Room517.limit` | the same file |
| 518, a test, only with its file: GR3's dark frame 10 ms in place of 8, same light | `X96Short518`, called in `acquire.zsl186` | on: `x96_bento10ms518_on.txt` |

All three are built without apktool, JDK and unicorn: `tools/dex/pysmali.py` (smali and dex in Python, writes the parent byte for byte), `rebuild/X96_516/test/arm2c.py` (finished ARM code -> C, runs it here).

## 3. Seen on the phone

- SR, GR3 and GR1 save, changing between them in the menu works.
- Blurred frames: GR1 2 of 11, 2 of 14, 5 of 12, 7 of 15; GR3 5 of 19 and 1 of 16. The look takes 67 to 108 ms, packed frames 191 ms.
- The lamp limit did not run in 517: both GR1 photos had a face on the television, room to white 10.4 and 11.3 : 1 as before. In 518 it should run there (6.1 and 6.6 : 1). In a log: `X96_517 lamp in the picture: room planned .. times darker`.

## 4. Open

- **Lamp limit with faces:** people under lamps get darker too, by 1.7 at most, and part of what 500 did for faces on a television is taken back there. If that shows: a smaller limit with faces.
- **GR3, burnt patch on the wall under a lamp** (20:28:35 and 20:28:47). Not from 517: the same frames stay out as with 516. The dark frame (Bento) was not used there. One photo was HDR+ Enhanced, where it counts 0.28 against 1.00 of every other frame; in the other, normal one GCam's mask did not trust it. Possible, not proven: it is 8 ms long, less than one flicker of mains light (10 ms), so its light can be off by up to 23 % under lamps that flicker fully. To find out: three GR3 photos without and three with `x96_bento10ms518_on.txt`, normal mode. If it helps, make it the rule.
- **Reference frame and faces:** GCam looks for it among frames with a face if there are any. In the first photo after the app starts only the last four frames can have one, and the phone may be moving by then (GR3, 19:54:51: under half the detail of the first nine frames).
- 515 at sunset and dusk, 35 and 85 mm: still not seen.
- Everything else as in section 7 of the handoff of 515.

## 5. Rules, unchanged

One change per build, each with an off file. Never in here: APKs, keys, logs, photos, vendor files, settings files, code of others. The owner signs. Push only when he says so.
Leave alone: decision frame 418, AF temperature 404, GR1 / GR3, Bento, GPU priority, manual exposure 420, the daylight look, indoor light as it is, the way zoom is set up; anything there needs his yes.
