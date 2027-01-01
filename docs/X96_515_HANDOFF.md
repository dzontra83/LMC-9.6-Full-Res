# Handoff: X300 Ultra line at X96_515 (29 Dec 2026, evening)

**Newer: [handoff of X96_532](X96_532_HANDOFF.md).** The 200 MP mode and its next builds in section 6 are dropped.

This one covers the state of all lines, how a 50 MP photo gets its brightness, the new sense for outdoors at dusk, what to test, and what is next.
More: [every release](RELEASES.md) · [switch files](OFF_FILES.md) · [building](BUILDING.md) · [200 MP mode](X96_513_HANDOFF.md) · [OPPO](X9U_HANDOFF.md) · [X200 Ultra](X200U_HANDOFF.md) · basics of the line: [451](X96_451_HANDOFF.md), [DCG](X96_DCG_FINDINGS.md)

## 1. State

| Line | Newest build | State |
|---|---|---|
| X300 Ultra | **[X96_515](../rebuild/X96_515/READMEX96_515.md)** | sent 29 Dec, about 17:45. Checked here, **not seen on the phone yet**. Next evening light: see section 5 |
| its 200 MP mode | in 515 as in [X96_513](X96_513_HANDOFF.md) | runs without a fault, pictures not good yet: two faults of our own sorting are found, not repaired |
| Find X9 Ultra | [X9U_029](../rebuild/X9U_029/READMEX9U_029.md) | sent 28 Dec; 028 (UHDR with a LUT) and 029 (dark places) wait for the tester |
| X200 Ultra | [V3.0](../rebuild/X200U_V3_0/README_X200U_V3_0.md) | sent 27 Dec, never run on a phone |

APK of 515, unsigned: SHA-256 `9d7621251579907fcf29857cc3ea95501bfc52fb66452ed9e85055fbc7da26b8`.

## 2. The evening of 29 Dec, in order

| Time | The owner | What it was | Build |
|---|---|---|---|
| 16:11 | 35 mm, GR1, HDR+ Enhanced, a pine in front of an evening sky: "DR not good, I saw the tree better, to dim here" | the brighter shadows of 503 go by the amount of light alone and are off at dusk; GCam plans the ground darker there | 514 |
| 16:17 | two 85 mm photos, a tree before a lit shop, ten minutes after sunset | the same | 514 |
| 16:43 | two sunsets taken with 514: "Scene recognition is not good I think, this two scenes were recognized as indoor with lamps, I'm almost sure" | right: 514 knew dusk only by the cool colour of its light, and a sunset is as warm as a room by day. Our EV offsets for rooms ran too | **515** |

## 3. How bright a 50 MP photo gets

At the press GCam plans on a viewfinder frame: *white* (short, for the highlights) and *ground* (long, for the rest), both in ms at gain 1. The frames get the light of the white. When they are in, GCam measures once more on the reference frame, then its local tone mapping lifts the ground from white to ground.
Its report is in every photo: `python3 tools/gcam_shotlog/gcam_shotlog.py PHOTO.jpg --out DIR`, lines "AE results", "long AE", "exposure_compensation".

Our steps in it, light in ns x ISO of the viewfinder **as the 35 mm sees it** (85 and 200 mm: divide by 2.4, 14 mm: by 1.6):

| Step | Where in the code | When | What |
|---|---|---|---|
| EV offset | `acquire.apply(AeShotParams, EV)`, `ev230`, `evt231`, `tev469`, `dark468`, `X96Tele477.ev`; since 515 through `X96Corner502.ev` | 35 mm normal: 0 by day, -0.3 from 2.5e9, down to -1.3 in very dark rooms; in HDR+ Enhanced -0.3 always (381). 85 mm: -0.1 by day in the normal mode, -0.3 in rooms, -0.7 in very little light. 14 mm: 0 outside, -0.25 in rooms by day, -0.5 under lamps | darkens. Outdoors at dusk: none, only the 35 mm keeps its -0.3 in HDR+ Enhanced |
| Ground brighter | `X96Corner502.plan` (GCam's own `long_ae_brightness_bias`) | by day up to 8e8: 20 of 255. Outdoors at dusk: 30, on the 35 mm in HDR+ Enhanced 35 | lifts the ground only |
| Dark frames | `X96Dark483` | lamps in dim places; outdoors by day with a burnt sky (505) | the reference frame gets 1/2 to 1/8 of the light |
| Plan holds | `X96Dark483.ask` (with dark frames), `X96Tap500` (tap, faces; since 515 dusk) | see there | the ground is not taken for less than planned. Native part: `X96Cfa187.d(0x486, i, ..)`, i = 2 wanted ground, 0 and 1 light of the frames it is for, 28 at most so many times the white |
| Highlights | `X96Soft496`, `X96Glow497` | finished picture | soft end, warm lamps |

What the two sunsets lost before 515: the 85 mm had a ground of 2826 ms in the plan and 918 after the second look, because the sky was burnt in the frames; on the 35 mm white and ground were nearly the same (28 and 34 ms), so there was no tone mapping at all and the ground stayed black.

## 4. Outdoors at dusk: how it is told

**By the distance in focus, and that the light is no lamp's.** Looked at one by one: 127 photos of 23 to 27 Dec (`rebuild/X96_515/test/scenes515.txt`: time, light, camera red / blue, lens, in or out, dioptres) and 17 of 29 Dec.

| | Photos | Camera red / blue | In focus at |
|---|---|---|---|
| rooms by day | 31 | 0.86 to 1.42 | 0.22 dioptres and more: 4.5 m and nearer (one 14 mm photo at a window: far) |
| outside by day | 21 | 1.26 to 1.66 | 0.097 and less: over 10 m |
| outside on 29 Dec, 15:42 to 16:29 | 17 | 0.93 to 1.54, where known | 0.107 and less: over 9 m |
| lamps, night | 75 | 0.39 to 0.84 | anything, 14 mm mostly far |

`X96Corner502.dusk`: (0.18 - dioptres) / 0.055 times (red / blue - 0.75) / 0.15, both held between 0 and 1. So: in full from 8 m on and from a colour of 0.90 on. Or, for something near outside, light as cool as no room had (the rule of 514).
Then by the amount of light: in steps from 8e8 to 1.5e9, in full to 1e11, nothing from 4e11 on.

- `X96Sky505.seen` takes focus and colour from the viewfinder's data about five times a second. Only a focus that was found counts (state 2 or 4); while the lens searches, the last one of the **same lens** for 5 s. Nothing known: as 513.
- **Not on the 14 mm:** it was focused far away in 9 of 15 rooms, and at a window it sees the colour of outside. Outdoors at dusk it stays as dark as before. Open.
- Lessons: the colour alone was right for three photos and wrong for the next two; take several kinds of light before a threshold is set. The amount of light says nothing here: a sunset and a living room have the same.

## 5. What to test, and how to read it

The same view at sunset with the 35 and the 85 mm, GR1, normal and HDR+ Enhanced; a street with lamps later in the evening; one room with lamps; one room by day. Then the photos and `x96.txt`.

| Line in the log | Means |
|---|---|
| `X96_515 outdoors at dusk (2.39e+10 ns x ISO, red / blue 1.32, focus 9.3 m): ground planned 30.0 of 255 brighter, EV offset as by day to 100 %` | recognised, how surely |
| `X96_515 a room, lamps or night (.., focus 2.1 m): as before` | not taken for dusk |
| `X96_515 dusk: the ground not under .. ms, as planned on the viewfinder` | at the press: the plan holds |
| `X96_500 GCam wanted the room at .., it got ..` | it had to |

The light in these lines is the lens' own, not yet divided. They come when something changes, or every 2 s.

Worked out here, not seen yet: ground + 1.9 stops on the 85 mm sunset, + 1.0 to 1.7 on the 35 mm one, sky the same.

| If | Then |
|---|---|
| still too dark | `X96Corner502.plan`: 10 and 15 are what comes on top of the 20 of the day |
| looks flat, like HDR | `X96Tap500.MOST`: 10 times the white at most, take 7 |
| a room is taken for dusk | look at the focus in the log first; 0.18 dioptres is the limit |
| dusk is taken for a room | red / blue under 0.90 (many lamps in the picture) or in focus nearer than 8 m |

Off: `x96_dusk514_off.txt` in Download.

## 6. Next builds

One change per build, each with an off file, nothing without the owner's yes where it says so.

| | What | Why |
|---|---|---|
| **516** | 200 MP: repair the sorting (`ADD` 64 -> 8 in `cell513.c`; red and blue near full lenses keep what their own lens measured) | green and pink lines on coloured walls, jagged edges at blown windows. Cause found, first half tested: [513, section 4 and 5](X96_513_HANDOFF.md). Offered twice, his yes is open |
| 517 | 200 MP: tell GCam the noise as it is, so that it uses all three frames | it used the later ones to .39 to .66 |
| after the test of 515 | the 14 mm at dusk | needs another sign than focus, perhaps the bright sky in the upper part of the viewfinder |
| | dark frames also for tele photos in HDR+ Enhanced for which GCam plans only one kind of frame | found on 29 Dec: that way (`X96_157 BRACKET fallback reason=single_below_min`) never asks `X96Dark483.plan`, so lamps get none |
| his choice | how far to go with 200 MP | one lens sits on four pixels, so 3 frames can hardly beat 16 in GR1. The pair of photos to decide it is still missing |
| | dusk (514, 515) for the OPPO and the X200 Ultra | after his word on 515; their light values and colours have to be measured first |

## 7. Open points

- 505, 506, 507 (sky behind branches, UHDR with a LUT, detail): in daily use, the owner's word on each is open.
- An X300 Ultra tester's 85 mm night photos (HDR+ Enhanced, areas of grain, 27 Dec): unexplained, needs his log, settings and build.
- 14 mm: purple lower corners on the tester's phone, two more daylight photos needed; red too low at night; the lens correction may take a zoomed 4096 wide photo for the whole field.
- 498's restart rule when a camera hangs.
- GR1: a faint comb of two pixels on steep edges.
- LMC reads points 2 to 5 of the per-lens tone curve nowhere (LMC's own bug). The curve in the owner's settings is under GCam's own in the shadows: a tree at 14 of 255 would be at 17.
- Watermark with frame: LUT photos come without UHDR.
- Not built because the owner has not said yes: DCG darker indoors, ER out for good, longer shutter on the OPPO's ultrawide.

## 8. How to work on it

- **A build:** `java/build.sh` (Java -> smali), `buildNNN.py PARENT.apk OUT.apk apktool.jar` (checks the parent's hashes, same file every time), `verifyNNN.py` (whole photos through the finished code on a made-up phone, `rebuild/X96_467/smalivm.py`), `test/nativeNNN.py` (finished ARM code, GCam's own library in an emulator), then the checkers in `tools/dex`: no new notes against the parent.
- 515 on that phone: `python3 rebuild/X96_515/verify515.py SMALI5_513 SMALI5_514 SMALI5_515 GCAM_SMALI...`, 57 checks. GCam's exposure step with numbers of your own: `rebuild/X96_505/test/native505.py`, function `run(short, long, EV, least, most)`.
- **Traps:** the made-up phone does not know `String.charAt` (gives 0). A picture made from raw numbers for measuring has faults of its own; run a perfect one through the same way first. A preview made from a finished photo shows the strength, not GCam's tone mapping.
- **Never in here:** APKs, keys, logs, photos, vendor files, settings files, code of others. The owner signs. Push only when he says so.
- **Leave alone:** decision frame 418, AF temperature 404, GR1 / GR3, Bento, GPU priority, manual exposure 420, the daylight look, indoor light as it is, the way zoom is set up. New switches are files in Download, never menu items.

## 9. What 514 and 515 changed

`classes5.dex` only.

| Class | 514 | 515 |
|---|---|---|
| `X96Corner502` | `plan`: 20 also at dusk; `dusk` (colour) | `plan`, `dusk` (focus and colour), `ev`, `byDay`, `deep`; `late` = how sure, for the others |
| `X96Sky505` | `fresh` (colour, 3 s) | `seen` also takes the focus, `focus` |
| `X96Tap500` | | `frames`: the planned ground holds at dusk, at most 10 x the white |
| `acquire` | start line | `apply`: our EV offset goes through `X96Corner502.ev`; start line |
