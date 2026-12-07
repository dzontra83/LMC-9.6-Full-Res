# X96_253 — ER frames: per-shot passes on all worker threads

Base: X96_252 (`../history/X96_252.md`, GPU remosaic by default). Owner 07:05: speed / quality comparison of the four
50 MP modes; 07:10: "Try, let's see what can we speed up".

## Why ER is slow (owner's logs)

Shutter → JPEG: GR3 8.3 s, GR1 11.8 s, SR 11.9 s, ER 16.7 s. ER remosaics every frame before GCam gets it, strictly one
frame after the other (17 frames ≈ 6.5 s). Per frame (`X96_163 ER_STAGE_MS`, phone): setup 95–236 ms, remosaic
~175 ms (8 threads or GPU: the same), finish 82–150 ms. The GPU did not change the total because setup and finish ran
on one thread: in setup the per-shot auto-QSC statistics over every 2 × 2 block (`q_autoqsc`), in finish the green
equilibration (`q_geq`) and the black-level fix (`bl_fix`: tile sums + dither). Host, one thread: 155 / 90–110 / ~100 ms.

## Owner test of rev 1 (07:33)

Same scene as 252's ER shot: **229 ms per frame (was 424), 17 frames in 3.5 s (6.5 s), shutter → JPEG 12.3 s (16.7 s)**.
Setup per frame 0–1 ms (was ~150), N.f 0 ms (was ~80–150). The first ER shot after opening the camera: 16.2 s, its first
frame 1.5 s (GPU context + shader compile). Spikes of ~200 ms on 3 of 17 frames = the `X96_213 RAW_PROBE`, which runs
only with log level Full / `x96_diag_on.txt`. GR1 vs GR3 (252 log): frames in 1.8 / 1.6 s, then GCam 9.3 / 5.9 s;
during GR1's merge all 6 GCam contexts ran at LOW priority (235) and 66 large draws were split into 720 strips (239).

## Rev 2 — GPU warm-up when an ER session opens

`patch253.py` (helper): at the 50 MP session's `+RAW16 8192x6144` point, in ER mode (quick_save 0), once per app run
(property `X96WARM253`): start one `TemporalBinning$W` thread. libtbin: `N.w` with no job running = `q_gpu_warm`
(once; skipped with `x96_ergpu252_off.txt`) → `x251_er_gpu(0, …)` = EGL context + the 4 programs, nothing drawn. A frame
that arrives while it runs takes the CPU. Log: the first `ergpu=` line gets ` warm=<rc>,<ms>` (rc 1 / ms −1: no
warm-up happened). Tests: `test_x251.py` (warm-up call), `host_tbin_gpu.c` 9 (warm-up once), host_pfin images identical;
test_251 61, 237 / 241 / 243 / 245 pass; tyck / refck 209 / 0. Helper `a942cbc2d866…`, DEX `27b1193a6fb1…`, libtbin
`06c685fdc934…`, libx96cfa187 `c2237cccf7bc…`. APK `XENIUS_X96_253_REV2_UNSIGNED.apk` SHA-256
ddda82a556e048a7b87b5cf8855fb10678eb38b1378c4b05127916b6d5caf8bd.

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
- Rev 1: helper DEX and libx96cfa187 unchanged (251 rev 2); rev 2 see above.

## Build

- `clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c`
  → `ec0c5a351a4d…` (0 imports, 17 JNI exports).
- `python3 sysz_run.py build_x96_253.py rebuilt_174.apk XENIUS_X96_253_UNSIGNED.apk`
  → SHA-256 b33bf21e07af7a65839451be5c8699ed390d642f55f3affc194b2731122ab81b (unsigned).

## Owner test

ER shots as before; the log's `X96_163 ER_STAGE_MS` gives the per-frame stages (setup should drop to a few ms, finish
to ~0; the remosaic stage takes the spread-out work). Compare shutter → JPEG with 252's 16.7 s.
