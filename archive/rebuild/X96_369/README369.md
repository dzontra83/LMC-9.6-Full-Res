# X96_369 — Bento only with merge 3; tele ZSL −0.3 EV indoors

Exact parent: **X96_368** (`0020a20b…cc85`, classes5 `7a06250e…9b07`). Only `classes5.dex` changes (`bento192`,
`evt231`; `run` only for the startup marker). Both changes are **on by default**; each has an off file in `Download/`.

Owner 15 Dec 12:02: "Build them, and put -0.3ev on tele also" — the two Bento fixes of the
[DCG audit](../../docs/DCG_AUDIT_2026-12-15.md) and −0.3 EV for the tele indoors (the two "too bright" tele shots
of 10:31, see [README368](../X96_368/README368.md)).

## 1. Bento only where it works (off: `x96_bento369_off.txt`)

The tester's overblown night shot was GCam's Bento (one ultrashort frame + the F16 finish) on a **Sabre** merge.
Bento is only known to work with merge 3 (50 MP GR3, X96_193); with Sabre it blew out (tester 12 MP DCG, our 217 rev 2
GR1, 202 ER / SR). `bento192` (ZSL ShotParams, runs after GCam's and LMC's own Bento / merge settings) now:

| ZSL shot | Merge | Bento |
|---|---|---|
| 50 MP GR3 | 3 (forced) | forced on, as before |
| 50 MP GR1 | 1 (merge217) | **off** (still forced with `x96_gr1_bento217_on.txt`) |
| 50 MP ER / SR, 12 MP (any stream) | lens `pref_merge_key` 0 Wiener / 1 Sabre / 2 Spatial Bayer | **off** |
| same | −1 Default / 3 Spatial RGB / 4 Auto | GCam's own, untouched |

- (a) Forcing only in 50 MP: before, a GR3 stream setting forced Bento in 12 MP too, where merge 3 is not forced
  (LMC's merge there is the lens setting) → every 12 MP ZSL shot with Sabre had forced Bento.
- (b) Off = `bento_enabled` false and `bento_force_apply` false: no ultrashort, no F16 override.
- HDR+e unchanged; `x96_bento_force_off193.txt` still means "leave GCam's Bento setting alone".
- Log: `X96_369 Bento off for this ZSL shot: merge 1 (…)`. Inside bento192's try: an exception keeps GCam's setting.

## 2. Tele ZSL −0.3 EV indoors (off: the existing `x96_teleev231_off.txt`)

The tele offset (`evt231`, the 233 curve) gave rooms 0 and the 10:31 room (meter 4.1e10 / 4.5e10) −0.02 / −0.09.
Now like the main camera's indoor −0.3:

| Tele viewfinder T (ns × ISO) | Scene | 368 | **369** |
|---|---|---|---|
| ≤ 2e9 | daylight | −0.1 | −0.1 |
| 2e9 … 1e10 | bright indoor | −0.1 → 0 | −0.1 → −0.3 |
| 1e10 … 4e10 | indoor (rooms 2.3e10–3.6e10) | 0 | **−0.3** |
| 4e10 … 6e10 | dim indoor (10:31 shots) / darkest lit streets | 0 → −0.3 | **−0.3** |
| 6e10 … 2.5e11 | lit outdoor night | −0.3 | −0.3 |
| 2.5e11 … 7e11 | darker | −0.3 → 0 | −0.3 → 0 |
| ≥ 7e11 | no light | 0 | 0 |

Ramps 0.29 and 0.67 EV per decade × the viewfinder's ~0.22 decade per EV = loop gain 0.06 / 0.15: no flip-flop.
GCam keeps the offset in 1/6 EV steps (EXIF shows −1/3). Main camera (−0.2 daylight, −0.3 indoor and lit night),
teleconverter (9), UW, front and HDR+e unchanged. The slider still adds on top.

## Test

1. Tele indoors, ZSL, like the 10:31 shots: darker by ~1/3 EV; log `X96_230/231 ZSL EV offset (main 3 / tele 5)
   x100=-30`.
2. Night ZSL with lamps / bright highlights on main (Sabre lens setting, 12 MP and 50 MP GR1): no blown-out frames,
   log `X96_369 Bento off …`. GR3 50 MP: Bento still forced (`X96_192 BENTO_FORCE`).
3. Tele first shots (368) as before. Send `x96.txt`.

## Build and checks

`python3 build369.py XENIUS_X96_368_UNSIGNED.apk XENIUS_X96_369_UNSIGNED.apk`
- Asserts the original instructions at every changed spot (bento192 insertion, all five evt231 constants);
  only bento192, evt231 and the startup marker differ; branches on instructions; APK byte equality / alignment.
- `test369.py`: 40 checks on the built instructions in a small Dalvik interpreter (Bento: every row of the table,
  opt-in, off193, HDR+e, off file = 368, per-lens key; tele curve at 12 meters incl. the 10:31 ones, mid-ramps,
  continuity over 8.5–13 decades; 368's first-shot cap still in place). Fails on 368 as expected.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); disassembly of both methods read.
- classes5 SHA256 `2cab020db5db13ffc8e0183b14e221b169bc5cacda68318371a4de76d292447f`
- APK SHA256 `220466f7dc26b848281014537871fd9062fb9dea430e5488d0a1e06b93488272`
- Sign with `apksigner … --alignment-preserved true`.
