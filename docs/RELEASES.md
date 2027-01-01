# All releases, newest first

The homepage shows only the newest ones. Every number leads to the notes of that build: what was wrong, what changed, how it was checked. APKs are not stored here; how to make one: [BUILDING](BUILDING.md). All off files: [OFF_FILES](OFF_FILES.md).
Dates are 2026; 1 Jan is 2027. For X96_458 to 491 it is the day of the push, not of the build.

- [vivo X300 Ultra (X96)](#vivo-x300-ultra-x96)
- [OPPO Find X9 Ultra (X9U)](#oppo-find-x9-ultra-x9u)
- [vivo X200 Ultra (X200U)](#vivo-x200-ultra-x200u)

## vivo X300 Ultra (X96)

Each build holds everything of the ones below it.

| Release | Date | What is new | State |
|---|---|---|---|
| [534](../rebuild/X96_534/READMEX96_534.md) | 1 Jan | **sliders for exposure and white balance too**, seven in all; the card stays open when the lens changes, and the crash of 533 there is gone | **current**. The crash fix is checked on the desk, not seen on the phone yet |
| [533](../rebuild/X96_533/READMEX96_533.md) | 1 Jan | **live sliders**: a button in the viewfinder opens contrast, shadows, saturation, vibrance and tint, live in the viewfinder and the same in the photo (`x96_look533_off.txt`). After Ray by Jacob. New tool `tools/dex/java2smali.py`: class files to smali without D8 | on the phone 1 Jan: the sliders work. **Replaced**: closes the app when the lens changes with the card open |
| [532](../rebuild/X96_532/READMEX96_532.md) | 1 Jan | **Rooms under lamps: bright highlights are not lifted** any more by our own last step; it had pushed a white beard to white. Darker photos keep their lift (`x96_lift532_off.txt`) | on the phone 1 Jan: the beard keeps its hairs, no crash. Other rooms under lamps not seen yet |
| [531](../rebuild/X96_531/READMEX96_531.md) | 1 Jan | the darker reference frame of 530 runs now. New checker for access rights, `tools/dex/accck.py` | on the phone 1 Jan, runs; does little by itself |
| [530](../rebuild/X96_530/READMEX96_530.md) | 1 Jan | rooms under lamps: highlights are lifted less; bright hair from a frame with half the light, planned as bright as before (`x96_bright530_off.txt`) | replaced: the part with the darker frame failed at every photo (photo as in 529) |
| [529](../rebuild/X96_529/READMEX96_529.md) | 1 Jan | GR1: when the light changes during the burst (a TV), whites are counted with the light the reference frame really has; softer edges for things only a little over white (`x96_burnt529_off.txt`) | on the phone 1 Jan: no hard edges any more |
| [528](../rebuild/X96_528/READMEX96_528.md) | 1 Jan | **rooms under lamps look calmer**: glitter and bright hair are not taken for a lamp, light and dark less evened out, no extra sharpening on the 85 mm (`x96_calm528_off.txt`) | on the phone 1 Jan |
| [527](../rebuild/X96_527/READMEX96_527.md) | 31 Dec | a room by day is not taken for outdoors at dusk: the height of the sun is asked too, from clock and time zone (`x96_day527_off.txt`) | on the phone; rooms by day not seen yet |
| [526](../rebuild/X96_526/READMEX96_526.md) | 31 Dec | GR1: near things are lined up too, no blotches on them (`x96_near526_off.txt`). 35 mm: no green corners, no pink middle (`x96_tint526_off.txt`). What the lamp photos taught counts under lamps only | on the phone 31 Dec |
| [525](../rebuild/X96_525/READMEX96_525.md) | 31 Dec | **GR1: last step of merge 1 made for quad frames**: moving things sharper and without false colours (`x96_res525_off.txt`). Repairs 524 | on the phone 31 Dec |
| [524](../rebuild/X96_524/READMEX96_524.md) | 30 Dec | GCam's example scenes for the exposure, taught with the owner's good lamp photos (`x96_learn524_off.txt`, from 525 on) | **do not use**: closes the app at the shutter, fixed in 525 |
| [523](../rebuild/X96_523/READMEX96_523.md) | 30 Dec | **the tone curve reaches white without a jump**: no hard borders around sun, lamps and clouds (`x96_top523_off.txt`). The sun with a small core and a soft glow | on the phone 30 Dec |
| [522](../rebuild/X96_522/READMEX96_522.md) | 30 Dec | lamps in GR3 too, one even colour across a lamp, no colour stains on a black screen (`x96_dark522_off.txt`) | on the phone 30 Dec |
| [521](../rebuild/X96_521/READMEX96_521.md) | 30 Dec | **lamps, sun and bright windows without burnt patches**: GCam cut red, green and blue at white one by one (`x96_light521_off.txt`) | on the phone 30 Dec, 16 photos |
| [520](../rebuild/X96_520/READMEX96_520.md) | 30 Dec | the 85 mm by day is no longer flat (`x96_tone520_off.txt`) | on the phone 30 Dec |
| [519](../rebuild/X96_519/READMEX96_519.md) | 30 Dec | haze of the lens is taken off by day (`x96_haze519_off.txt`); enough light for people by day (`x96_dayface519_off.txt`) | on the phone 30 Dec; 85 mm still flat, see 520 |
| [518](../rebuild/X96_518/READMEX96_518.md) | 29 Dec | the lamp limit of 517 **also with faces** in the picture. Test switch for GR3's dark frame, 10 ms in place of 8 (`x96_bento10ms518_on.txt`) | owner, 29 Dec 22:26: "All is good" |
| [517](../rebuild/X96_517/READMEX96_517.md) | 29 Dec | **Lamps in GR1** keep more of their shape and colour: the room is planned not so far over them (`x96_lamproom517_off.txt`). SR and GR3 leave blurred frames out in little light too (`x96_dimblur517_off.txt`) | on the phone 29 Dec. The lamp limit did not run there: a face on the television switched it off, put right in 518 |
| [516](../rebuild/X96_516/READMEX96_516.md) | 29 Dec | **200 MP mode and ER are gone**: SR, GR3 and GR1 are left. GR1 leaves blurred frames out in little light too (`x96_dimblur516_off.txt`) | seen on the phone 29 Dec: SR, GR3 and GR1 save, blurred frames are found |
| [515](../rebuild/X96_515/READMEX96_515.md) | 29 Dec | **Outdoors at dusk** is told by the distance in focus and the colour of the light, no longer by the colour alone. There the ground is planned about as bright as in daylight photos, the EV offsets for rooms stay out, and the ground keeps the brightness GCam planned on the viewfinder; the sky keeps its exposure. 35, 85, 200 mm. Off: `x96_dusk514_off.txt` | waits for the owner's test at sunset |
| [514](../rebuild/X96_514/READMEX96_514.md) | 29 Dec | brighter shadows also outdoors at dusk, dusk told by the colour of the light | replaced by 515: took two sunsets for rooms |
| [513](../rebuild/X96_513/READMEX96_513.md) | 29 Dec | 200 MP mode: raw sensor frames, put in order by our own code. Off: `x96_200raw513_off.txt` | runs without a fault; pictures not good yet, two faults known ([handoff](X96_513_HANDOFF.md)) |
| [512](../rebuild/X96_512/READMEX96_512.md) | 29 Dec | 200 MP mode: safe memory limits | in 513 |
| [511](../rebuild/X96_511/READMEX96_511.md) | 29 Dec | 200 MP mode: up to 6 frames, longer shutter in dim light, detail step; the tile is called 200MP | in 513 |
| [510](../rebuild/X96_510/READMEX96_510.md) | 29 Dec | 200 MP mode: more light, clean dark places on the 35 mm | in 513 |
| [509](../rebuild/X96_509/READMEX96_509.md) | 29 Dec | 200 MP mode with GCam's merge 3 | in 513 |
| [508](../rebuild/X96_508/READMEX96_508.md) | 29 Dec | **200 MP mode**, first try, in the old ER slot (35 and 85 mm). Off, the old ER: `x96_200mp508_off.txt` | in 513 |
| [507](../rebuild/X96_507/READMEX96_507.md) | 29 Dec | 85 and 14 mm: more real detail, lens blur taken out (`x96_detail507_off.txt`); bright clouds stay natural (`x96_cloud507_off.txt`); 14 mm: the UHDR glow in its right place (`x96_uhdr507_off.txt`) | in daily use since 508 to 515; the owner's word on it is open |
| [506](../rebuild/X96_506/READMEX96_506.md) | 28 Dec | photos with a LUT stay UHDR (`x96_lutuhdr506_off.txt`) | as 507 |
| [505](../rebuild/X96_505/READMEX96_505.md) | 28 Dec | outdoors the sky keeps its clouds with the sun behind branches (`x96_sky505_off.txt`); 85 mm 50 MP gets the colour of DCG in daylight (`x96_wb505_off.txt`) | as 507 |
| [504](../rebuild/X96_504/READMEX96_504.md) | 28 Dec | a tap to focus brings up GCam's exposure bar, back to 0 after the photo (`x96_tapev504_off.txt`) |  |
| [502](../rebuild/X96_502/READMEX96_502.md), [503](../rebuild/X96_503/READMEX96_503.md) | 28 Dec | GCam's own darkening of the corners is off (`x96_corner502_off.txt`); brighter shadows in daylight (`x96_shade503_off.txt`) |  |
| [501](../rebuild/X96_501/READMEX96_501.md) | 27 Dec | no patches of colour in dark skies and walls (`x96_sky501_off.txt`) |  |
| [500](../rebuild/X96_500/READMEX96_500.md) | 27 Dec | after a tap to focus the photo is not darker than the viewfinder (`x96_tap500_off.txt`) |  |
| [498](../rebuild/X96_498/READMEX96_498.md), [499](../rebuild/X96_499/READMEX96_499.md) | 27 Dec | viewfinder 1920 x 1440 instead of 1440 x 1080 (`x96_view498_off.txt`), faster 14 mm stripe fix (`x96_fast498_off.txt`). Do not use 498: it closes the app on 14 mm 50 MP photos, fixed in 499 | **498: do not use** |
| [497](../rebuild/X96_497/READMEX96_497.md) | 27 Dec | warm lamps keep their gold tone up to white (`x96_glow497_off.txt`); 14 mm: colour edges out of the corners, sharper lens correction (`x96_uwca497_off.txt`) |  |
| [496](../rebuild/X96_496/READMEX96_496.md) | 27 Dec | the end of the highlight step is soft, so lamps and clouds keep steps up to white (`x96_soft496_off.txt`); GR1 is darkened for lamps only if enough of the photo is blown (`x96_few496_off.txt`) |  |
| [495](../rebuild/X96_495/READMEX96_495.md) | 26 Dec | the LUT gets into the photo also when the gallery is opened before the photo is ready (HDR+ Enhanced); LMC gave up after 0.3 s. Off: `x96_lutsave495_off.txt` |  |
| [494](../rebuild/X96_494/READMEX96_494.md) | 26 Dec | every lens reads its own settings while the app starts too; before, the 85 mm in DCG sometimes started with the 35 mm's sensor mode and looked zoomed in, most often after a tap on FILTERS, which restarts the app. Off: `x96_side494_off.txt` | owner: "All good" |
| [493](../rebuild/X96_493/READMEX96_493.md) | 26 Dec | LUT files are read correctly up to white; LMC's reader turned white into 247 of 255, in photo and viewfinder. Off: `x96_lutwhite493_off.txt` |  |
| [492](../rebuild/X96_492/READMEX96_492.md) | 26 Dec | LMC's FILTERS button on = the LUT is live in the viewfinder and in the saved photo, off = neither. Off (viewfinder only): `x96_lutview492_off.txt` |  |
| [490](../rebuild/X96_490/READMEX96_490.md), [491](../rebuild/X96_491/READMEX96_491.md) | 26 Dec | blurred frames stay out of the photo (`x96_blur490_off.txt`); in dim light the 50 MP shutter gets shorter when something moves and longer when all is still, the noise reduction follows (`x96_motion490_off.txt`); clean photos are saved without noise reduction, about 1.2 s faster (`x96_clean490_off.txt`). Do not use 490: it loses DCG photos with lamps, fixed in 491 | **490: do not use** |
| [489](../rebuild/X96_489/READMEX96_489.md) | 26 Dec | GCam and our burst use the same frame count on every lens, also after a fast lens switch; only missing frames are asked for again; a burst with 9 of 10 frames is used as it is (a tester's phone had run out of memory). Off: `x96_mem489_off.txt` |  |
| [487](../rebuild/X96_487/READMEX96_487.md), [488](../rebuild/X96_488/READMEX96_488.md) | 26 Dec | 50 MP and DCG of one lens share the white balance while the light stays the same. Off: `x96_wb487_off.txt`; only the 85 mm factors: `x96_wb488_off.txt` |  |
| [486](../rebuild/X96_486/READMEX96_486.md) | 26 Dec | no dots in dark walls beside lamps; dark frames also in bursts of 8 to 11. Off: `x96_dark486_off.txt` |  |
| [483](../rebuild/X96_483/READMEX96_483.md), [484](../rebuild/X96_484/READMEX96_484.md), [485](../rebuild/X96_485/READMEX96_485.md) | 25 Dec | GR1 in the evening: a few darker frames in the burst, so that lamps keep more texture; own code. 483 never got its reference frame used by GCam, do not use it; 484 ran on the phone, but none of the test photos met its conditions; 485 also covers lamps where GCam plans a dark frame itself, and lit rooms (worked on the phone, but left dots in dark walls: 486). 484 also: HDR+ Enhanced takes the 20 frames that are set. Off: `x96_dark483_off.txt`, `x96_dark485_off.txt` | **483: do not use** |
| [481](../rebuild/X96_481/READMEX96_481.md) | 25 Dec | black and white patches on bright areas: our own highlight stretch ran backwards when the brightest 0.1 % of a photo was exactly at level 150 or 151 of 255 (1 of 217 photos; any lens, all builds since X96_122) |  |
| [476](../rebuild/X96_476/READMEX96_476.md), [477](../rebuild/X96_477/READMEX96_477.md), [478](../rebuild/X96_478/READMEX96_478.md), [479](../rebuild/X96_479/READMEX96_479.md) | 25 Dec | GR1 speed: frames go to the graphics chip without GCam's copy; the phone tests eight ways of writing our merge kernel once and uses the fastest right one. 474 and 477 have a saw tooth on this phone, do not use them | **474 and 477: do not use** |
| [473](../rebuild/X96_473/READMEX96_473.md) | 25 Dec | each lens uses only its own patcher values |  |
| [471](../rebuild/X96_471/READMEX96_471.md), [472](../rebuild/X96_472/READMEX96_472.md) | 25 Dec | the 50 MP burst has the camera to itself and counts as GCam's own stills |  |
| [468](../rebuild/X96_468/READMEX96_468.md), [469](../rebuild/X96_469/READMEX96_469.md), [470](../rebuild/X96_470/READMEX96_470.md), [475](../rebuild/X96_475/READMEX96_475.md), [477](../rebuild/X96_477/READMEX96_477.md) | 25 Dec | dark rooms and lamps: exposure follows GCam's plan, down to the light of its dark frame; 85 mm brightness (the 85 mm rule of 477 was out in 480 and 481, back in 482) |  |
| [466](../rebuild/X96_466/READMEX96_466.md), [467](../rebuild/X96_467/READMEX96_467.md) | 25 Dec | real ISO in the info of DCG shots; Experimental menu gone, log really on / off |  |
| [463](../rebuild/X96_463/READMEX96_463.md), [464](../rebuild/X96_464/READMEX96_464.md) | 25 Dec | no crash when the app restarts itself; the running app keeps its profile until it is closed |  |
| [462](../rebuild/X96_462/READMEX96_462.md), [465](../rebuild/X96_465/READMEX96_465.md) | 25 Dec | 14 mm EV: 0 outside, -0.25 with daylight indoors, -0.5 in lamp light |  |
| [461](../rebuild/X96_461/READMEX96_461.md) | 25 Dec | normal 50 MP shots skip the first-frame wait |  |
| [458](../rebuild/X96_458/READMEX96_458.md), [459](../rebuild/X96_459/READMEX96_459.md), [460](../rebuild/X96_460/READMEX96_460.md) | 25 Dec | tele / 200 mm night shutter back to 1/15 s, noise scaling of 456 / 457 dropped; 200 mm recognised; DCG black = the XML's manual black |  |

Before 458: 457 = 451 + tele night shutter up to 1/8 s ([452](../rebuild/X96_452/READMEX96_452.md)) + 12 MP DCG black levels from dark frames, tele and main ([455](../rebuild/X96_455/READMEX96_455.md); 453 / 454 superseded) + tele / 200 mm 50 MP noise model × gain from dark frames ([457](../rebuild/X96_457/READMEX96_457.md); 456 superseded, 457 is not a parent of 458). Older handoffs: [451](X96_451_HANDOFF.md), [447](X96_447_HANDOFF.md), [446](X96_446_HANDOFF.md), [444](X96_444_HANDOFF.md), [442](X96_442_HANDOFF.md), [423](X96_423_HANDOFF.md). Everything before is in [`archive/`](../archive/).

## OPPO Find X9 Ultra (X9U)

Since 016 it is X96_499 with this phone's own way to its 50 MP frames; 50 MP only, no DCG. Not in this line yet: X96_500, 501, 505, 507, 514, 515 and the 200 MP mode.

| Release | Date | What is new | Off file | State |
|---|---|---|---|---|
| [029](../rebuild/X9U_029/READMEX9U_029.md) | 28 Dec | no spots of grain in the darkest places at night | `x9u_dark029_off.txt` | **current**, waits for the tester |
| [028](../rebuild/X9U_028/READMEX9U_028.md) | 28 Dec | photos with a LUT stay UHDR (as X96_506) | `x96_lutuhdr506_off.txt` | waits for the tester |
| [027](../rebuild/X9U_027/READMEX9U_027.md) | 28 Dec | ultrawide: no blue night sky | `x9u_uwsky027_off.txt` |  |
| [026](../rebuild/X9U_026/READMEX9U_026.md) | 28 Dec | exposure bar after a tap to focus (as X96_504) | `x96_tapev504_off.txt` |  |
| [025](../rebuild/X9U_025/READMEX9U_025.md) | 28 Dec | 3x / 10x viewfinder in session kind 32943, back to 32777 by itself | `x9u_vfmode025_off.txt` | "Works fine, great" |
| [024](../rebuild/X9U_024/READMEX9U_024.md) | 28 Dec | no 50 MP frame under ISO 100: no patches beside strong lights with a LUT | `x9u_iso100_024_off.txt` |  |
| [023](../rebuild/X9U_023/READMEX9U_023.md) | 28 Dec | 3x / 10x viewfinder without the grey veil | `x9u_view023_off.txt` |  |
| [022](../rebuild/X9U_022/READMEX9U_022.md) | 28 Dec | 12 MP photos no longer white | `x9u_12mp022_off.txt` | tester: colours nice, 12 MP works, 3x / 10x steady |
| [021](../rebuild/X9U_021/READMEX9U_021.md) | 28 Dec | 10x: right colours, darker blacks | `x9u_color021_off.txt`, `x9u_tone021_off.txt` |  |
| [020](../rebuild/X9U_020/READMEX9U_020.md) | 28 Dec | 10x without grid and with more detail, clean ultrawide, brighter corners | `x9u_grid020_off.txt`, `x9u_edges020_off.txt`, `x9u_even020_off.txt`, `x9u_merge020_off.txt`, `x9u_sharp020_off.txt`, `x9u_corner020_off.txt` |  |
| [019](../rebuild/X9U_019/READMEX9U_019.md) | 28 Dec | steady session of 016 back, brighter shadows by day, still lens on 3x / 10x, no fine lines | `x9u_ses019_off.txt`, `x9u_shade019_off.txt`, `x9u_focus019_off.txt`, `x9u_lines019_off.txt` |  |
| [018](../rebuild/X9U_018/READMEX9U_018.md) | 27 Dec | 14 and 230 mm: the real ISO, photos as bright as 1x and 3x | `x9u_realiso018_off.txt` |  |
| [017](../rebuild/X9U_017/READMEX9U_017.md) | 27 Dec | GCam's normal viewfinder session (clear, but 3x / 10x not steady: taken back in 019) |  | taken back in 019: 3x / 10x not steady |
| [016](../rebuild/X9U_016/READMEX9U_016.md) | 27 Dec | the whole X300 Ultra build 499; only the way this phone gives its 50 MP frames is its own |  |  |
| [015](../rebuild/X9U_015/READMEX9U_015.md) | 23 Dec | X9U_014 + OPPO session mode 32777 + MSL-like quad Sabre merge (test) | |  |
| [014](../rebuild/X9U_014/READMEX9U_014.md) | 23 Dec | X9U_013 with the startup crash fixed | |  |
| [013](../rebuild/X9U_013/READMEX9U_013.md) | 23 Dec | OPPO keys merged into GCam's session parameters + 3x noise model (test) | | **do not use**, crash at start |
| [012](../rebuild/X9U_012/READMEX9U_012.md) | 23 Dec | X9U_011 with the OPPO keys as session parameters only (test) | |  |
| [011](../rebuild/X9U_011/READMEX9U_011.md) | 23 Dec | X9U_010 + no viewfinder EIS + MSL's OPPO session parameters (test) | |  |
| [010](../rebuild/X9U_010/READMEX9U_010.md) | 22 Dec | X9U_009 + long frames really used, tele gain trick off | |  |
| [009](../rebuild/X9U_009/READMEX9U_009.md) | 22 Dec | X9U_008 + HDR+e night exposure fixes | |  |
| [008](../rebuild/X9U_008/READMEX9U_008.md) | 22 Dec | X9U_007 + EIS on 70 / 230 mm + no vivo column fix | |  |
| [007](../rebuild/X9U_007/READMEX9U_007.md) | 22 Dec | OPPO Find X9 Ultra on X96_451 (full res, no DCG) | |  |
| [006](../rebuild/X9U_006/READMEX9U_006.md) | 14 Dec | X9U_005 + done toast | |  |

Older builds are in [`archive/`](../archive/). State, open points and measurements: [X9U handoff](X9U_HANDOFF.md).

## vivo X200 Ultra (X200U)

| Release | Date | What is new | State |
|---|---|---|---|
| [V3.0](../rebuild/X200U_V3_0/README_X200U_V3_0.md) | 27 Dec | the whole X300 Ultra build 499 with this phone's own way to its 50 MP frames; 50 MP only, three lenses, no DCG | **current**, not run on a phone yet |
| [V2.6](../rebuild/X200U_V2_1/README_X200U_V21.md) | Dec | X96_174 + 281 code, X300 noise defaults, done toast | the last one of the old line |
| [V2.1 to V2.5](../rebuild/X200U_V2_1/README_X200U_V21.md) | from 11 Dec | first full-resolution photos on this phone, step by step | V2.4 confirmed by the tester on 12 Dec |

State and open points: [X200U handoff](X200U_HANDOFF.md).
