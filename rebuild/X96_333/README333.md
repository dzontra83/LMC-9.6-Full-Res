# X96_333 — opt-in lamp plateau fix on GCam's final RGB (12 MP)

Exact parent: X96_332 (`34b8a73a…f15b4`). Changes: `lib/arm64-v8a/libx96cfa187.so` (patched in place, X96_311 method)
and classes5 `acquire.crg212` (+ marker). Switch: `Download/x96_lamp333_on.txt`. Nothing changes without it.

## Why
Owner 2026-12-12: wall-lamp spots in 12 MP look awful, DCG and normal alike; HDR+e worse. The RAW is clipped there
(331: thousands of samples at 8696 / 16382), and GCam renders the clipped area as one flat patch below white with a
lavender cast (HDR+e shot: 86 k px at 216 / 204 / 221, green lowest by 13–18). AE compensation (332) cannot help at
night (sensor at its limit) and hardly indoors (driver trades ET for ISO); GCam's plan (HDR+e) did not help either.
329's pink-highlight fix (212) only runs in 50 MP and expects clipped areas near 255, so it never touches these.

## What
- **Native** `native/c333.c` (`x333_run`, integer only, no allocation, no libc):
  1. luma histogram (every 2nd pixel / row) of near-neutral and clipped-lavender pixels (colour weight ≥ ½);
  2. clipped plateau = the highest level 170…245 with a cliff: the 10 levels up to it hold ≥ 0.1 % of the samples,
     the 12 levels from +3 above hold ≤ ⅛ of that, the top level is still populated, and the band is ≥ 2.5× the
     10 levels below it (a bump, not a fading tail);
  3. pixels brighter than plateau − 56: weight = smoothstep over those 56 levels × colour weight (near-neutral full
     up to max−min 24, fading to 0 at 48; green-lowest with |R−B| ≤ 32 full up to 64, fading to 0 at 96);
     channels move towards the pixel's max channel (neutral), then towards 255 by weight² (white, soft edge).
  Coloured pixels and everything darker are untouched. Returns pixels changed.
  `wrap333` replaces `Java_X96Cfa187_c` in .dynsym: flags bit 24 runs this pass, any other flags go unchanged to the
  old 212 code at 0x100e4 (tail call), so 50 MP NIGHT_RGB is unchanged. Code 1276 bytes appended at VA 0x277d0 (file
  0x237d0) after the 311 region (limit 2096 before the RW page); RX segment, section [18] and the symbol (value, size,
  section) are the only other bytes that change. No relocations, no undefined symbols, no other calls.
- **Helper** `crg212` start: 12 MP + switch + rear camera (3/4/5/9) + ≥ 3 channels → `X96Cfa187.c(image, 0, 1<<24)`,
  log `X96_333 LAMP_RGB changed=<px> ms=<ms>`, return 0. Otherwise the old code runs.

## Host evidence
- `native/test333.c` builds the same source for the host (`-DX333_HOST`); `native/ref333.py` is an independent numpy
  reference. On all 59 owner JPEGs of 2026-12-12 (full 12 MP originals and app-scaled copies): **bit-exact, 0 mismatches**.
- Fires on the clipped wall lamps (main, UW, tele), the clipped fluorescent tube, and lamp shots from the earlier
  pink-cast tests; does **not** fire on the night street, billboard, traffic light, storage-room UW shots or rooms
  without clipped lamps. Typically 0.3–7 % of the pixels change.
- 0.05–0.08 s per 12 MP frame on the x86 host.
- Known limit: a shot taken with the wrong black level (64, strong magenta, chroma > 96) gets a white rim around a
  magenta core; with the current DCG XML (black from the driver) that cast does not occur. It cannot add detail: the
  RAW is clipped, so the spot becomes clean white.

## Checks
tyck 0 (crg212), refck 0, outsck 0, dex layout 0, disassembly read (DEX hook and aarch64 wrapper: stack arguments
written back before the tail call). APK byte equality / alignment; reproducible (same APK SHA256 twice).
- classes5 `87c517ddb1e902473a5422351c84c569b6968bf4dd1e8d7b8b24bc3160307e40`
- lib `cd234ac44cf199ab24ff2536d48f2c2d098954b134fec7de3fcf8e9d8df8e5f3`
- APK (unsigned) `82381f3e2749a618c8fd103377f400f4326f33d455d7444cb5edf5dcda1befd7`

Usage: `python3 build333.py XENIUS_X96_332_UNSIGNED.apk XENIUS_X96_333_UNSIGNED.apk` (clang, ld.lld, llvm-objcopy, readelf, llvm-objdump)
