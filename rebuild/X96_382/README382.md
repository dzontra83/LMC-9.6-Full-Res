# X96_382 — 12 MP highlight clip (no more pink burnt-out sun / sky) + automatic final-picture check

Exact parent: **X96_381** (`dd6b94ee…d234`). Changes: `classes5.dex` (`acquire.apply`, `acquire.hp278`, `acquire.rg`,
startup marker) and a new native library `lib/arm64-v8a/libx96hl382.so` (`native/hl382.c`, original code, no imports).
Includes 375, 378, 379, 381.

## Why (owner 16 Dec 10:29–10:48, logs f1e73ad6 / afc512a2 / 6d106229)
DCG main against the sun: the burnt-out sun and sky come out pink / salmon (brightest pixels R 252, G 236, B 234). The RAW
shows why: **green clips first** — per sun frame ~3,700 green samples at the clip (8696) against 180 red / 290 blue;
the clip is the same at ISO 400 and ISO 1400–3200. GCam's Sabre merge is told `green_clipping_point = inf` (X96_240
capture), so clipped areas keep the white-balance ratio (R ×2.2, B ×1.6, G ×1) and turn pink. White level 8650 and
Disable Digital ISO Gain (main) are right but cannot fix this; LMC's Sabre Highlight (0.5 / Default / 2.0) changed nothing.

## 1. RAW highlight clip — every 12 MP RAW frame, all lenses (off: `x96_hlclip382_off.txt`)
`acquire.hp278` sees every RAW frame GCam receives (ZSL ring and HDR+e). For 12 MP (not 50 MP) RAW_SENSOR frames:
- `apply` keeps the latest result's `COLOR_CORRECTION_GAINS` (property `X96WB382`); hp278 turns them into R/G and B/G.
- Native mode 1 (`hl_raw`): finds the frame's clip level (highest sample with ≥ 8 samples at it in a quarter-row
  sample, ≥ 6000 above black for 14-bit DCG / ≥ 700 for 10-bit; black from the floor: 1024 or 64). Nothing clipped →
  nothing changes. Else every 2×2 RGGB cell with a sample at the clip becomes neutral white after white balance:
  G = clip, R = black + (clip − black) / (R/G), B = black + (clip − black) / (B/G) — the standard "clip highlights" of
  RAW converters. Cells below the clip are untouched. The buffer must not be read-only (Java) and its mapping must be
  writable (`/proc/self/maps`, native), else nothing is written.
- Log at most every 2 s: `X96_382 RAW highlight clip cells=… clip=… cam=…`.

## 2. Final-picture check — 12 MP (off: `x96_hlrgb382_off.txt`)
`acquire.rg` (GCam's finished RGB, before crg212) calls native mode 2 (`hl_rgb`): it counts bright, nearly neutral
pixels where green is clearly below red or blue (pink / salmon highlight: max ≥ 245, min ≥ 200, spread ≤ 40, R−G ≥ 8
or B−G ≥ 6). Only if there are at least 0.025 % of the frame (min 200) does it fix: such pixels (max ≥ 230, min ≥ 190,
spread ≤ 48, green low) get their lower channels lifted towards the highest one, weighted by brightness → white.
Warm lamps (spread > 48), greenish / cream whites and everything below 190 are not touched.
Log per shot: `X96_382 RGB highlight check (changed, <0 = found too few)=N` (negative = check found only that many).

## How the native is attached
`libx96hl382.so` `JNI_OnLoad` registers `TemporalBinning$N.c(ByteBuffer,III)I` and `TemporalBinning$N.n(II)V` — both
declared native and unused by the app (libtbin exports them; explicit registration wins). If registration fails,
JNI_OnLoad returns JNI_ERR and `System.loadLibrary` throws; the app sets `X96HL382 = '-'` before loading and `'1'` only
after it returns, and calls the natives only on `'1'`. Mode 3 returns the last clip level (log).

## Build and checks
```sh
cd native && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared \
  -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96hl382.so -Wl,-z,now -Wl,--hash-style=both \
  -Wl,-z,max-page-size=16384 -s -o ../libx96hl382.so hl382.c       # 4864 bytes, only JNI_OnLoad exported, no imports
cd .. && python3 build382.py XENIUS_X96_381_UNSIGNED.apk XENIUS_X96_382_UNSIGNED.apk
```
- Host test `native/test_hl382.c` (gcc, syscalls stubbed): clipped disc → ~70,900 cells, neutral after WB within
  rounding; unclipped pixels untouched; unclipped frame and a single hot sample → 0; capacity guard; 10-bit frame;
  RGB: pink highlight → 252/252/252, warm lamp / greenish white / midtones untouched, tiny pink area → no action.
- tyck / outsck / dexlayck / refck: 0 problems (247 methods); every other method equal after string remapping;
  branches land on instructions; all three insertions inside their method's catch-all try; disassembly read.
- APK: every original entry byte-equal, `libx96hl382.so` stored and 16 KB aligned, CRC PASS (2565 entries).
- classes5 SHA256 `e7348c62761aa0c527f21547bc90f67bb050d9ef63f94b2e31e2a2988a32fd11`
- APK SHA256 `4adc21c9a9f386e741ace80757b9c7efa43d53daee108348921d9bf4c0c05cc0` (unsigned)

## Test
DCG, every lens, the sun / bright sky / lamps, ZSL and HDR+e. Expect `X96_382 RAW highlight clip` lines while clipped
areas are in view and white instead of pink. Watch: viewfinder smoothness with the sun in view (each clipped ZSL frame
gets one extra pass, a few ms), and whether genuinely coloured lamps now go white at their core.
