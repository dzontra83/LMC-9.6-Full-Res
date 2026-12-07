# X96_252 — ER remosaic on the GPU by default

Base: X96_251 rev 2 (`../history/X96_251.md`: GPU remosaic opt-in, automatic low-light WB on viewfinder ET × ISO ≥ 400).
Owner 06:53 (251 rev 2 test): "Much better" — log: WB fix off in the lit bathroom (vfETxISO 76–152), `ergpu=0` on all
90 frames (≈ 0.2 s each). Owner 06:54: make the GPU remosaic the default so the marker file can go.

| marker | effect |
|---|---|
| none | QSC + passes A, M, C of main / tele 50 MP ER frames on the GPU; any GPU failure → CPU, same frame |
| `x96_ergpu252_off.txt` | CPU remosaic (as 250) |
| `x96_ergpu251_check.txt` | pre-merge shots: GPU into a scratch buffer, CPU result kept, pixels compared (`chk=`) |
| `x96_ergpu251_on.txt` | no longer read (can be deleted) |

Only change against 251 rev 2: `tbin/ergpu.h` (`q_gpu_plan`) checks the off marker instead of the on marker (native
`faccessat`, per frame). Log ` ergpu=…` now on every ER shot (rc 1 = off marker). Everything else as 251 rev 2
(see history: GPU driver, band plan, bl_fix in C, auto-WB rule, tests).

## Tests

- `../../tools/er_gpu/host_tbin_gpu.c`: 8 (off marker → no GPU call, single-frame and pre-merge with and without
  denoise identical to the CPU, check mode 0 / 0).
- Helper DEX = 251 rev 2 (`classes5_251.dex`, `056b8cfbadac…`; `test_251.py` 61). libx96cfa187 unchanged (`d4bc7668b5d1…`).

## Build

- `clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libtbin.so -Wl,-z,now -Wl,--hash-style=both -s -o libtbin.so tbin/tbin.c`
  → `2ee4fdddb3cf…`. libx96cfa187 / helper: as in `../history/X96_251.md`.
- `python3 sysz_run.py build_x96_252.py rebuilt_174.apk XENIUS_X96_252_UNSIGNED.apk`
  → SHA-256 d3008da4b88444b7337e307b0900b37c32cbeae9778af63291ad9a3fd5709bfd (unsigned).
