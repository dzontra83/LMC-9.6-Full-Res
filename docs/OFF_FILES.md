# Switch files

For tests: an **empty file** with one of these names in `Download/`, then close the app fully and open it again. Delete the file to get the normal behaviour back. Nothing here is needed in daily use. All of them are for the vivo X300 Ultra (X96); the files of the OPPO (`x9u_…`) are in its [handoff](X9U_HANDOFF.md).

This list was taken from the code of X96_515: 219 names are asked for, 215 since X96_518, 230 since X96_532, 231 since X96_533. The ones of the current look are explained here; the rest is old.

## How bright, highlights, shadows

| File | What it does | Build |
|---|---|---|
| `x96_bright530_off.txt` | rooms under lamps: bright hair from a regular frame, highlights lifted as in 529 | [530](../rebuild/X96_530/READMEX96_530.md) |
| `x96_burnt529_off.txt` | the reference frame does not go by a light that changed during the burst; hard edges as in 528 | [529](../rebuild/X96_529/READMEX96_529.md) |
| `x96_calm528_off.txt` | rooms under lamps evened out and sharpened as in 527 | [528](../rebuild/X96_528/READMEX96_528.md) |
| `x96_day527_off.txt` | a room by day can be taken for outdoors at dusk | [527](../rebuild/X96_527/READMEX96_527.md) |
| `x96_learn524_off.txt` | the exposure goes by GCam's own examples only; start the app again | [524](../rebuild/X96_524/READMEX96_524.md) |
| `x96_dayface519_off.txt` | people by day get no more light than GCam plans | [519](../rebuild/X96_519/READMEX96_519.md) |
| `x96_dusk514_off.txt` | outdoors at dusk as in 513: no brighter ground, EV offsets for rooms also there | [515](../rebuild/X96_515/READMEX96_515.md) |
| `x96_shade503_off.txt` | no brighter shadows at all, neither by day nor at dusk | [503](../rebuild/X96_503/READMEX96_503.md) |
| `x96_sky505_off.txt` | no dark frames for the sun behind branches | [505](../rebuild/X96_505/READMEX96_505.md) |
| `x96_tap500_off.txt` | after a tap, or with faces, GCam alone decides how bright | [500](../rebuild/X96_500/READMEX96_500.md) |
| `x96_corner502_off.txt` | GCam's own darkening of the corners in little light is back | [502](../rebuild/X96_502/READMEX96_502.md) |
| `x96_dark483_off.txt` | no dark frames for lamps in GR1 | [483](../rebuild/X96_483/READMEX96_483.md) |
| `x96_dark485_off.txt` | dark frames only in dark places (as 484), not in lit rooms | [485](../rebuild/X96_485/READMEX96_485.md) |
| `x96_dark486_off.txt` | dark frames as in 485 (dots in dark walls, only bursts of 12 and more) | [486](../rebuild/X96_486/READMEX96_486.md) |
| `x96_bento10ms518_on.txt` | a test, off without the file: GR3's dark frame for lamps is 10 ms long in place of 8, same light | [518](../rebuild/X96_518/READMEX96_518.md) |
| `x96_lamproom517_off.txt` | GR1 with a lamp in the picture: the room as bright as in 516 | [517](../rebuild/X96_517/READMEX96_517.md) |
| `x96_few496_off.txt` | GR1 is darkened for lamps however little is blown | [496](../rebuild/X96_496/READMEX96_496.md) |
| `x96_motion490_off.txt` | the 50 MP shutter does not follow movement | [490](../rebuild/X96_490/READMEX96_490.md) |
| `x96_mainev381_off.txt` | 35 mm in HDR+ Enhanced without its -0.3 EV | archive (381) |
| `x96_mainev230_off.txt` | 35 mm, normal mode, without our EV offset | archive (230) |
| `x96_teleev231_off.txt` | 85 mm without our EV offset | archive (231) |
| `x96_teleev469_off.txt` | 85 mm in HDR+ Enhanced without it | [469](../rebuild/X96_469/READMEX96_469.md) |
| `x96_teledark477_off.txt` | 85 mm: no darker rule for very little light | [482](../rebuild/X96_482/READMEX96_482.md) |
| `x96_uwev462_off.txt` | 14 mm without EV offset | [462](../rebuild/X96_462/READMEX96_462.md) |
| `x96_uwday465_off.txt` | 14 mm: -0.5 EV in every room (462) | [465](../rebuild/X96_465/READMEX96_465.md) |
| `x96_day425_off.txt` | -0.2 EV by day on the 35 mm, -0.33 on the 14 mm | archive (425), 462 |
| `x96_dark468_off.txt`, `x96_dark468_more.txt` | 35 mm in dark rooms: not darker / darker still (-1.85 EV) | [468](../rebuild/X96_468/READMEX96_468.md) |
| `x96_plan468_off.txt` | 35 mm in dark rooms does not follow GCam's plan | [468](../rebuild/X96_468/READMEX96_468.md) |
| `x96_light469_off.txt`, `x96_light470_off.txt` | lamps in the evening: as planned / half way to GCam's dark frame | [470](../rebuild/X96_470/READMEX96_470.md) |
| `x96_teleplan469_off.txt`, `x96_teleplan475_off.txt` | 85 mm, normal mode: GCam's plan is not taken up to 100 ms / not kept above ISO 3200 | [475](../rebuild/X96_475/READMEX96_475.md) |

## Finished picture and colour

| File | What it does | Build |
|---|---|---|
| `x96_look533_off.txt` | the sliders: no button, nothing set; start the app again | [533](../rebuild/X96_533/READMEX96_533.md) |
| `x96_lift532_off.txt` | rooms under lamps: bright highlights are lifted as in 531 | [532](../rebuild/X96_532/READMEX96_532.md) |
| `x96_light521_off.txt` | lamps, sun and windows cut at white as GCam does it; the sun without its soft glow | [523](../rebuild/X96_523/READMEX96_523.md) |
| `x96_dark522_off.txt` | colour noise in nearly black places stays | [522](../rebuild/X96_522/READMEX96_522.md) |
| `x96_top523_off.txt` | the last point of the tone curve jumps to white; start the app again | [523](../rebuild/X96_523/READMEX96_523.md) |
| `x96_res525_off.txt` | GR1: GCam's own last step of the merge (moving things soft, false colours) | [525](../rebuild/X96_525/READMEX96_525.md) |
| `x96_near526_off.txt` | GR1: near things lined up as GCam does it | [526](../rebuild/X96_526/READMEX96_526.md) |
| `x96_tint526_off.txt` | 35 mm: green corners, pink middle | [526](../rebuild/X96_526/READMEX96_526.md) |
| `x96_tone520_off.txt` | 85 mm by day flat as in 519 | [520](../rebuild/X96_520/READMEX96_520.md) |
| `x96_haze519_off.txt` | haze of the lens stays | [519](../rebuild/X96_519/READMEX96_519.md) |
| `x96_soft496_off.txt` | highlights end hard, as before 496 | [496](../rebuild/X96_496/READMEX96_496.md) |
| `x96_glow497_off.txt` | warm lamps turn yellow, then white | [497](../rebuild/X96_497/READMEX96_497.md) |
| `x96_cloud507_off.txt` | bright clouds as GCam makes them | [507](../rebuild/X96_507/READMEX96_507.md) |
| `x96_detail507_off.txt` | no detail step on the 85 and 14 mm | [507](../rebuild/X96_507/READMEX96_507.md) |
| `x96_uhdr507_off.txt` | 14 mm: UHDR glow beside the lamps | [507](../rebuild/X96_507/READMEX96_507.md) |
| `x96_lutuhdr506_off.txt` | photos with a LUT lose UHDR | [506](../rebuild/X96_506/READMEX96_506.md) |
| `x96_sky501_off.txt` | no even colour in dark skies and walls | [501](../rebuild/X96_501/READMEX96_501.md) |
| `x96_uwca497_off.txt` | 14 mm: colour edges stay, lens correction of 445 | [497](../rebuild/X96_497/READMEX96_497.md) |
| `x96_uwldc445_off.txt` | 14 mm without lens correction | archive (445) |
| `x96_clean490_off.txt` | noise reduction also on clean photos (1.2 s more) | [490](../rebuild/X96_490/READMEX96_490.md) |
| `x96_dimblur517_off.txt` | SR and GR3 in little light: blurred frames told as in 516 | [517](../rebuild/X96_517/READMEX96_517.md) |
| `x96_dimblur516_off.txt` | GR1 in little light: blurred frames stay in the photo, as in 515 | [516](../rebuild/X96_516/READMEX96_516.md) |
| `x96_blur490_off.txt` | blurred frames stay in the photo | [490](../rebuild/X96_490/READMEX96_490.md) |
| `x96_wb487_off.txt`, `x96_wb488_off.txt` | 50 MP and DCG do not share the white balance / without the factors of the 85 mm | [488](../rebuild/X96_488/READMEX96_488.md) |
| `x96_wb505_off.txt` | 85 mm, 50 MP by day without the colour of DCG | [505](../rebuild/X96_505/READMEX96_505.md) |
| `x96_lutwhite493_off.txt` | LUTs with LMC's own reader (white 247 of 255) | [493](../rebuild/X96_493/READMEX96_493.md) |
| `x96_lutsave495_off.txt` | the LUT gives up after 0.3 s if the gallery holds the photo | [495](../rebuild/X96_495/READMEX96_495.md) |

## 200 MP mode

Gone since [516](../rebuild/X96_516/READMEX96_516.md), and its files `x96_200..` with it.

## Viewfinder, lenses, speed

| File | What it does | Build |
|---|---|---|
| `x96_view498_off.txt` | viewfinder 1440 x 1080 | [498](../rebuild/X96_498/READMEX96_498.md) |
| `x96_lutview492_off.txt` | no LUT in the viewfinder | [492](../rebuild/X96_492/READMEX96_492.md) |
| `x96_tapev504_off.txt` | no exposure bar after a tap | [504](../rebuild/X96_504/READMEX96_504.md) |
| `x96_zoom449_off.txt` | no zoom chain from lens to lens | archive (449) |
| `x96_side494_off.txt` | lenses may start with the 35 mm's settings | [494](../rebuild/X96_494/READMEX96_494.md) |
| `x96_clean473_off.txt` | patcher values of the last lens may stay | [473](../rebuild/X96_473/READMEX96_473.md) |
| `x96_sm448d_off.txt` | one set of lens data for all (pink after a lens switch) | archive (448d) |
| `x96_exit463_off.txt` | the app may crash when it restarts itself | [463](../rebuild/X96_463/READMEX96_463.md) |
| `x96_mem489_off.txt` | frame counts and retries as in 488 | [489](../rebuild/X96_489/READMEX96_489.md) |
| `x96_fast498_off.txt` | 14 mm: the old, slower stripe fix | [499](../rebuild/X96_499/READMEX96_499.md) |
| `x96_fastinput476_off.txt`, `x96_fastmerge477_off.txt` | GR1: slow way of handing frames over / slow merge kernel | [479](../rebuild/X96_479/READMEX96_479.md) |
| `x96_fast471_off.txt`, `x96_native471_off.txt`, `x96_order471_off.txt` | the 50 MP burst starts as in 470 / with GCam's 12 MP stills after it / in the old order | [472](../rebuild/X96_472/READMEX96_472.md) |
| `x96_wait461_on.txt`, `x96_wait467_off.txt`, `x96_burst467_off.txt` | the waits of 460 / 466 at the shutter | [467](../rebuild/X96_467/READMEX96_467.md) |
| `x96_jpg448b_off.txt` | LMC's JPG Uncompressed works again (pink highlights) | archive (448b) |

## Night DCG, focus, camera start

| File | What it does |
|---|---|
| `x96_tele339_on.txt` / `x96_dcgzsl339_off.txt` | 6 fresh frames for DCG at night on tele and 200 mm too / on no lens |
| `x96_dcg200_422_off.txt`, `x96_dcgtop422_off.txt` | DCG ISO as before 422 |
| `x96_zslvf421_tele_off.txt` | tele: no longer shutter when the viewfinder is above ISO 3200 (421b) |
| `x96_dec418_off.txt`, `x96_yuv413_off.txt`, `x96_warm411_off.txt` | no decision frame (418c), companion stream (413), faster warm shots (412). **Leave these alone**: vivo's camera service can crash after the stock camera |
| `x96_nightsnap443_off.txt` | no queue of night snapshots (443) |

## The rest

Older than 458 or for tests only; what each does is in the note of the build with its number, in [`archive/`](../archive/) (`grep -rl NAME archive rebuild`).

`x96_af_picture.txt` `x96_afhold383_off.txt` `x96_afs316_on.txt` `x96_afstable383_off.txt` `x96_antiflicker383_off.txt` `x96_bento16_on197.txt` `x96_bento189_off.txt` `x96_bento369_off.txt` `x96_bento_force_off193.txt` `x96_black271_off.txt` `x96_bright291_on.txt` `x96_burst358_off.txt` `x96_ccm270_off.txt` `x96_cnr212_off.txt` `x96_dark_zsl207_off.txt` `x96_darkfix384_off.txt` `x96_dcgblack375_off.txt` `x96_dcgblack375_on.txt` `x96_dcgev429_off.txt` `x96_dcgiso335_on.txt` `x96_dcgiso466_off.txt` `x96_dcgrange336_on.txt` `x96_dcgstretch374_on.txt` `x96_dcgtele379_off.txt` `x96_diag_on.txt` `x96_donetoast365_off.txt` `x96_early392_off.txt` `x96_edge215_off.txt` `x96_face469_off.txt` `x96_far395_on.txt` `x96_first468_off.txt` `x96_framecut263_off.txt` `x96_front446_off.txt` `x96_gentle329_off.txt` `x96_gfirst358_on.txt` `x96_gfirst366_off.txt` `x96_gpulow235_off.txt` `x96_gpulow235_on.txt` `x96_gpunr242_off.txt` `x96_gpusplit239_off.txt` `x96_gpusplit239_on.txt` `x96_gr1_bento217_on.txt` `x96_gr1_sharpiso219_off.txt` `x96_gr1fitgate236_off.txt` `x96_gr1guide241_on.txt` `x96_gr1halfcell236_off.txt` `x96_gr1merge240_off.txt` `x96_gr1sharp346_off.txt` `x96_gyro319_on.txt` `x96_gyro_off205.txt` `x96_hdrenoise243_on.txt` `x96_hl276_on.txt` `x96_hlclip382_off.txt` `x96_hlev332_on.txt` `x96_hlpink212_off.txt` `x96_hlrgb382_off.txt` `x96_hlshoulder245_off.txt` `x96_hotpix209_off.txt` `x96_hp278_on.txt` `x96_iso_cap209_off.txt` `x96_keep223_off.txt` `x96_keys310_on.txt` `x96_keys388_on.txt` `x96_lamp333_on.txt` `x96_levels331_on.txt` `x96_logcat258_off.txt` `x96_long314_on.txt` `x96_lumanr242_off.txt` `x96_lumanr242_strong.txt` `x96_main424_off.txt` `x96_main_aflock212_on.txt` `x96_mainblack455_off.txt` `x96_manualev237_keep.txt` `x96_manualiso238_off.txt` `x96_median384_off.txt` `x96_merge478.txt` `x96_mergetest478_on.txt` `x96_motion378_off.txt` `x96_neutral244_on.txt` `x96_neutral244_strong.txt` `x96_noiseiso267_on.txt` `x96_noscen320_on.txt` `x96_novf358_on.txt` `x96_ori318_on.txt` `x96_p2dcg426_off.txt` `x96_p2hdre428_off.txt` `x96_p2hdre428_on.txt` `x96_pressure393_off.txt` `x96_probe388_off.txt` `x96_qr366_off.txt` `x96_rawdump214_on.txt` `x96_rawprobe390_on.txt` `x96_ray212_off.txt` `x96_ray212_on.txt` `x96_retry185_off.txt` `x96_revive358_off.txt` `x96_revive358_test.txt` `x96_ring_zsl_on.txt` `x96_sabrecap240_off.txt` `x96_sabredump240_on.txt` `x96_sabrequad217_off.txt` `x96_sabresharp217_off.txt` `x96_session396_off.txt` `x96_shadowcnr215_off.txt` `x96_smart400_off.txt` `x96_spare264_off.txt` `x96_stall366_off.txt` `x96_stockaf321_on.txt` `x96_stockaf385_off.txt` `x96_stripe283_off.txt` `x96_tap384_off.txt` `x96_tapwait227_off.txt` `x96_tc458_off.txt` `x96_tele452_off.txt` `x96_tele50379_off.txt` `x96_tele_aflock208_off.txt` `x96_tele_dark229_on.txt` `x96_tele_gain_on206.txt` `x96_tele_preview_video.txt` `x96_teleblack454_off.txt` `x96_teleblack459_off.txt` `x96_telefirst368_off.txt` `x96_teleiso367_off.txt` `x96_telenoise367_off.txt` `x96_teleslow361_on.txt` `x96_teleslow362_off.txt` `x96_timer475_off.txt` `x96_tint213_on.txt` `x96_tint268_on.txt` `x96_ui0322_on.txt` `x96_uwfirst469_off.txt` `x96_vfpause191_on.txt` `x96_wait358_off.txt` `x96_warm282_off.txt` `x96_wb247_off.txt` `x96_wb247_on.txt` `x96_wb247_strong.txt` `x96_wb250_auto.txt` `x96_wd324_on.txt` `x96_zslnoise211_off.txt` `x96_zslpace222_off.txt` `x96_zslslow254_off.txt`
