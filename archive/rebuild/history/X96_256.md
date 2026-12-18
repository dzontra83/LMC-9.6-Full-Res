# X96_256 — gentler luma NR on bright areas (faint marks kept); GR colour checked

Base: X96_255 (`../history/X96_255.md`). Owner 16:30: "build number 2 and 3" (2 = faint texture on bright surfaces,
3 = small GR-only colour difference). Night-NR speed: owner is OK with it, no further work.

## 2. Gentler luma NR on bright areas (native `x242_nr.glsl` / `x242gpu.inc`)

ER vs RawR (08:11, tele): our night NR wiped faint marks on bright surfaces that RawR kept. The X96_242 luma NLM
now runs at full strength up to luma 96 and fades to half strength at luma 192 and above (smoothstep). Shadows and
mid-tones, chroma NR, highlight fix and white balance are unchanged.
- Host check (Mesa): faint +2.5-level stripes on a luma-210 noisy patch: 2.54 in → 1.94 kept before, **2.25** now;
  the dark half of the same image is bit-identical. A little more grain stays on bright areas too.
- `Download/x96_nrbright256_off.txt` → 255 behaviour (read at every shot). Log: the GPU_NR line ends with
  `bright-area NR gentler` 1 / 0.
- `test_x242gl.py` 20/20.

## 3. GR-only colour difference: nothing to fix

GR3 / GR1 / ER sets at 16:11 and 16:12–13 (tele), compared per 4 × 4 tile against ER:
- second set: every tile within ±2 % (B/G and R/G); the phone's gains were the same in all three;
- first set: centre tiles within 1–3 %; the whole-image gap came from framing (the corner tiles show different content).
The dusk gap (15:58–15:59) came from the phone's own white balance at that moment (ER frames got red / blue gain 1.76
against 1.47–1.53), which GCam uses with LMC's Google AWB off. The owner sets warmth in the app.

## Build

- `python3 patch256.py helper_gen.py` (255 `5993dcd6eadc…` → `c5f1b9a8ad7f…`),
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_256.dex` → `f2816144f4b0…` (log line only).
- libx96cfa187 `0bb3477c8593…`; libtbin `03d68ab9c6f3…` (unchanged).
- `python3 sysz_run.py build_x96_256.py rebuilt_174.apk XENIUS_X96_256_UNSIGNED.apk`
  → SHA-256 0db650ea284f7df5619bd3a5ef485b8a6faa3895726767edcb6add0fd5529827 (unsigned).

## Owner test

Indoor / night shot of a bright surface with faint marks (the mug, a wall), with and without
`x96_nrbright256_off.txt`: the marks should stay, with a little more grain on the bright areas.
