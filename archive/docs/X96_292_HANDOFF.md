# Hand-off — X96_292 (2026-12-10)

**Latest APK: X96_292. Previous experimental fallback: X96_290; provisional device-tested baseline: X96_289.**
The latest phone log and two daylight JPEGs confirm that 292 starts, the Experimental switch works and the sampler produces data. They do not establish that a nonzero bright-area EV correction has been applied successfully on the phone. Keep the thresholds unchanged pending a genuinely overexposed scene.

## Continuation and source

Read [X96_290_HANDOFF.md](X96_290_HANDOFF.md) for the complete 282–290 history, build rules, native guard risks, imaging settings and regression plan. Read [CONSISTENCY_PLAN.md](CONSISTENCY_PLAN.md) for the longer-term goal. Source baseline remains `rebuild/X96_281`; original incremental patches for 282–290 are archived in `rebuild/X96_282-290`. Corrected 291–292 source is archived in [rebuild/X96_291-292](../rebuild/X96_291-292/). No APKs, DEX, native binaries, device logs, photos or signing keys committed.

| Build | Unsigned APK SHA-256 |
|---|---|
| 290 (exact parent) | `3d888ae996094ff01b1e7764e6657fcce394aa4cdd89a677c6ac45105ed3b560` |
| 291 (rejected, ART verification crash) | `9e54f7b29b059eaa2860fd1a8c3483325e3642c57e875935724dd5b25de4b418` |
| 292 | `066512167adfae2c554e86ddc48025e14c8598698e13c7401518d5b9edb48fa4` |

Exact rebuild (owner provides exact 290 APK; use absolute paths if outside the directory):
```sh
cd rebuild/X96_291-292
python3 build291.py XENIUS_X96_290_UNSIGNED.apk XENIUS_X96_292_UNSIGNED.apk
python3 test291.py
```
Requires clang, ld.lld and host C compiler. The builder and runtime log names remain 291. This source bundle builds the corrected 292, not the rejected 291. See its README for details. Host simulation is not Android ART validation.

## X96_291 feature (proposal 5d222b1)

- Independent Experimental switch `Bright-area EV (daylight, up to -0.5 EV) (291)`, off by default; marker `x96_bright291_on.txt`. Experimental change restarts camera. Existing highlight priority remains independent.
- Same every-eighth RAW16 viewfinder-frame hook as hp278. Sample four CFA positions in a 2x2 group at 8-pixel intervals; threshold code 688 (about 65% of usable 64–1023 range). Metric is sample count share, not a sky classifier. Invalid >1023 samples rejected. Legacy positive-stride clipping count unchanged; negative stride selects new sampler.
- Share <=20% gives zero, 20–50% ramps to -0.5 EV, >=50% clamps. Daylight gate 0 < VF ET×ISO <=2e9 ns·ISO; manual shutter excluded; 5 s freshness limit; rear IDs 3/4/5/9; 50 MP modes, ZSL and HDR+e via common AE return. Existing lens-specific EV curve is retained; the new term is additive. Intended routing host-tested, all lenses/modes not yet verified on phone.
- Hysteresis: upward correction immediate; falling correction needs three qualifying lower samples and >=3 s hold; ignore <2 percentage point declines except return to zero. Clear new state at camera open and Experimental change.
- Logs: `X96_291 bright-area share x1e5=`, `bright-area held x1e5=`, `bright-area EV x1000=`. Existing X96_230/231 EV log is the original curve, not necessarily the final combined value.
- Only classes5.dex and libtbin.so differ from 290. Preserve 290 loader guard, 289 UW RAW corrections, noise/sharpness, other exposure policies and all existing image processing.

## X96_292 crash hotfix

291 crashed at startup with ART VerifyError in acquire.hp278(Object), offset 0x104, v1 non-reference conflict. const-wide/16 v0,3000 overwrote v1 (properties map). Move constant to v2:v3, compare into v0, branch on v0. Four instruction words differ plus checksum/signature; all other APK entries unchanged from 291. Host sampler and 1152 emitted-bytecode routing simulations, hysteresis sequence and DEX/ZIP checks passed. 292 device log confirms launch and successful switch activation.

## Latest daylight evidence and decision

Owner log confirms switch enabled and sampler runs: 34 measurements reported, maximum share 5353/100000 (5.353%), most zero. No share reached 20%; no extra bright-area correction observed. Original main daylight offset -0.2 EV was therefore retained, not a positive determination of sufficient headroom by the new detector.

Two owner-provided 8192x6144 ISO50 JPEGs were acceptable to owner and reviewer:
| | ER | GR1 |
|---|---|---|
| shutter | 1/779 s | 1/1362 s |
| 99th percentile SDR brightness (8-bit) | 191 | 225 |
| pixels with any clipped RGB channel | 0% | 0.011% |

Cloud detail retained, no significant overblown sky; foreground already relatively dark. This is not a matched-exposure mode-consistency test; Ultra HDR gain-map display rendering may differ from SDR measurements. **Do not lower the threshold to 30–40% or strengthen the EV term yet.** Test sunny bright clouds and truly washed-out skies first, with matched compositions and switch off/on, record full log and original JPEGs. If problematic scenes fail to trigger, add multi-threshold diagnostic measurements before choosing a different threshold. Confirm nonzero applied term and actual exposure/brightness response across rear lenses, ZSL/HDR+e, and GR1/GR3/ER. Do not conflate bright-area with lamp clipping or the independent 290 lens-switch stability tests.

Maintain source-only commits and the existing credits. No new APK was built for this documentation/source archive update.
