# X96_250 — local white balance strong by default in really low light

Base: X96_249 (`../history/X96_249.md`, device-confirmed: owner prefers strong). Owner 21:00 / 21:02: make strong the
default, but only where there is no light source, really low light.

## Default (no marker)

- `crg212` (DEX): viewfinder ISO at the shutter ≥ 3200 → flags |= 100 << 16 | 128 (128 = automatic).
- Native (`x248_grid`): also counts samples with luma ≥ 200; with flag 128 the shift is skipped when they are more than
  0.05 % of the frame (a lamp, a lit wall). Owner's shots: dark tile scenes 0.000 % (viewfinder ISO 12800), lamp and
  lit-wall scenes 1.8–3.9 % (viewfinder ISO ~500–700). Offline with flag 128: 20:51:05 shifted (0 / 10000, 192 tiles),
  20:58:19 and 20:59:03 untouched (241 and 395 / 10000).
- Everything else as 249 (tile grid from luma 6, σ 1 tile, shadow ramp 4 → 10, highlights fade 200 → 250).

| marker | effect |
|---|---|
| none | 1.0 at viewfinder ISO ≥ 3200 and no light source in the frame, else nothing |
| `x96_wb247_off.txt` | no shift |
| `x96_wb247_strong.txt` | 1.0 at any ISO, light source or not (as 249) |
| `x96_wb247_on.txt` | 0.7 at any ISO, light source or not (as 249) |

Log: `X96_242 GPU_NR … | X96_250 luma >= 200 share x10000 (auto WB off above 5): … <shift> <cast u> <cast v> <share> <tiles> <bright>`.

## 245 lamp test (20:58–20:59, owner)

- 20:58:19 (lamp in frame): X96_119/245 stretch ran (p99.9 222 → 245); the shoulder kept levels above it (luma 245–254
  populated, lamp opening shows its inner ring). 20:59:03 (wall hotspot): p99.9 already 255, so the stretch did not run;
  the blown hotspot is GCam's own tone, not ours.

## Build / tests

- `python3 patch250.py` on the 248/249 helper (e1e95b1f…) → 64a8725d7a1c…; tyck / refck 209, 0 problems; `test_250` 38
  (adds default at ISO 3200 / 12800, none at 3199 / 210, off / strong / on markers at 12800, gpunr off), `test_237` 56,
  `test_241` 15, `test_243` 8, `test_245` 5.
- Native: `test_x242gl.py` 19 (adds: automatic shift applied in a dark frame and skipped with a bright patch; a marker
  ignores the light source). Lib `2b595ac0…`, 0 imports.
- `python3 sysz_run.py build_x96_250.py rebuilt_174.apk XENIUS_X96_250_UNSIGNED.apk`
  → SHA-256 3c08c473f847e625740ccf12e8403fb529d6aac8515e0a88120ff2176e8c36c0 (unsigned).
