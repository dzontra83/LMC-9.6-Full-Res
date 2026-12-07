# X96_255 — longer ZSL shutter in every 50 MP mode, faster night NR

Base: X96_254 (`../history/X96_254.md`; owner 15:08 / 15:39: GR1 longer shutter good, quick second ER shot works).
Owner 15:41: "1 yes, on all modes, and do 2 while you are at it".

## 1. Longer ZSL shutter in ER, SR, GR3 and GR1 (`patch255.py`)

The 254 rule (main camera ZSL: shutter up to 33.3 ms, ISO down to 50, ET × ISO unchanged) no longer checks for GR1:
it runs in every 50 MP mode. Main camera only (tele unchanged), no manual shutter, frames already at ≥ 33.3 ms
unchanged, `x96_zslslow254_off.txt` still turns it off. Log: `X96_255 main ZSL longer shutter ET=… ISO=… -> ET=… ISO=…`.
`test_255.py` 15/15 (ER / SR / GR3 now get the rule; tele, HDR+E, manual, marker unchanged); 209 / 237 / 241 / 243 / 245
pass; `tyck` / `refck` 211 methods, 0 problems.

## 2. Night NR (X96_242) faster, same image (`native/x242gpu.inc`)

Measured before: ~1.5 s of GPU NR per 50 MP shot (z21 log: 1504 ms of 1521, 12 strips), at every indoor / night shot.
- The CPU luma-sigma and white-balance-grid measurements now run while the GPU does the five low-res passes (they were
  done before the GPU started).
- The per-strip pass is pipelined: each strip is read back into a pixel-pack buffer (two, alternating) and written into
  the image while the GPU already works on the next strip. The next strip's top halo is still uploaded after that
  write, so the result is the same as before.
- Host check (Mesa): old vs new lib on a real 8192 × 5096 GR1 photo, four cases (night flags, WB shift, low luma,
  4-byte pixels with padded rows): **bit-identical**. `test_x242gl.py` 19/19.
- Log: the GPU_NR line gets `| rc again | X96_255 ms: floors context low-res-upload a-trous+sigma+grid strips (upload
  wait write-back)`, so the next log shows where the time goes.
- Optional: `Download/x96_nrprio255_on.txt` makes the NR context MEDIUM priority instead of LOW (read when the context
  is made: restart the camera after creating it). May be faster; watch whether the viewfinder stutters while a shot
  processes.

## Build

- `python3 patch255.py helper_gen.py` (254 `a5c3bb3d2eb8…` → `5993dcd6eadc…`),
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_255.dex` → `6f962d9df3f7…`.
- libx96cfa187 `f084820acba4…` (same command as 253; the HEAD sources rebuild 253 rev 4's `4ff0b2106f4a…` exactly);
  libtbin `03d68ab9c6f3…` (unchanged).
- `python3 sysz_run.py build_x96_255.py rebuilt_174.apk XENIUS_X96_255_UNSIGNED.apk`
  → SHA-256 8bf79ecedfd75d4a557c2e1427e304b3353a4cd3bceed56ac1af072d52fd9bb7 (unsigned).

## Owner test

- Daylight in ER / SR / GR3: EXIF ~1/43–1/30 s at ISO 50–100, less grain; moving things a little more blur.
- Indoor / night shot: compare the GPU_NR `ms` with 254 (~1500) and send the log (the new timings show the split).
