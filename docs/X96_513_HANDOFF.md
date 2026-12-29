# Handoff: X300 Ultra line at X96_513, 200 MP mode (29 Dec 2026, evening)

> **The newest handoff of the line is [X96_515](X96_515_HANDOFF.md)** (state, exposure, outdoors at dusk, next builds). This one is the place for everything about the **200 MP mode**, which 514 and 515 left as it is; its plan below has the new build numbers.

Older: [451](X96_451_HANDOFF.md) (basics of the line), [DCG](X96_DCG_FINDINGS.md). OPPO: [X9U](X9U_HANDOFF.md). X200 Ultra: [X200U](X200U_HANDOFF.md).

## 1. Where things stood with 513

| Line | Newest build | State |
|---|---|---|
| X300 Ultra, everything but 200 MP | **X96_507** is the last build that changed it | fine on the owner's phone; 505 / 506 / 507 still wait for a test of clouds, detail and UHDR with his words |
| X300 Ultra, 200 MP (tile "200MP", the old ER slot; 35 and 85 mm) | **X96_513** | runs from press to file without a fault, **but the owner finds the pictures bad**. Section 4 says why, section 5 what to do |
| Find X9 Ultra | X9U_029 | sent, waits for DB's test of 028 (UHDR with LUT) and 029 (dark places) |
| X200 Ultra | X200U_V3_0 | sent, never run on a phone |
| Test app | PROBE200 version 6 | done its job; sensor questions belong there, not in GCam |

513 contains everything of 496 to 512, so it is the one to go on from. In every mode but 200MP it is 507, checked call for call.

## 2. How a 200 MP photo is taken (513)

1. Session: viewfinder + 12 MP RAW + 200 MP RAW16 (16320 x 12256 on the 35 mm, 16320 x 12288 on the 85 mm, usage 0x1000000) + a small YUV stream. **Without the YUV stream nothing comes.** Key 40 = 1 before the camera is opened, none of vivo's 200 MP keys, no decision frame.
2. Stills: template 2, exposure and focus by hand from the viewfinder, OIS on, only `vivo.control.forceSensorMode` = int[]{0}.
3. The sensor gives cells of 4 x 4 pixels of one colour (R G / G B), 10 bits, black 64, white 1023. First frame 0.45 to 0.68 s after the press, the next 0.29 s, the third 0.14 s later.
4. `libx96cell513.so` puts each frame in order (0.3 to 0.6 s each), then GCam gets it with its real size and merges with merge 3.
5. Finished picture: shadow curve (not in HDR+ Enhanced) and the detail step of 511. None of the 50 MP finishing steps, no LUT, no watermark.

**Rules of vivo's camera service (learned the hard way):**
- 3 stills at once at most. 5 at once, or 3 + 3 right behind each other: it falls over, forgets key 40, cameras 3 and 5 are gone for 2.5 s.
- Between two bursts the viewfinder has to run until its first picture (about 0.3 s). Then 6 frames in 2.2 to 2.5 s are possible (not built in).
- RAW stream alone, RAW10, Android's pixel mode, or vivo's 200 MP keys: no cells, or no frame at all. With vivo's keys vivo puts the colours in order itself (508 to 512) and smooths a lot, and the first 35 mm frame takes 3 to 5 s.
- vivo's 50 MP keys left out on the 85 mm: crash.

**Memory:** one frame is 400 MB. 35 mm needs {2200, 2700, 4200, 5000} MB free for 2 / 3 / 4 / 5 frames, 85 mm {2200, 2700, 4000, 4400, 4800}; raw is held to 3. Below: fewer frames, or 50 MP.

**The sensor:** on both 200 MP sensors **one lens sits on 2 x 2 pixels**. Seen in blurred places: neighbours behind one lens show the scene up to 20 pixels apart. So the finest true detail is that of 50 million lenses, and the sum of the four is the same measurement as one pixel of the 50 MP quad stream GR1 already uses.

## 3. Off files for this mode (empty file in Download, then start the app again)

| File | Then |
|---|---|
| `x96_200raw513_off.txt` | vivo puts the frames in order, as in 512 |
| `x96_200detail511_off.txt` | no detail step |
| `x96_200shutter511_off.txt` | no longer shutter in dim light |
| `x96_200frames511_off.txt` | 3 frames at most, also with vivo's frames |
| `x96_200light510_off.txt` | no extra light |
| `x96_200merge0_on.txt` | GCam's plain merge 0 |
| `x96_200mp508_off.txt` | the slot is the old 50 MP ER again |

## 4. X96_513 on the phone (29 Dec, 15:42 to 15:44, four photos, all HDR+ Enhanced)

| | 35 mm, tower in evening sun | 85 mm, grey block | 85 mm, tree and sky | 35 mm, tree and cars |
|---|---|---|---|---|
| Frame | 6.0 ms, ISO 50 | 20 ms, ISO 230 | 20 ms, ISO 136 | 8 ms, ISO 59 |
| Frames in after | 2.15 s (3) | 1.56 s (2, memory) | 1.82 s (3) | 2.05 s (3) |
| Saved after | 16.2 s | 12.1 s | 15.2 s | 14.3 s |
| What GCam used of each frame | 1.00 / .66 / .62 | 1.00 / .39 | 1.00 / .39 / .43 | 1.00 / .89 / .88 |
| Noise, parts of what the camera says | .44 | .19 | .18 | .67 |

Nothing crashed, no fallback was used, the light fits the viewfinder as before (.73 and .69 on the 35 mm, .94 and 1.05 on the 85 mm). Owner: "Works, but pictures are bad."

**What is wrong, looked at pixel by pixel:**

1. **Green and pink lines** where thin dark lines cross a sunlit yellow wall (85 mm). *Our fault, cause found.* `cell513.c` adds 64 steps to the light before it takes the logarithm (`ADD`), so in a colour with little blue the ratio blue to green is not kept, and by how much depends on where the line falls on the sensor's cells. Simulated: blue / green .77 to 1.02 on lines 2.7 px and wider (1.00 is right); with `ADD` 8: .97 to 1.01. Grey walls are right with both. Lines of 1 to 2 px keep about 7 % of tint with either value (and with any colour): finer than the lenses can tell. Quality otherwise the same, also with a quarter of the light. `research/x300u_200mp/lines.py`.
2. **Yellow rim and a jagged jump to white, with dots,** around blown windows (85 mm). *Our fault, cause found.* Across such an edge blue should climb 561, 698, 848, 959; ours gives 603, 692, 781 and jumps to 959. Red and blue come only from their smooth difference to green, which is full there; and the rule "more than nine tenths and a full lens near by -> full" makes the jump. Taking the rule nearer to full (.985) removes the jump (690, 781, 874, 930, 959) but leaves green a little under full at the edge, so it is not enough alone. `research/x300u_200mp/blown.py`.
3. **Soft and grainy at 100 %.** Two or three frames, and in three of the four photos GCam used the later ones to only .39 to .66 (hand movement, and it is told a noise that is too low for our frames, whose noise is alike over 2 pixels and more): worth 1.4 to 2.3 frames instead of 2 or 3. Beside that, 200 million pixels are made from 50 million lenses, so at 100 % it can only look soft.
4. **Dark shadows.** 10 to 35 % of the picture is under 30 of 255. All four were HDR+ Enhanced, where the 200 MP shadow curve does not run.
5. Not the cause: no grid from the cells left, no dark columns, focus and light as planned. The detail step (100 % strength) makes 3 more visible, it does not make it.

**What 200 MP can bring at all** (`research/x300u_200mp/burst.py`, known scenes, moving hand, our sensor's cells; decibels, more is better):

| Frames | each frame put in order alone, then averaged (200 MP mode) | every real value put to its true place (what GR1's merge does) |
|---|---|---|
| 3 | 44.3 | 42.9 |
| 6 | 44.9 | 44.5 |
| 16 | 45.5 | **47.6** |

So 3 frames in the 200 MP mode end about 3 dB behind 16 frames in GR1 (a second set of scenes: 42.2 against 45.5). It is a simulation: no pair of photos of one scene in GR1 and 200MP exists yet.

## 5. Plan

In this order, one thing per build, each with an off file, nothing in other modes touched.

| Step | What | How it is checked here | Asks of the owner |
|---|---|---|---|
| **0. The pair** | nothing to build: one scene in daylight, phone held still, GR1, 200MP, 200MP with `x96_200raw513_off.txt`; normal mode, not HDR+ Enhanced; 35 and 85 mm | compare at the same size | 6 photos + `x96.txt` |
| **1. X96_516: repair the sorting** | `ADD` 64 -> 8; near full lenses red and blue keep what their own lens measured, no jump | `lines.py`, `blown.py`, `native513.py`, his cells from the test app | a wall with lines in the sun, a blown window |
| **2. X96_517: use all three frames** | tell GCam the noise as it is over 8 pixels, not between neighbours (35 mm .8 to 1.4, 85 mm .25 to .3 of what the camera says); look at the factors in the log, they should go to .8 and more without ghosts | the log lines of the four photos replayed | same scene again |
| **3. Shadows in HDR+ Enhanced** | the shadow curve of the 200 MP mode there too, at half strength first | on the four photos | his yes: it changes the look |
| **4. Decide with the pair of step 0** | GR1 better at the same size: leave the mode as it is, as a quick large file, and put the work into GR1. 200 MP better: 6 frames (3, viewfinder, 3) | | his choice |

**Where the detail really is: GR1.** It already puts every real value of 15 to 20 frames to its place. Ideas worth measuring there, none built: narrower kernel of the Sabre merge where many frames agree (`burst.py`: the kernel .6 at 16 frames), and the test of the kernel per lens.
A 50 MP photo made from raw 200 MP frames was considered and is **not** worth a build: per frame it is what GR1 gets, 12 bits instead of 10, but 3 frames instead of 16.

## 6. Open points of the line
- An X300 Ultra tester's 85 mm night photos (HDR+ Enhanced, areas of grain, 27 Dec): unexplained, needs his log, XML and build.
- 14 mm: purple lower corners on the tester's phone; two more daylight photos needed. Red too low at night.
- 498's restart rule when a camera hangs.
- 14 mm correction may take a zoomed 4096 wide photo for the whole field.
- GR1: a faint comb of two pixels on steep edges.
- LMC reads points 2 to 5 of the per-lens tone curve nowhere (LMC's own bug, checked in its code).
- Watermark with frame: LUT photos come without UHDR.
- Not built because the owner did not say yes: DCG darker indoors, ER out for good, longer shutter on the OPPO's ultrawide.

## 7. How to work on it
- Main code: `rebuild/X96_513/java/src/X96Big508.java` (everything of the mode), `X96Cell513.java` + `native/cell513.c` (order), `X96Big511.java` in `rebuild/X96_511` (detail). `X96_507/READMEX96_507.md` lists the finishing steps in their order.
- Every build: `java/build.sh` makes the smali, `buildNNN.py PARENT.apk OUT.apk apktool.jar` patches the exact parent (hashes checked) and gives the same file each time; `verifyNNN.py` runs whole photos on a made-up phone with `X96_467/smalivm.py`; `test/nativeNNN.py` runs the finished ARM library; `java/test/runNNN.sh` the pictures; then `tools/dex` (`tyck`, `outsck`, `dexlayck`, `refck`): no new notes against the parent.
- Questions about vivo's camera: `rebuild/PROBE200`, a small app of its own.
- Never in here: APKs, keys, logs, photos, vendor files, XMLs, code of others. The owner signs. Push only when he says so.
- Leave alone: decision frame 418, AF temperature 404, GR1 / GR3, Bento, GPU priority, manual exposure 420, the daylight look, the way zoom is set up. New off switches are files in Download, never menu items.
