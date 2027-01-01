# Xenius Full-Res — LMC 9.6 GCam with full-resolution RAW

GCam **LMC 9.6** patched for phones whose stock driver hides the full sensor from third-party apps: 50 MP quad-sensor
RAW through GCam's HDR+ on every rear lens, plus the 12 MP **DCG** (14-bit) path, with live sliders for the look, and
stability, exposure and capture fixes on top.

**[All releases](docs/RELEASES.md)** · **[Handoff](docs/X96_534_HANDOFF.md)** · [Switch files](docs/OFF_FILES.md) · [Building](docs/BUILDING.md)

## Current builds

| Phone | Build | State | Handoff |
|---|---|---|---|
| **vivo X300 Ultra** (owner's phone) | [**X96_534**](rebuild/X96_534/READMEX96_534.md), 1 Jan 2027 | the sliders work on his phone (533). Exposure, WB and the crash fix of 534 are checked on the desk, not seen on the phone yet | **[X96_534](docs/X96_534_HANDOFF.md)** |
| **OPPO Find X9 Ultra** | [**X9U_029**](rebuild/X9U_029/READMEX9U_029.md), 28 Dec 2026 | works up to 025 ("Works fine, great"); 028 and 029 wait for the tester. 50 MP only | [X9U](docs/X9U_HANDOFF.md) |
| **vivo X200 Ultra** | [**X200U V3.0**](rebuild/X200U_V3_0/README_X200U_V3_0.md), 27 Dec 2026 | not run on a phone yet. 50 MP only, three lenses. Before it: [V2.6](rebuild/X200U_V2_1/README_X200U_V21.md) | [X200U](docs/X200U_HANDOFF.md) |

APKs are not stored here: each build folder has a script that patches the exact parent APK, the owner signs the result ([how](docs/BUILDING.md)).

## New: live sliders

<img src="docs/img/sliders_534.svg" width="420" alt="The card with seven sliders and Reset">

A round button at the bottom left of the viewfinder opens this card under the shutter. The picture stays free, and photos can be taken with the card open.

- **Seven values**, -10 to +10: exposure, white balance, tint, shadows, contrast, saturation, vibrance. Two quick taps on the slider: 0. Reset: all 0.
- **Live, and the same change in the photo**, in SR, GR1 and GR3. The values stay until they are changed.
- Brighter does not burn, colours do not turn, a white lamp stays white. All at 0: the photo is not touched.

The idea comes from **Ray**, the camera app by **Jacob** ([credits](#credits)). Notes: [533](rebuild/X96_533/READMEX96_533.md), [534](rebuild/X96_534/READMEX96_534.md).

## Newest releases

| Date | Phone | Release | What is new |
|---|---|---|---|
| 1 Jan | X300 Ultra | [**X96_534**](rebuild/X96_534/READMEX96_534.md) | **live sliders** for exposure, white balance, tint, shadows, contrast, saturation and vibrance (with [533](rebuild/X96_533/READMEX96_533.md), do not use that one itself) |
| 1 Jan | X300 Ultra | [**X96_532**](rebuild/X96_532/READMEX96_532.md) | **rooms under lamps**: bright hair, a white beard for one, is not pushed to white any more (with [529](rebuild/X96_529/READMEX96_529.md), [530](rebuild/X96_530/READMEX96_530.md) and [531](rebuild/X96_531/READMEX96_531.md)) |
| 1 Jan | X300 Ultra | [**X96_528**](rebuild/X96_528/READMEX96_528.md) | rooms under lamps look calmer: less evened out, no extra sharpening on the 85 mm |
| 31 Dec | X300 Ultra | [**X96_527**](rebuild/X96_527/READMEX96_527.md) | a room by day is not taken for outdoors at dusk |
| 31 Dec | X300 Ultra | [**X96_526**](rebuild/X96_526/READMEX96_526.md) | GR1: near things without blotches. 35 mm: no green corners and pink middle |
| 31 Dec | X300 Ultra | [**X96_525**](rebuild/X96_525/READMEX96_525.md) | GR1: moving things sharper, without false colours. The exposure has learned from the owner's good lamp photos ([524](rebuild/X96_524/READMEX96_524.md), do not use that one itself) |
| 30 Dec | X300 Ultra | [**X96_523**](rebuild/X96_523/READMEX96_523.md) | **lamps, sun and bright windows without burnt patches and hard borders** ([521](rebuild/X96_521/READMEX96_521.md) to 523) |
| 30 Dec | X300 Ultra | [**X96_520**](rebuild/X96_520/READMEX96_520.md) | 85 mm by day no longer flat; haze of the lens taken off, more light for people by day ([519](rebuild/X96_519/READMEX96_519.md)) |
| 29 Dec | X300 Ultra | [**X96_516**](rebuild/X96_516/READMEX96_516.md) | **200 MP mode and ER are gone**: SR, GR3 and GR1 are left. GR1 leaves blurred frames out in little light too |
| 28 Dec | OPPO | [**X9U_029**](rebuild/X9U_029/READMEX9U_029.md) | no spots of grain in the darkest places at night |
| 27 Dec | X200 Ultra, OPPO | [**X200U V3.0**](rebuild/X200U_V3_0/README_X200U_V3_0.md), [**X9U_016**](rebuild/X9U_016/READMEX9U_016.md) | both phones on the X300 Ultra build 499 |

Everything else: [all releases](docs/RELEASES.md). **Do not use** X96_474, 477, 483, 490, 498, 524, 533 and X9U_013.

## What the X300 Ultra build does

### 50 MP modes

| Mode | What it is |
|---|---|
| **SR** | quad RAW remosaiced to Bayer before GCam |
| **GR3** | quad RAW to GCam, merge 3 |
| **GR1** | quad RAW to GCam's Sabre merge (merge 1) with quad-corrected shaders |

### Exposure and picture
- GCam plans the exposure; on top of it darker frames for lamps and burnt skies, brighter shadows outdoors by day and at
  dusk, and its own offset for rooms and lamps on every lens. How it all works together:
  [handoff, section 3](docs/X96_515_HANDOFF.md#3-how-bright-a-50-mp-photo-gets).
- Shutter follows movement, blurred frames stay out (in little light too), 50 MP and DCG share the white balance.
- Rooms under lamps are left calmer: less evened out, no extra sharpening on the 85 mm, bright highlights not lifted.
- Lamps, the sun and bright windows are not cut at white colour by colour, and the tone curve has no jump before white.
- GR1: near and moving things are lined up and merged for quad frames.
- Finished picture: highlights with a soft end, warm lamps, natural clouds, even colour in dark skies, lens blur taken out on
  the 85 and 14 mm, 14 mm lens correction, UHDR.
- **Live sliders** for the look ([above](#new-live-sliders)); a LUT comes after them.
- **LUTs** live in the viewfinder with LMC's FILTERS button and in every saved photo.

### Capture
- **50 MP quad RAW on every rear lens** (UW 14 mm, main 35 mm, tele 85 mm, 200 mm) through GCam's HDR+, in three modes
  (table above). The owner shoots **GR1**: quad RAW to GCam's Sabre merge with quad-corrected shaders.
- **12 MP DCG** (dual conversion gain, 14-bit) on main / tele / UW, with ISO from the measured sensor gains (422).
- **Night:** DCG night ZSL with 6 fresh frames on main and UW (339); tele and 200 mm use GCam's own count (448,
  after two GCam crashes there). Tele / 200 mm ZSL up to ISO 3200 and **1/8 s** (421b, 452; since 458 back to 1/15 s). Per-shot night snapshot queue (443).
- **Manual** shutter / ISO always win over the auto limits (420). AF temperature correction (404).

### Lenses
- **Soft lens switch:** lenses change without restarting the app, even while a photo is processing (430–442;
  idea from MSL by Juhana). Each lens gets its own white level, AWB table and GR/GB from LMC (**448d**, the pink fix).
- **Zoom chain** (449c): pinch or slide past ~2.5× on UW → main, past ~2.43× on main → tele; pinch out at 1.0× (or
  hold the slider at its left end) → the lens below. Each step is a lens switch with a short glitch, not logical-camera
  zoom. 200 mm and front are left alone. Two-finger gestures no longer open LMC's swipe menus.
- **Ultra-wide distortion correction** with vivo's factory calibration on the final image, 12 MP and 50 MP (445d).
- **Front camera:** 12 MP with the main profile; the app restarts when the profile changes (446c).

### Stability
- No provider crash after the stock camera (418c decision frame + 413 companion stream); faster warm shots (412).
- LMC's **JPG Uncompressed** switch is kept off (448b): its scale-0 JPEG patch turns highlights pink. JPEG quality
  and 4:4:4 are set with LMC HEX Manual instead (owner's values in the [447 handoff](docs/X96_447_HANDOFF.md)).
- onStop reason logging (451, diagnostic only; `X96_451 stop:` in the log).

**LMC settings that belong to it:** tele / 200 mm white level **16000** (clean lamp cores), noise model coefficient
to taste (~0.1). Older features (noise models, toasts, stall recovery, …) are described in the
[archived README](archive/docs/README_ARCHIVE_2026-12-15.md) and the per-build READMEs.

Every step can be switched off with an empty file in `Download/`: [switch files](docs/OFF_FILES.md).

## Key findings (X300 Ultra, measured)

- **Crash after the stock camera:** vivo's HAL keeps the stock camera's full-size / binned choice until a decision
  frame; without one the first 50 MP RDI frames fail and `libvcf_session` aborts the provider. Fixed in 418c.
- **50 MP HAL ceiling:** at most ISO 1600 (main) / 3200 (tele) is delivered on the 50 MP RAW stream.
- **DCG (12 MP):** main / tele / UW run real dual conversion gain (high / low ratio 8), the driver reports 8× the
  requested ISO and ISO = 50 × high gain; high gain tops at 64× main, 128× tele / UW. The 200 mm runs a single gain.
  GCam books analog only up to 32× / 16× / 44×. Details: [DCG findings](docs/X96_DCG_FINDINGS.md).
- **Pink after a lens switch:** GCam builds every camera's static metadata once at app start with the start lens's
  LMC data; fixed per lens in 448d.
- **Sensors / speed:** main and tele are 200 MP (16320×12256 / 16320×12288) read 2×2-binned to 50 MP; the UW 50 MP
  sensor runs 33 ms per frame, the HAL hands frames over in batches. A whole 50 MP shot: UW 2.7 s, main 2.25 s, tele 2.4 s.
- **In-sensor zoom on 50 MP:** not possible with `forceSensorMode` (the 50 MP path overrides it):
  [research note](research/x300u_isz_450/README.md).
- **Noise:** clean in practice (owner); calibration [parked](docs/X96_NOISE_PLAN.md).

## Credits

- **MSL** GCam mod by **Juhana**: its "lens restart mode" (re-initialising the running camera activity after clearing
  GCam's cached back-camera choice) is the idea behind X96's soft lens switch (builds 430–442), which changes lenses
  without killing the app, even while a photo is still processing. Thank you, Juhana.
- **Ray**, the camera app by **Jacob**: settings that change the picture live in the viewfinder are his idea. Our sliders
  (builds 533 and 534) follow Ray in the choice of the values, their order and the scale; the code is our own. Thank you, Jacob.

## Repository layout

| Path | Contents |
|---|---|
| [`docs/`](docs/) | **[RELEASES](docs/RELEASES.md)**, **[X96_534 handoff](docs/X96_534_HANDOFF.md)**, [515](docs/X96_515_HANDOFF.md) (brightness, dusk), [200 MP](docs/X96_513_HANDOFF.md) (dropped), [X9U](docs/X9U_HANDOFF.md), [X200U](docs/X200U_HANDOFF.md), [switch files](docs/OFF_FILES.md), [building](docs/BUILDING.md); older handoffs X96 423 to 451, DCG findings, noise plan (parked), vivo camera keys |
| `rebuild/` | the builds and the parents their scripts need: `X96_404` to `X96_534` (`X96_382`, `X96_383`: helpers), `X9U_006` to `X9U_029`, `X200U_V2_1`, `X200U_V3_0`; `PROBE200`: a small app of its own for questions about vivo's 200 MP frames |
| `research/` | `x300u_200mp`: measurements behind the 200 MP plan; `x300u_isz_450`: in-sensor zoom (dead end); `probes`: root-only, read-only tools (gain, DCG, crash watcher); `traces_2026-12-18`: raw DCG gain traces |
| `tools/` | dex reader, writer (`pysmali.py`: builds without apktool and JDK), class files to smali (`java2smali.py`) and checkers, reader for GCam's report in a photo (`gcam_shotlog`), noise analysis, settings file porter |
| `archive/` | everything superseded: old builds and handoffs, source zips, old probes, history. The full layout before the first cleanup is in the branch `archive-2026-12-18` |
