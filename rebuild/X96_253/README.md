# X96_253 — ER frames: per-shot passes on all worker threads

Base: X96_252 (`../history/X96_252.md`, GPU remosaic by default). Owner 07:05: speed / quality comparison of the four
50 MP modes; 07:10: "Try, let's see what can we speed up".

## Why ER is slow (owner's logs)

Shutter → JPEG: GR3 8.3 s, GR1 11.8 s, SR 11.9 s, ER 16.7 s. ER remosaics every frame before GCam gets it, strictly one
frame after the other (17 frames ≈ 6.5 s). Per frame (`X96_163 ER_STAGE_MS`, phone): setup 95–236 ms, remosaic
~175 ms (8 threads or GPU: the same), finish 82–150 ms. The GPU did not change the total because setup and finish ran
on one thread: in setup the per-shot auto-QSC statistics over every 2 × 2 block (`q_autoqsc`), in finish the green
equilibration (`q_geq`) and the black-level fix (`bl_fix`: tile sums + dither). Host, one thread: 155 / 90–110 / ~100 ms.

## Change (libtbin only; `tbin/pfin.h`, `tbin/finish.h`)

- `q_autoqsc` → `q_aq_rows` per region row on the workers (q_rem phase S, before QSC / GPU); `N.q` returns at once.
- After the remosaic (+ light denoise) the workers also run: `q_geq` (stats per region row, table once, apply per 32
  cell rows; its dither generator jumps ahead per row), then once the noise statistics + log text, then `bl_fix` (tile
  sums per tile row, decision once, step counts per 64 rows, start states once, dither per 64 rows). `N.f` /
  `tbin_finish` skip what the workers did.
- Single-frame path of mode 0 only (per-frame ER; pre-merge and the P246 merge as before). Off with
  `Download/x96_pfin253_off.txt` (native check in `N.q`).
- Output identical: each step is the old code cut into pieces (per region row sums in the same order; integer sums;
  random generators jumped exactly).

## Tests

- `../../tools/er_gpu/host_pfin.c`: X96_252 sources (single thread) vs 253 sources (workers): final frame after N.f's
  steps and the log text, 4 frames each (noise statistics across frames, 'kept' and 'fixed' black level), threads
  1 / 8 / 4 / 3, denoise off / on, GPU off / on: **16 / 16 frames identical** (image and log).
- `host_tbin_gpu.c` 8/8 (pre-merge with frame 0's table computed in `N.q` as before, GPU / check mode, off marker).
- Helper DEX and libx96cfa187 unchanged (251 rev 2).

## Build

- `clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c`
  → `ec0c5a351a4d…` (0 imports, 17 JNI exports).
- `python3 sysz_run.py build_x96_253.py rebuilt_174.apk XENIUS_X96_253_UNSIGNED.apk`
  → SHA-256 b33bf21e07af7a65839451be5c8699ed390d642f55f3affc194b2731122ab81b (unsigned).

## Owner test

ER shots as before; the log's `X96_163 ER_STAGE_MS` gives the per-frame stages (setup should drop to a few ms, finish
to ~0; the remosaic stage takes the spread-out work). Compare shutter → JPEG with 252's 16.7 s.
