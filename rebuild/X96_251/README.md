# X96_251 — ER remosaic on the GPU (opt-in test)

Base: X96_250 (`../history/X96_250.md`, device-checked). Owner: "Start on ER on GPU", "Ok, build man".

The 50 MP ER remosaic (libtbin `quad.c` mode 0: QSC, pass A green, pass M moments, pass C colour) can run on the GPU.
**Off unless `Download/x96_ergpu251_on.txt` exists**; without it the camera behaves exactly as 250. Same output as
the CPU on every pixel on Mesa (see Tests); on the phone's GPU, float division / rounding may differ — the check
marker measures that.

| marker | effect |
|---|---|
| none | CPU remosaic (as 250) |
| `x96_ergpu251_on.txt` | QSC + passes A, M, C on the GPU for main / tele 50 MP frames; any GPU failure → CPU, same frame |
| `x96_ergpu251_check.txt` (with _on) | pre-merge shots: GPU into a scratch buffer, CPU as usual (its result is kept), pixels compared |

Log (the `bl R/Gr/Gb/B` line of the burst noise text): ` ergpu=<rc>,<ms of the last frame>,<ok>/<frames>[,<stage*100000+GL error>][ chk=<pixels differing>/<max diff>]`.
rc 0 ok; −101 libx96cfa187 not found in the process, −102 export not found; −1 GPU busy; −2 geometry; −3…−8 EGL;
−10…−13 shader compile (pass 1…4); −21…−23 GL error (setup, dispatch, readback). No `ergpu=` with the marker absent.

## How

- **libtbin** (`tbin/`, X96_136 sources, GPL-3.0 by Ed / RawR, `LICENSE-RAWR`) rebuilt with `tbin/ergpu.h`: per frame
  (mode 0 with QSC) a native `faccessat` on the marker; libx96cfa187 is found in `/proc/self/maps` and `x251_er_gpu`
  in its ELF dynamic symbols (libtbin is freestanding, no dlsym). Single-frame path: the first worker in `q_rem` runs
  the GPU, the others yield, then the light denoise / merge go on as before. Pre-merge: `P_SETUP` runs the GPU and the
  `P_QSC / P_A / P_M / P_C` items do nothing. The auto-QSC statistics stay on the CPU (table uploaded, 9 KB).
- `bl_fix` (N.f): the phone's libtbin `e7bf3aa2…` was X96_136 plus a hand NEON patch of this function with identical
  output; the rebuild has the same speed-up in C (per-row 32-bit tile sums, 4-wide LCG-jumped dither; checked identical
  to the scalar loop).
- **libx96cfa187** `native/x251er.inc` (GPL-3.0 port): own EGL context (ES 3.2, else 3.1 + OES_gpu_shader5), separate
  from the 242 night-denoise context, thread's current context saved / restored; bands of 1024 output rows with halos
  (source ±16 rows, green ±10, moment block rows ±4); upload R16UI straight from the frame (UNPACK_ROW_LENGTH), output
  rgba32ui = 8 pixels per texel read back straight into the frame (PACK_ROW_LENGTH). Shader `native/x251_er.glsl`.

## Tests

- `../../tools/er_gpu/er_band.py`: banded shader as `#version 310 es`, bands 512 / 388 / 768 on three RAW dumps: 0 diff.
- `native/test_x251.py` 9 (native driver on Mesa: bit-exact on two dumps, padding untouched, caller's context restored,
  context reused, w % 8 refused, no current context before → none after).
- `../../tools/er_gpu/host_tbin_gpu.c`: rebuilt libtbin (HOST_TEST, 4 threads) + driver: single-frame and pre-merge,
  denoise off / on, GPU off / on / check: 6/6 identical; check mode reports 0 / 0. Library lookup (`q_gbase`,
  `q_gsym`) tested on a host build linked with `--hash-style=both` (matches dladdr / dlsym).
- Unchanged and still passing: `test_x242gl.py` 19, `test_250.py` 38, tyck / refck 209 / 0.

## Build

- `cd native && python3 gen_x217_glsl.py && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o ../libx96cfa187.so cfa187.c x217gl.c`
  → `d4bc7668b5d1…` (133464 bytes, 0 imports; exports `x251_er_gpu`, `x251_er_stat`).
- `clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c`
  → `1f741c641d91…` (244128 bytes, 0 imports, 17 JNI exports). The same flags on the unmodified X96_136 sources
  reproduce X96_136's `a19f977c…` byte for byte.
- Helper DEX unchanged (`classes5_250.dex`, 64a8725d7a1c…).
- `python3 sysz_run.py build_x96_251.py rebuilt_174.apk XENIUS_X96_251_UNSIGNED.apk`
  → SHA-256 bb410dc9a5fd4210d58202fb88f093b6c29245270aa70b456ae3188205f9b4f6 (unsigned); changed: classes.dex,
  classes4.dex, classes5.dex, lib/arm64-v8a/libtbin.so (deflated, as in the base); added libx96cfa187.so (stored).

## Owner test

1. Install, take a few 50 MP shots without the marker (as 250).
2. Create `Download/x96_ergpu251_on.txt` and `Download/x96_ergpu251_check.txt`, take 2–3 shots (normal light), send the
   log: `ergpu=0,…` and `chk=` show whether the phone GPU matches the CPU and how long it takes.
3. Then remove only `_check` and shoot again: images now come from the GPU; compare speed / look.
