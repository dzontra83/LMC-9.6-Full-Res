# X96_239 — GCam's large GPU draws split into short jobs (GR1 viewfinder stutter, part 2)

Base is X96_238 (`../history/X96_238.md`). Owner 13:50 on 235 (GCam GL contexts at LOW priority): the GR1 viewfinder is
"still choppy while processing".

## Why 235 was not enough

A context priority only matters when the GPU picks its next job. GCam's Sabre merge / guide draws cover the whole
50 MP render target, so each one is a single GPU job of 60–160 ms (video `b2f25fc3`: 66–161 ms display gaps). The
viewfinder's frame waits for the running job, whatever its priority.

## Change

**Native (`native/x217gl.c`, `libx96cfa187.so`)**
- GCam's `glDrawArrays` / `glDrawElements` (+ instanced) imports in libgcastartup.so's GOT are hooked.
- A draw into an **off-screen** framebuffer whose viewport (cut by an enabled scissor) covers at least two strips is
  issued as horizontal scissored strips, 2 Mpx each by default (a 8192×6144 target → 24 strips, a 4096×3072 one → 6),
  with `glFlush` between strips. Each strip is its own short GPU job, so the viewfinder (default priority, and 235
  keeps GCam's processing at LOW) can run between them.
- Same draw, same pixels, each drawn exactly once: the picture is unchanged.
- Left alone: the default framebuffer (window / viewfinder), active transform feedback, targets under 4 Mpx.
- Scissor enable and box are put back after the strips. `glDispatchCompute` is hooked only to count calls.
- GL helpers (`glGetIntegerv`, `glIsEnabled`, `glEnable`, `glDisable`, `glScissor`, `glFlush`) come from the same GOT,
  else from `eglGetProcAddress`.
- JNI `w(I)`: bit 1 = split; bits 8–15 = strip size in 256 Kpx units (0 = 2 Mpx; the helper passes 0).

**Java (helper, `patch239.py`)**
- `gpu235()` passes mode bit 1 unless `x96_gpusplit239_off.txt` exists.
- The GR1 `SABRE_QUAD` line gets `| X96_239 SPLIT large= split= strips= dispatch= maxKpx= rc=`.
  - `rc` 1000 + hooked imports: 1 DrawArrays, 2 DrawElements, 4 / 8 instanced, 16 DispatchCompute. −2 GCam lib not
    loaded yet (retried at the next resume / GR1 shot); −6 no draw import; −8 GOT write failed; −101…−163 a GL
    helper missing (bits as listed above, from 1 = glGetIntegerv).
  - `large` = draws big enough to split, `strips` = jobs issued, `maxKpx` = largest draw area, `dispatch` = compute
    dispatches seen (if large, the heavy work is in compute and needs a different split).

**Marker:** `x96_gpusplit239_off.txt` → one GPU job per draw (238 behaviour).

## What to check on the phone

1. Viewfinder while a GR1 shot processes: smoother than 238?
2. GR1 processing time (the `SABRE_QUAD` line timing / shutter-to-JPEG): flushes cost a little; it should stay
   within a few hundred ms of 238.
3. The `X96_239 SPLIT` counters: `rc` ≥ 1000 and `strips` > 0. If `strips=0` and `dispatch` is large, GCam's merge
   runs as compute and 239 can't help as is.
4. Pictures: should be identical to 238 (A/B with the marker if anything looks different).

## Build

- `python3 patch239.py` on the X96_238 helper_gen.py (def61af3…) → f07c58528054…
- `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_239.dex`; tyck / refck: 208 methods, 0 problems;
  `test_237.py classes5_239.dex` 56 checks; `test_239.py classes5_239.dex` 4 checks (marker → mode, rc log).
- Native: build command as in 238 → `libx96cfa187.so` SHA-256 starts `e04528cd`, still no imports.
  `cc -DX96_HOSTTEST native/test_c239.c native/x217gl.c` (strip cover exact, flush between strips, scissor restored,
  default framebuffer / transform feedback / small targets / off pass through, existing scissor intersected);
  `test_c235.c` unchanged and passing.
- `python3 sysz_run.py build_x96_239.py rebuilt_174.apk XENIUS_X96_239_UNSIGNED.apk` 
  → SHA-256 a3e72b10d685102612bd64e17633877ea01d9e77b21d27c26a8df1ecab64d585 (unsigned).
