# LMC 8.3 Full Res (Xenius 8.3) — obsolete

> **Obsolete.** This was the repository homepage until 2026-12-06. Development moved to the LMC 9.6 port; see the
> [current README](../README.md). The 8.3 builds (P-series, last P387) and their notes are kept here for reference.

GCam port **Xenius** (LMC 8.3, package `com.meitu.xenius135a01`) patched for the **vivo X300 Ultra**: 50 MP and 25 MP
photos from the native quad sensor mode through GCam's HDR+.

> **Continuing in a new chat?** Read [`HANDOFF.md`](HANDOFF_2026-12-04.md) first (current state). Per-build history:
> [`history/CHANGELOG.md`](../history/CHANGELOG.md).

## Active 9.6 track: X96_174 baseline -> X96_185 (2026-12-04)

Per the [2026-12-04 review](X96_REVIEW_2026-12-04.md) the baseline is **X96_174** (owner: works fine), not 184; the 175–184 ZSL replay direction is dropped and its proven pieces are ported one at a time. [rebuild/X96_174](../rebuild/X96_174/) reproduces the owner's 174 APK exactly (and 173 from it). [rebuild/X96_185](../rebuild/history/X96_185.md) = 174 + 179 same-request retry; [rebuild/X96_186](../rebuild/history/X96_186.md) = 185 + ZSL burst at GCam's own plan (owner: ZSL highlights fixed); [rebuild/X96_187](../rebuild/history/X96_187.md) = 186 + GR metering-frame CFA fix (device-confirmed); [rebuild/X96_188](../rebuild/history/X96_188.md) = 187 + ZSL plan up to 2x viewfinder; [rebuild/X96_189](../rebuild/history/X96_189.md) = 188 + real Bento ultrashort frame in 50 MP ZSL (device: slot timing wrong); [rebuild/X96_190](../rebuild/history/X96_190.md) = 189 with the Bento slot fixed (device-confirmed); [rebuild/X96_191](../rebuild/history/X96_191.md) = 190 + Bento 16x + opt-in preview pause (device-tested); [rebuild/X96_192](../rebuild/history/X96_192.md) = 191 + opt-in GCam Bento force + 182 physical TCR + 184 sharpness fix (force device-confirmed); [rebuild/X96_193](../rebuild/history/X96_193.md) = 192 with the force ON by default in ZSL (broke ER/SR); [rebuild/X96_194](../rebuild/history/X96_194.md) = 193 with force + physical TCR in GR only (device-OK); [rebuild/X96_195](../rebuild/history/X96_195.md) = 194 + pink highlight fix after forced Bento (195B device: rim left); [rebuild/X96_196](../rebuild/history/X96_196.md) = wider/stronger pink fix (device: still pink, dropped); [rebuild/X96_197](../rebuild/history/X96_197.md) = 194 with GCam's own ultrashort under forced Bento (16x opt-in), device-OK; [rebuild/X96_198](../rebuild/history/X96_198.md) = 197 + blown-in-every-frame rule (no effect: 0 px, dropped); [rebuild/X96_199](../rebuild/history/X96_199.md) = 197 + ZSL burst without wasted captures, device-OK; [rebuild/X96_200](../rebuild/history/X96_200.md) = 199 + shadow curve on capture-time mode, current; [rebuild/X96_201](../rebuild/history/X96_201.md) = 200 + opt-in Bento force for ER/SR ZSL (test: bad, keep off); [rebuild/X96_202](../rebuild/history/X96_202.md) = 201 + opt-in ER/SR ZSL exposure x0.6 (device: nice); [rebuild/X96_203](../rebuild/history/X96_203.md) = x0.6 on by default; [rebuild/X96_204](../rebuild/history/X96_204.md) = 203 + manual ISO in manual-SS shots (device-OK); [rebuild/X96_205](../rebuild/history/X96_205.md) = 204 + real gyro for GCam motion + tele gain cap (device: tele ZSL too dark); [rebuild/X96_206](../rebuild/history/X96_206.md) = 205 with the tele cap opt-in; [rebuild/X96_207](../rebuild/history/X96_207.md) = 206 + dark ZSL ET instead of unreachable ISO; [rebuild/X96_208](../rebuild/history/X96_208.md) = 207 + tele burst focus locked at the viewfinder focus; [rebuild/X96_209](../rebuild/history/X96_209.md) = 208 + per-lens analog ISO ceilings (tele 800 / main 1600) in ZSL and HDR+E + main hot-pixel fix; [rebuild/X96_210](../rebuild/history/X96_210.md) = 209 + UW GR ZSL pacing fix + quad hot-pixel pass before ER; [rebuild/X96_211](../rebuild/history/X96_211.md) = 210 + stock noise model for dark ZSL; [rebuild/X96_212](../rebuild/history/X96_212.md) = 211 + Ray-style night: hard ISO 800 main/tele, final-RGB chroma NR, clipped-highlight pink fix, hot pixels above black; [rebuild/X96_213](../rebuild/history/X96_213.md) = 212 + shadow magenta drift fix + RAW black-level/defect probe; [rebuild/X96_214](../rebuild/history/X96_214.md) = 213 + opt-in RAW dump + 211 exposure restored; [rebuild/X96_215](../rebuild/history/X96_215.md) = 214 + dark-ZSL fixes + tele GR edge fill; [rebuild/X96_216](../rebuild/history/X96_216.md) = 215 + main-camera edge fill (ER/SR/GR strips); [rebuild/X96_217](../rebuild/history/X96_217.md) = 216 + GR1 quad-corrected Sabre + stuck-pair repair + GR3 + mode list; [rebuild/X96_218](../rebuild/history/X96_218.md) = 217 + GR1 merge with 5x5 quad support and edge-following kernel (device: works); [rebuild/X96_219](../rebuild/history/X96_219.md) = 218 + GR1 green-guided colour (false colour -55%), white-point / MTK-fix diagnostics, per-ISO GR1 sharpness (default since rev 2); [rebuild/X96_220](../rebuild/history/X96_220.md) = GR1 with the Sabre MTK fix off (test: black picture, merge 1 needs the fix, dropped); [rebuild/X96_221](../rebuild/history/X96_221.md) = 219 rev 2 + 30-frame HDR+e in GR1 / GR3 (test: ZSL above 20 frames stalls); [rebuild/X96_222](../rebuild/history/X96_222.md) = 221 with GR HDR+e and ZSL frame counts from LMC's settings (ZSL above 20 gets on-demand 50 MP frames, device-OK); [rebuild/X96_223](../rebuild/history/X96_223.md) = 222 + (rev 2) shots in a row keep the previous shot's frames for its late requests + tele HDR+e burst to the plan, device-OK; [rebuild/history/X96_224.md](../rebuild/history/X96_224.md) = 223 rev 2 + quieter per-frame log + RAW probe opt-in + reader pump + checked build, device-OK; [rebuild/history/X96_225.md](../rebuild/history/X96_225.md) = 224 + log level button (Light / Full / Off) in the mode list; [rebuild/history/X96_226.md](../rebuild/history/X96_226.md) = 225 + tele dark continuous-picture AF + 12 fps floor (device: worse, reverted); [rebuild/history/X96_227.md](../rebuild/history/X96_227.md) = 225 AF + dark mode waits for a running tap-focus scan; [rebuild/history/X96_228.md](../rebuild/history/X96_228.md) = 227 + dark viewfinder one-shot centre AF sweep (device: dropped); [rebuild/history/X96_229.md](../rebuild/history/X96_229.md) = 227 + stock GCam AF on the tele in the dark; [rebuild/history/X96_230.md](../rebuild/history/X96_230.md) = 229 + main camera ZSL EV offset by scene light (−0.2 daylight, −0.7 lit night, 0 no light); [rebuild/history/X96_231.md](../rebuild/history/X96_231.md) = 230 + tele ZSL EV offset; [rebuild/history/X96_232.md](../rebuild/history/X96_232.md) = tele offset −0.1 bright light, 0 indoor, −0.3 lit outdoor night; [rebuild/history/X96_233.md](../rebuild/history/X96_233.md) = tele indoor 0 up to 4e10, −0.3 from 6e10; [rebuild/history/X96_234.md](../rebuild/history/X96_234.md) = main ZSL −0.2 daylight, −0.5 indoor, −0.7 lit outdoor night, 0 no light (tele as in 233); [rebuild/history/X96_235.md](../rebuild/history/X96_235.md) = 234 + GCam GL processing contexts at low GPU priority (GR1 viewfinder stutter); [rebuild/history/X96_236.md](../rebuild/history/X96_236.md) = 235 + GR1 quad merge reads GCam maps at true cell centres, colour fit only for trusted frames (no benefit shown yet); [rebuild/history/X96_237.md](../rebuild/history/X96_237.md) = 236 without the scene-light EV offset in manual-shutter shots; [rebuild/history/X96_238.md](../rebuild/history/X96_238.md) = 237 + manual-shutter shots at the ISO of GCam's manual frame (device-OK); [rebuild/history/X96_239.md](../rebuild/history/X96_239.md) = 238 + GCam's large off-screen draws split into short GPU jobs (device: smooth); [rebuild/history/X96_240.md](../rebuild/history/X96_240.md) = 239 + GR1 diagnosis (Sabre draw capture, component markers, source dump; device: our guide causes the streaks); [rebuild/history/X96_241.md](../rebuild/history/X96_241.md) = 240 with GCam's guide in GR1; [rebuild/history/X96_242.md](../rebuild/history/X96_242.md) = 241 + GPU night denoise (device-confirmed); [rebuild/history/X96_243.md](../rebuild/history/X96_243.md) = 242 + daylight noise model for HDR+e; [rebuild/history/X96_244.md](../rebuild/history/X96_244.md) = 243 + neutral dark whites option; [rebuild/history/X96_245.md](../rebuild/history/X96_245.md) = 244 + highlight stretch with a shoulder; [rebuild/history/X96_246.md](../rebuild/history/X96_246.md) = 245 + smooth gate for neutral dark whites; [rebuild/history/X96_247.md](../rebuild/history/X96_247.md) = 246 + white balance towards neutral (device: dark areas purple); [rebuild/history/X96_248.md](../rebuild/history/X96_248.md) = 247 with the white balance measured and applied locally (device: strong best, dim left marble still pink); [rebuild/history/X96_249.md](../rebuild/history/X96_249.md) = 248 with dim areas measured too (device-confirmed, strong best); [rebuild/history/X96_250.md](../rebuild/history/X96_250.md) = 249 with strong WB by default in really low light without a light source (device-checked); [rebuild/history/X96_251.md](../rebuild/history/X96_251.md) = 250 + opt-in ER remosaic on the GPU (libtbin rebuilt from the X96_136 sources; rev 2: auto WB on viewfinder ET × ISO, device: much better); [rebuild/history/X96_252.md](../rebuild/history/X96_252.md) = 251 rev 2 with the GPU remosaic on by default; [rebuild/X96_253](../rebuild/X96_253/) = 252 + ER per-shot passes on all worker threads (same output), current. Older build folders were removed from the tree with 224 (READMEs in rebuild/history/, full old tree at commit 30748ae (last commit before the cleanup; tag archive-pre-224 is local only, the push of tags is refused here)). 188 device-OK. Requires the exact owner-supplied 174 APK; no APKs committed. **Latest handoff: [X96_240](X96_240_HANDOFF.md) (top sections: 250 … 241).** Historical: [X96_184 handoff](X96_184_HANDOFF.md), [X96_173 handoff](X96_173_HANDOFF.md).

## Current build: P387 (Xenius 8.3)

`rebuild/P387/build_p387.py` on top of `XENIUS_P174B_UNSIGNED.apk` (not in the repo). Output is unsigned.

```bash
cd rebuild/P387
export PYTHONPATH=../../tools/dex
BRM=1 OISB=off SETTLE=200 SETTLEN=500 python3 build_p387.py XENIUS_P174B_UNSIGNED.apk XENIUS_P387_UNSIGNED.apk
```
Add `TBLOG=1` for the log build (`merge.txt`). File list: [`rebuild/P387/README.md`](../rebuild/P387/README.md).

| What | |
|---|---|
| RES button | **12 / 50 / 25 MP**; 25 MP ER = burst remosaic of the 50 MP frames, demosaic + Lanczos-3 + remosaic |
| Remosaic button | **ER** (Ed's RawR Detail) <-> **SR** (vivo's own remosaic); tag in the file name (`IMG_<date>_ER_J83.jpg`) |
| ZSL 50 MP | starts at shutter touch-down, frames remosaiced as they arrive, GCam merges them; exposure matched to GCam's target |
| HDR+ enhanced 50 MP | frames at GCam's planned exposure, reported gain lifts the merge to GCam's plan; 12 in flight, no gaps |
| HDR+ enhanced 12 MP | stock, all requested frames (10 / 15 / 20) |
| Background | GCam's background process reaper is off, so a shot finishes when the app is left |
| Focus | continuous **video** AF, fixed centre AF region |
| Settings | Advanced > **Disable face detection**; one settings profile per mode in `/LMC8.3/XML/auto/` |
| XML loader | top-bar folder button (LMC's Aperture slot): lists `/LMC8.3/XML` newest first, one tap loads + restarts |
| Shutter | GCam's progress ring sweeps during the 50 / 25 MP burst |

`tools/hdrp_decode.py IMG.jpg [--full]` decodes the HDR+ makernote. Shared dex tooling: `tools/dex/`.

## Historical track: X96_090 on LMC 9.6

`rebuild/X96_090/build_x96_090.py` on top of `LMC9_6_Release_1_Fix2_Snapcam.apk` (not in the repo; uses `rebuild/P352`,
`P149A`, `P149B`, `P163`, `tools/dex`). Notes: [`rebuild/HANDOFF.md`](../rebuild/HANDOFF.md).

## Repository layout

| Path | |
|---|---|
| `rebuild/P387` | current 8.3 build (libtbin: `-DBRM=1 -DPM_COPYONLY=0`) |
| `rebuild/P386` | P387 without the calibrated noise model |
| `rebuild/P385` | burst remosaic experiment (50 MP variants) |
| `rebuild/P384` | P384E (before the burst remosaic) |
| `rebuild/P383` | cleanup baseline (= P382C) |
| `rebuild/X96_187` | 9.6: 186 + GR metering fix (current, not device-tested) |
| `rebuild/X96_186` | 9.6: 185 + ZSL at GCam's plan (owner-tested) |
| `rebuild/X96_185` | 9.6: 174 + 179 retry |
| `rebuild/X96_174` | 9.6 baseline (owner-tested), exact 173 <-> 174 chain |
| `rebuild/X96_184` | 9.6 diagnostic build (175–184 direction, dropped; source for ports) |
| `rebuild/X96_173` | historical 9.6 checkpoint (172 device-tested fallback) |
| `rebuild/X96_090` | historical 9.6 build |
| `rebuild/P149A`, `P149B`, `P163`, `P352` | modules imported by X96_090 |
| `rebuild/P151K13` | verified K2 -> K13 rebuild (see below) |
| `tools/` | dex tooling, makernote decoder, analysis scripts |
| `history/` | changelog, older build notes, checkpoint through P151K13 |

All older `rebuild/` folders (P148 … P382, X96_001 … X96_089) were removed on 2026-11-29; they remain in git history.

## Credits

- **Ed (RawR)** — with his permission:
  - the **ER Detail remosaic**: a C port of RawR's `CfaRemosaic` (`rebuild/P387/quad.c`), GPL-3.0
    (`rebuild/P387/LICENSE-RAWR`); because of it `libtbin` is GPL-3.0;
  - the **tone**: the RAWR NTRL tone curve values used for the LMC Manual curve;
  - ideas: the shutter progress ring, darker exposure in dim scenes (night key), burst focus lock and noise handling.
- **Ray** — the idea of capping handheld frames at 1/50 s while ISO stays low (implementation written here).
- **Google** — HDR+ (Hasinoff et al. 2016): the published ideas of tile alignment and frequency-domain robust merging,
  implemented from scratch here.
- **Written for this project** — everything else: the burst pre-merge, noise measurement, 25 MP downscale, UW quad
  correction, own AE meter, XML loader, exposure / AF / face-detection controls, and all the dex patching.
- **Google GCam** and **LMC 8.3** (Xenius port) — the app this all runs in.

## Previous checkpoint: P151K13 (2026-11-19)

See [development checkpoint](../history/through-P151K13/CHECKPOINT.md), [historical test notes](../history/through-P151K13/notes/), and [the complete source bundle index](../history/through-P151K13/SOURCE_BUNDLE_INDEX.md).

Earlier P25–P31 source archives and GitHub Actions workflows remain as originally committed.

**Source backup:** All 184 source ZIPs after P31 through P151K13 are archived byte-for-byte in `source-archives/through-P151K13/`. The signed 84.95 MB P151K13 APK is not in GitHub; its SHA-256 is documented.

## Rebuild P151K13 from P151K2

See [the verified K2-to-K13 DEX patch and rebuild script](../rebuild/P151K13/README.md). The script's reconstructed APK ZIP contents match K13, but the rebuilt APK must be signed separately.
