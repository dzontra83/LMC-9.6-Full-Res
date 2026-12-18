# X96_244 — neutral dark whites (opt-in) + groundwork for ER on the GPU

Base: X96_243 (`../history/X96_243.md`, daylight noise model for HDR+e; untested on the phone).

## 1. Neutral dark whites (marker, off by default)

Owner 18:47: at full screen brightness, dark white tiles look pink in very low light. Measured on the 17:15–17:17
shots: dark near-neutral areas carry the scene's warm white point (R−Y +4, B−Y −6 at every dark level; X96_213 white
point −272 / +141 ×1000 for 17:15:11) plus 1–2-level large-scale chroma. The X96_213 tint only removes drift
*relative* to that white point, so it leaves the warm cast.

New in the GPU compose pass (`native/x242_nr.glsl`, `neut` uniform): a pixel darker than luma 90 whose hue is within
a tolerance of the scene white point (3 + 0.15·Y, falloff 0.5·tol, so coloured objects are untouched) has its
chroma scaled towards grey by k × w(Y), w = 1 below luma 30 → 0 at 90. Luma is kept exactly. Needs the GPU path and
the 213 white point.

| marker | pull k |
|---|---|
| `x96_neutral244_on.txt` | 0.5 (warm grey → neutral beige) |
| `x96_neutral244_strong.txt` | 0.75 (close to grey) |

Offline on the 17:15 GR1 JPEG: dark-area R−G / B−G +7.3 / −8.4 → +4.1 / −4.8 (k 0.5), +2.6 / −3.0 (k 0.75). A
first version that subtracted the white-point hue left a mauve cast; scaling the chroma does not.
Log: `X96_242 GPU_NR … neutral-pull x100` (last value, 50 / 75 / 0).

## 2. Highlight recovery: measurement only

GCam itself asks for the ultrashort frame in ZSL (Bento, `X96_189`, e.g. ET 8 ms ISO 86 against 12.6 ms ISO 258
= 2.2 EV shorter); X96_189 fills it with a real 50 MP frame. Whether GCam's merge uses it for highlights is not
visible in the logs. Owner test: bright lamp, 50 MP ZSL, with and without `x96_bento189_off.txt`, plus the same in
HDR+e (no short frame). If ZSL with Bento holds the lamp better, GCam already uses it and only HDR+e needs work.

## 3. ER on the GPU: groundwork

ER's remosaic is libtbin (`quad.c`, C port of RawR's CfaRemosaic Detail, Ed, GPL-3.0); its source is in the repo
history only (`git show 93f7911^:rebuild/X96_136/native/quad.c`, last committed version; the APK's libtbin
`e7bf3aa2…` matches no committed build). `tools/er_host/host_er.c` runs it on the host on a RAW dump
(2.8 s per 50 MP frame single-threaded on the PC) — the baseline for a GPU version. Next: GPU passes A / M / C in
GLSL (GPL-3.0, Ed credited), compared with this baseline on the four RAW scenes, then per-frame integration.

## Build / tests

- `python3 patch244.py` on the 243 helper (dee07c93…) → 839f8a9d9061…; `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3
  helper_gen.py classes5_244.dex`; tyck / refck 209, 0 problems; `test_237` 56, `test_241` 15, `test_243` 8,
  `test_244` 23 (242 flags + neutral markers; `test_242.py` expects 242's 17 log values).
- Native: `native/test_x242gl.py` 13 checks (+ neutral pull on warm grey, red object untouched, off = no GPU run);
  `test_c212/213/215` pass. Lib `a36113bc…`, 0 imports.
- `python3 sysz_run.py build_x96_244.py rebuilt_174.apk XENIUS_X96_244_UNSIGNED.apk`
  → SHA-256 43fb34e9537dc2526274e81a5a3456d4658f5d5f38fd4246b6fa9ba88fed8b9d (unsigned).
