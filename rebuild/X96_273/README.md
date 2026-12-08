# X96_273 — 50 MP stand-in instead of a 12 MP frame (crash fix)

Base: X96_272 (`../history/X96_272.md`).

## Problem (owner 09:04 / 09:16; crashes 08:52:55 and 09:01:47; log `a64be1b5`)

- **08:52 (GR3, first shot after two quick activity restarts):** the 50 MP burst was submitted at 08:52:39.633.
  The camera HAL reported a fatal error 0.27 s later (`Camera device 3 error 4`), and the device was closed.
  272's retry failed with "CameraDevice was already closed".
- **09:01:** after the burst the HAL delivered nothing more, viewfinder included. The retry was sent, then the
  requests failed after about 6 s.
- In both cases GCam then got 12 MP frames in place of 50 MP ones. GCam's static metadata says 8192x6144, so its
  native code read the 4080x3064 RAW buffer as 50 MP.
- Tombstone 22812: the fault is one page past dmabuf `FWK_EXT_32_4080x3064`. Tombstone 2907: same pc
  (`libgcastartup.so` +0x5eed18), just past another buffer. The 07:17 crash (`x96_crash_1005`) followed the same
  stand-in path.

## Change

- **`patch273.py`:**
  - On the "no 50 MP frame in 3 s" path, `sb273` turns the 12 MP stand-in into a 50 MP one.
  - Once per shot, a direct 8192x6144 RAW16 buffer is filled by `N.u` from the 12 MP frame.
  - Every stand-in of the shot is an `X96U`: timestamp, metadata and close come from its own 12 MP frame. It reports
    8192x6144 (c() = width, b() = height, crop 0,0-8192,6144) and has the 2x buffer as its plane (`X96P`, 16384-byte
    rows).
  - The buffer is dropped with the shot (`X96SB273` in the per-shot clear list).
  - On any failure (no memory, native rc != 0) the old behaviour is kept and logged.
  - Normal shots never reach this code. Nothing runs on the viewfinder path.
- **`tbin/tbin.c` `N.u`:**
  - Each source pixel becomes a 2x2 block. A Bayer frame doubled this way is a quad-Bayer frame of the same CFA order.
  - The block is centred at an offset that is a multiple of 4 (4080x3064 → offset 16,8; 4080x3072 → 16,0), and
    borders are filled from the nearest source of the same phase.
  - Levels are unchanged: the 12 MP frames are 10-bit with black about 64 and white 1023, like the 50 MP ones.
  - Host test: 0 phase errors for both sizes. libtbin `76a0f379b4e8`.

Known limits:

- The picture from a failed shot is only a 12 MP image enlarged 2x.
- In ER mode the shared buffer can be processed more than once, which can make that picture's colours look wrong.
- If the 50 MP shot is supposed to come from the tele with a different CFA, colours may also be off.
- The aim is no crash. The cause of the HAL failure is still open: it was a first shot after quick restarts, at
  2.8 and 2.1 GB free.

## Build

```
python3 patch272.py helper_gen.py; python3 patch273.py helper_gen.py   # 2ce83536d2a1 -> d74253951179
clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c   # 76a0f379b4e8
HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_273.dex    # cbed39c2800d
python3 sysz_run.py build_x96_273.py rebuilt_174.apk XENIUS_X96_273_UNSIGNED.apk   # 0f9036c9f64b…
```
