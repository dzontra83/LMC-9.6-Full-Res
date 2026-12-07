# X96_254 — GR1 ZSL: longer shutter, lower ISO, same brightness (less noise)

Base: X96_253 rev 4 (`../history/X96_253.md`: ER per-shot passes on all worker threads, GPU warm-up, 256-row GPU
bands, `MADV_FREE` on returned buffers). Native libs unchanged from 253 rev 4; only the helper DEX changes.

## Why (owner 09:29, foggy daylight, GR1 / GR3 vs Ray)

Fine grain in flat areas (luma high-pass std, 10th percentile of 64 × 64 blocks per brightness band):

| Shot | Exposure | Luma grain | Chroma |
|---|---|---|---|
| GR1 09:08 | 1/125 s ISO 144 | 2.1–3.1 | 0.01–0.26 |
| GR3 09:07 | 1/125 s ISO 163 | 1.35–2.1 | 0.02–0.26 |
| Ray 09:05 / 09:06 | 1/64 s ISO 50 | 0.3–1.2 | 0.26–0.39 |
| GR1 08:41 | 1/87 s ISO 296 | 2.1–2.7 | 0.06–0.22 |
| Ray 08:39 / 08:40 | 1/23 s ISO 50, 1/50 s ISO 113 | 0.3–0.9 | 0–0.25 |

GR1 ZSL runs at GCam's plan (186) with a short shutter; Ray gets 2–4× more light per frame at about the same
ET × ISO. Owner 09:34: "Do A" (longer shutter, lower ISO, same brightness).

## Change (helper only, `patch254.py`)

`balET254` / `balISO254` wrap `balET212` / `balISO212` (209 inside) at the two ZSL exposure sites (174 viewfinder
policy, 186 plan). HDR+E is unchanged. After 212 / 209, for ZSL on the main camera (`X96ID` 3) in GR1
(`quick_save` 3), no manual shutter, ISO above 50:

- newET = min(33.3 ms, ET × ISO / 50); if newET > ET: ET = newET, ISO = ET × ISO / newET (≥ 50).
- ET × ISO is unchanged: same brightness, same clipping. Frames already at ≥ 33.3 ms (dim light, night) are unchanged.
- Examples: 1/125 s ISO 144 → 23 ms ISO 50; 1/87 s ISO 296 → 33.3 ms ISO 102; indoor 20 ms ISO 400 → 33.3 ms ISO 240.
- `Download/x96_zslslow254_off.txt` → 253 behaviour. Log: `X96_254 GR1 ZSL longer shutter ET=… ISO=… -> ET=… ISO=…`.
- Trade-off: moving people, cars and branches blur more within a frame; the burst takes longer to capture
  (20 frames × 33 ms ≈ 0.7 s instead of ≈ 0.2 s). GR3, ER, SR, tele and HDR+E are not changed.

## Tests

- `test_254.py` 15/15 (host Dalvik interpreter: the rule, the 33.3 ms cap, ISO floor, night untouched with 209 still
  applied, ER / SR / GR3 / tele / HDR+E / manual / off marker unchanged).
- `test_209` 12, `test_237` 56, `test_241` 15, `test_243` 8, `test_245` 5 pass on the new DEX; `tyck` / `refck`
  211 methods, 0 problems. (`test_250` fails the same way on 253's DEX: superseded by 251's vfET × ISO rule.)

## Build

- `python3 patch254.py helper_gen.py` (253 `a942cbc2d866…` → `a5c3bb3d2eb8…`), then
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_254.dex` → `05e204c87cc5…`.
- libtbin `03d68ab9c6f3…`, libx96cfa187 `4ff0b2106f4a…` (253 rev 4; commands in `../history/X96_253.md`).
- `python3 sysz_run.py build_x96_254.py rebuilt_174.apk XENIUS_X96_254_UNSIGNED.apk`
  → SHA-256 c463e9201b89ce460120fda9859749ae5508f15b843f6c6ba9b86f3ef011431f (unsigned).

## Owner test

GR1 in daylight, same scene as Ray. The log should show `X96_254 GR1 ZSL longer shutter …`; EXIF should read about
1/43–1/30 s at ISO 50–100. Compare grain with Ray and with GR3; check moving things for blur.

## Owner results (2026-12-07)

- 15:08: GR1 ZSL longer shutter "good".
- 15:39: quick second ER shot while the first is still processing (253 rev 4 memory fix, in this build) "Works": no
  camera restart.
