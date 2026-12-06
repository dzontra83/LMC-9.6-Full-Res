# X96_242 — GPU night denoise (luma NLM + X96_212 chroma NR on the GPU)

Base: X96_241 (`../history/X96_241.md`). Handoff idea 3 ("dark-scene noise, GPU"), owner 16:25 "Start first - GPU denoise".

## What it does

GCam's final 8-bit RGB (the X96_212 `NIGHT_RGB` hook, all rear 50 MP and normal shots) now goes to the GPU when
there is denoising to do:

- **Luma non-local means** (new): 3×3 patches, 7×7 search, filter strength from the luma noise measured in the image
  itself (8 brightness bins), blended in by the luma strength. The CPU path never touched luma.
- **Chroma NR**: X96_212's algorithm (4×4 low-res planes, 5 edge-aware à-trous passes, cored per-pixel detail,
  deep-shadow ramp of X96_215), in float on the GPU. GPU vs CPU: mean difference 0.02 levels, max 1.
- **Pale-magenta highlight fix** (X96_212 flag 2) in the same pass. The X96_213 shadow tint stays on the CPU, before.

Luma strength (Q8) = Lmax × (viewfinder ISO − 400) / 1200, clamped to 0…Lmax:

| ISO | ≤ 400 | 1000 | ≥ 1600 |
|---|---|---|---|
| luma, default (Lmax 128 = "light") | 0 | 64 | 128 |
| luma, `x96_lumanr242_strong.txt` (Lmax 205 = "medium") | 0 | 102 | 205 |

Chroma strength is unchanged from X96_212 (0 below ISO 800, full at 3200).
Prototype on the owner's ISO 1600 GR3 crop: light −30 % flat-area grain, medium −45 %, strong (not offered) −70 %
and plastic (`GPU denoise preview ISO1600.png`, sent 16:30).

## Markers (restart not needed; read per shot)

| marker | effect |
|---|---|
| `x96_gpunr242_off.txt` | no GPU path: X96_212 CPU chroma NR as in 241, no luma NR |
| `x96_lumanr242_off.txt` | GPU chroma NR only, no luma NR |
| `x96_lumanr242_strong.txt` | luma Lmax 205 ("medium") instead of 128 |

X96_212's own markers (`x96_ray212_off`, `x96_cnr212_off`, `x96_hlpink212_off`, `x96_tint213_off`,
`x96_shadowcnr215_off`) work as before.

## Native (`native/x242gpu.inc`, `native/x242_nr.glsl`)

- Own EGL context: ES 3.1, `EGL_IMG_context_priority` LOW when offered (like 235 for GCam), surfaceless or a 1×1
  pbuffer; created once, kept. The calling thread's current context is saved and restored around every call.
- EGL / GL entry points from libgcastartup.so's GOT, else its `eglGetProcAddress`; the lib stays freestanding (0
  imports). Our 217 / 239 hooks are bypassed (their saved originals are called).
- 512-row strips (4-row halo for the NLM), `glFinish` per strip; RGB8 upload (repacked when the buffer isn't plain
  RGB), RGBA8 readback. Scratch 8 MB per strip row block.
- Any failure before the first strip is written → CPU path of X96_212 (log shows rc < 0). A failure after a partial
  write keeps what was written (rc −1000 − stage in the log).
- JNI `n(I)`: 0..16 stats, 24 = rc of the last call (0 = GPU path not asked).

## Log

`X96_212 NIGHT_RGB …` as before (changed = pixels changed by the GPU or CPU), then
`X96_242 GPU_NR rc ms strips luma chroma | sigma×100 ×8 | ctx priority failed-stage GL-error: …` when the GPU path was
asked for. Priority 12547 = 0x3103 = LOW.

## Tests

- `native/test_x242gl.py` (Mesa llvmpipe, 11 checks): GPU path = host model (`tools/x242/nr.py`) within 3 levels
  (0.07 % > 1), luma 0.5 lowers flat grain 3.99 → 2.85 with mean shift +0.02, chroma-only GPU ≈ CPU c212, odd
  strides / padded rows, caller's context restored, highlight fix, CPU fallback when GL can't be resolved. Full
  8192×6144 frame: 16 strips, OK.
- `test_242.py` (15 + 4 checks): crg212 flags / luma strength per ISO and marker, log line only when the GPU was asked.
- `test_241.py`, `test_237.py`, `test_c212/213/215` still pass; tyck / refck 209 methods, 0 problems.

## Build

- `python3 patch242.py` on the 241 helper (be894a5e…) → f86fdc85e063…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_242.dex`.
- Native: `cd native && python3 gen_x217_glsl.py && clang … -o ../libx96cfa187.so cfa187.c x217gl.c` (same flags as
  before) → `27be498b…`, 0 undefined symbols.
- `python3 sysz_run.py build_x96_242.py rebuilt_174.apk XENIUS_X96_242_UNSIGNED.apk`
  → SHA-256 b149f755c6c9ea5a8d6b11d9ae58995d1ca318b0bf798f3a137bf0cbf1396d17 (unsigned).
