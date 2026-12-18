# X96_251 — ER remosaic on the GPU (opt-in test)

Base: X96_250 (`../history/X96_250.md`, device-checked). Owner: "Start on ER on GPU", "Ok, build man".

The 50 MP ER remosaic (libtbin `quad.c` mode 0: QSC, pass A green, pass M moments, pass C colour) can run on the GPU.
**Off unless `Download/x96_ergpu251_on.txt` exists**; without it the camera behaves as 250 except the automatic WB fix (rev 2, below). Same output as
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

## Rev 2 — automatic white balance only in really dark scenes (owner 06:42)

Owner (rev 1 test, tele, bathroom with the light on): GPU remosaic faster, but the pictures came out cold / grey: the 250
automatic WB shift ran in a lit room. Cause: 250 switched it on at viewfinder ISO ≥ 3200, and the tele reaches ISO
3200–5100 in ordinary room light (30–40 ms). Rev 2 (`patch251.py`, helper) uses the scene light instead: viewfinder
exposure time × ISO at the shutter ≥ 400 ISO·s (`freeze212` now also freezes the ET as `X96SVET251`).

| scene (owner's logs) | viewfinder | ET × ISO | auto WB |
|---|---|---|---|
| dark tiles / kitchen (248–250 tests) | 80 ms × 12800 | 1024 | on (as wanted) |
| lit bathroom, tele (251 test) | 30–40 ms × 3169–5113 | 95–205 | off (was on) |
| lamp / lit wall (lamp test) | 20 ms × 475–677 | 9–14 | off |

NIGHT_RGB log line: ` vfETxISO=<ISO·s>` (−1 when a marker decided or no ET was known). Markers unchanged.
The remosaic itself was fine: `ergpu=0` on all 90 frames (115–315 ms each, single-frame path, so no `chk=`), no band
seams (column / row steps at the 1024-row band edges like the rest of the frame), clean 100 % detail.
Tests: `test_251.py` 61 (adds 15 scene / marker cases incl. the 400 boundary, live-ET fallback, freeze212 ET);
`test_237` 56, `test_241` 15, `test_243` 8, `test_245` 5; tyck / refck 209 / 0. Helper `1b4d7fe8cc4b…`, DEX `056b8cfbadac…`.
APK `XENIUS_X96_251_REV2_UNSIGNED.apk` SHA-256 fee22e7916ccc25e24d876e44c17fa1db2258cdc3da8e0d865b9e000d03b57e5.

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
- Helper: `python3 patch251.py` on the 250 helper (64a8725d7a1c…) → 1b4d7fe8cc4b…, then
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_251.dex` (rev 1 used the 250 DEX unchanged).
- `python3 sysz_run.py build_x96_251.py rebuilt_174.apk XENIUS_X96_251_UNSIGNED.apk`
  → rev 2 SHA-256 fee22e79… (rev 1: bb410dc9a5fd4210d58202fb88f093b6c29245270aa70b456ae3188205f9b4f6) (unsigned); changed: classes.dex,
  classes4.dex, classes5.dex, lib/arm64-v8a/libtbin.so (deflated, as in the base); added libx96cfa187.so (stored).

## Owner test

1. Install, take a few 50 MP shots without the marker (as 250).
2. Create `Download/x96_ergpu251_on.txt` and `Download/x96_ergpu251_check.txt`, take 2–3 shots (normal light), send the
   log: `ergpu=0,…` and `chk=` show whether the phone GPU matches the CPU and how long it takes.
3. Then remove only `_check` and shoot again: images now come from the GPU; compare speed / look.
