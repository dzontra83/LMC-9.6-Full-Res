# Handoff — X96_382 (16 December 2026, 11:05)

Continues [X96_378_HANDOFF](X96_378_HANDOFF.md) (read that for process, rules, tools, other phone lines).

## Current X300U build: **X96_382** (device-tested 11:05, log 73753165)
APK `4adc21c9a9f386e741ace80757b9c7efa43d53daee108348921d9bf4c0c05cc0` (unsigned). Chain from 378:

| Build | Change | Off / switch |
|---|---|---|
| **382** | 12 MP RAW highlight clip (all lenses): clipped 2×2 cells neutral after WB, native `libx96hl382.so`; final-RGB pink-highlight check (acts only if enough pink found) | `x96_hlclip382_off.txt`, `x96_hlrgb382_off.txt` |
| 381 | Main 50 MP HDR+e −0.3 EV via GCam's exposure value (AeShotParams site, like the 281 lamp −1.3) | `x96_mainev381_off.txt` |
| 380 | *Dropped* — frame-gain ×1.23 did not darken (GCam re-meters on the base frame) | — |
| 379 | Tele 50 MP HDR+e low light: GCam's frame gain ×0.55 → lifts GCam's brightening cap (ET 80 ms × max_overall_gain 102), ≈ +0.85 EV; DCG tele Sabre Brightness 1.75 | `x96_tele50379_off.txt`, `x96_dcgtele379_off.txt` |

Device result 382: native loaded (no UnsatisfiedLink / crash), `X96_382 RAW highlight clip cells=727320 clip=8696 cam=3`
on the sun; the final-RGB check found only 172–450 candidate pixels (too few → no change). Sun cores now warm white
(≈253/242/224) instead of pink (252/236/234). Owner's 4 test shots (HDR+e / ZSL, Disable Digital ISO Gain off / on):
same brightness (luma 107–109).

## Findings of 16 Dec (keep)
- **50 MP frames are 80 ms in GCam's metadata.** X96_148/103 keep GCam's own still ET (e.g. 80 ms) and scale the gain so
  ET×ISO matches the real 50 MP frame (e.g. 200 ms ISO 800). GCam caps post-gain at ET × max_overall_gain (102) → tele
  night was "45% darker than intended" (GCam's own report). Raising the gain GCam sees does **not** darken normal
  shots (GCam re-meters); for EV use the AeShotParams site (381).
- **DCG ISO is ~8× inflated** vs normal mode (light-equivalent ISO ≈ DCG ISO / 8; e.g. 2726 ≈ 390). GCam therefore
  rates DCG scenes ~8× darker (lux) → darker, warmer night rendering. 50 MP vs DCG look similar at equal total light.
- **Main DCG post-RAW boost 200** (driver, ignores X96_348's request) is applied by GCam as RAW gain ("post-raw gain 2.00")
  → lost a stop of highlights. Fix = LMC per-lens **Disable Digital ISO Gain** on for main in the DCG XML.
- **DCG white level:** main clips at **8696** at every ISO (400–3200, 331 measured); XML white **8650** (below the clip);
  tele clip 16382 → XML 16300. GCam's second FinishRaw black (e.g. 1936.5 = 1022.5 × 16383/8650) reveals the white used.
- **Green clips first** (sun frame: ~3,700 green vs 180 R / 290 B samples at the clip); Sabre `green_clipping_point =
  inf` → pink burnt highlights. LMC "Sabre Highlight" (Photo Processing → Library Settings → Sabre) has no effect. → 382.
- The phone ran **X96_374** on the 08:00 shots (marker line) — always check the marker first.
- `tools/gcam_shotlog` was the key tool all day (black, white, lux, plan, clamps, post-raw gain, WB).

## How 382's native is attached (pattern for future native work)
New freestanding lib (no imports, syscalls only); `JNI_OnLoad` **RegisterNatives** on two native methods the app no
longer calls (`TemporalBinning$N.c(ByteBuffer,III)I`, `N.n(II)V`) — classes5 cannot get new method ids. Dex sets
property `X96HL382='-'` before `System.loadLibrary("x96hl382")`, `'1'` after; natives only called on `'1'`. Packed args:
mode in bits 24–30 of the 3rd int (1 RAW, 2 RGB, 3 last clip). Source + host test in `rebuild/X96_382/native/`.

## Owner settings now (XML, no build)
DCG XML: main white 8650, tele/TC 16300, Disable Digital ISO Gain **on** for main; sharpness via Main Sharpening
Coefficient (DCG main 0.375, 50 MP 0.75, tele 0.75); Sabre Highlight = Default. Motion profile: re-pick the library
in each copied profile.

## Open
0. **AF under lamps (next: X96_383)** — full analysis and plan in [AF_HANDOFF_2026-12-16](AF_HANDOFF_2026-12-16.md).
1. Watch 382 for: viewfinder smoothness with the sun in view; coloured lamp cores going white (`x96_hlclip382_off.txt`).
2. UW / TC DCG clip levels not measured (382 detects per frame; check `X96_382 … clip=` for cam 4 / 9).
3. Main 50 MP vs DCG main colour (DCG warmer) — owner sets WB in XML.
4. Possible later: real 50 MP ET in GCam metadata instead of the gain trick (379); X9U port of 371–382.
