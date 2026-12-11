# X96_311 — faster UW GR1 RAW row/column correction (bit-exact with 289)

Exact parent: X96_310 unsigned APK, SHA256 `04a8cee92d811445a4810f5b3f116c97c9eea46d458ad0bf88fbaab1a09e0597`
(parent lib `21ba52f1…64f6`).

## Why
The 2026-12-11 310 log showed UW (ID4) shots taking ~22 s versus ~11 s on main. `X96_161 PREP_MS` was ~530 ms per
UW frame against ~45 ms on main; UW frames are the only ones with `X96_283 RAW_COLUMN v285 result=255`, i.e. the
285/289 row+column stripe correction. 17 frames per shot → ~9 s.

## What changed
Only `lib/arm64-v8a/libx96cfa187.so`, and inside it only the appended 289 region (`Java_X96Cfa187_z` →
`dispatch289` at VA 0x25cf0). All DEX, assets and other libraries are byte-identical to 310. No new log marker
(that would need a DEX change); identify 311 by its PREP_MS times and the lib hash.

The image result is meant to be **identical to 289/310 bit for bit**. Only the order of work changed:
- Row estimator (the main cost): the same samples and integer sums, walked in physical row-major order one
  128-row band at a time, instead of reading down 8192 physical columns with a 16 KiB stride.
- Both estimators: the accept/reject tests are evaluated without branches (sums are integers, so order is exact).
- Both apply passes: per-pair gains are tabulated (column: per row; row: per 128-column chunk for every tile
  column) and applied in a branch-free loop that clang vectorizes with NEON. Pairs are written back unchanged
  when skipped, exactly as before.
- The scratch tables reuse the no-longer-needed `field` array, so stack use is +3 KB (row289 65 KB vs 62 KB).
- The host-only held-out evaluation (`training_split` 0/1) compiles out on the device build
  (`-DX96_HOST_SPLIT` enables it for host tests). The JNI hook always passes −1.
- Code is 6880 bytes (289: 6688; limit 8976 before the page shared with the RW segment). No relocations, no
  undefined symbols, every branch stays in the region except the unchanged tail call to `old_z` (0x118f0).

## Host evidence
- `eqtest311.c`: 289 reference vs 311 on two synthetic 8192×6144 quad RAW16 frames with stripes, clipping and a
  dark band, plus flat, black, random full-range and fine-pattern frames; split −1/0/1. **18/18 identical** in
  output bytes and return mask, also with the device configuration (split −1 only). Invalid geometry still → −1.
- Speed (x86 host, min of 7; ARM not measurable here): AVX2 build 0.53 s → 0.25 s per frame; plain SSE2 build
  0.56 s → 0.36 s. NEON has 32-bit vector multiply, so the device should be closer to the first figure.
  Expected UW shot: roughly −4 to −5 s. Device numbers will decide.
- Build is reproducible: same APK SHA256 on two runs.

Unsigned APK SHA256 `4c9ee8563c678efa5c051837b1e74d7f4bd87640b16574d445c3d8a69f07c861`;
lib SHA256 `356a1fc9a503cfb6149cb82984648af824c095ceb644acfc8c0aab89c9bf503f`.

## Limits
Synthetic frames only; no real UW RAW in the repo. The equivalence test runs the C on x86, not the ARM binary
(no ARM emulator here). No Android execution yet.

## Build / test
```sh
python3 build311.py XENIUS_X96_310_UNSIGNED.apk XENIUS_X96_311_UNSIGNED.apk   # clang, ld.lld, llvm-objcopy, readelf
python3 gen311.py raw1.bin 1; python3 gen311.py raw2.bin 2
sed -e 's/\blocal285\b/local285_ref/g; s/\brow289\b/row289_ref/g; s/\bcombined289\b/combined289_ref/g' local289_reference.c > ref.c
sed -e 's/\blocal285\b/local285_new/g; s/\brow289\b/row289_new/g; s/\bcombined289\b/combined289_new/g' local311.c > new.c
clang -O2 -fno-unroll-loops -c ref.c && clang -O2 -fno-unroll-loops -DX96_HOST_SPLIT -c new.c
clang -O2 eqtest311.c ref.o new.o -o eqtest && ./eqtest raw1.bin raw2.bin
```

## Device test
UW GR1 ZSL, a few shots of a flat ceiling and a detailed scene: compare `PREP_MS` (310: ~530 ms/frame) and total
shot time; `RAW_COLUMN v285 result=255` should still appear; JPEGs should look the same as 310 (stripe removal
unchanged). Then one main and one tele shot as controls. Keep 310 as fallback.

Source archive `XENIUS_X96_311_SOURCE_PATCH.zip` SHA256 `11a8dbdf3c400cda3828ff091449e97bad5c2ae57f0838937ccd45d70b58583e` (contains this README before this line was added).
