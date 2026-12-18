# X96_235 — GR1 viewfinder: GCam's GL processing at low GPU priority

Owner: "viewfinder is really choppy after GR1 taken shot, and while it's processing ..... GR3 is fine" (screen video
+ log b2f25fc3). Base is X96_234 (`../history/X96_234.md`); EV curves, AF and markers otherwise unchanged.

## What the video and log show

- Video frame times: after the GR3 shot no display gap is over 50 ms. After the GR1 shot there are repeated 66–161 ms
  gaps for most of the processing; they stop about 2 s before the JPEG.
- Log: camera frames keep arriving at normal rate during both (AF_VF lines), so the sensor and the Java side keep up.
- GR1 runs GCam's Sabre merge (merge 1, GLES shaders, our 217–219 quad hook) on 50 MP frames; GR3 runs merge 3.
  The merge shares the GPU with the app's UI renderer at the same default priority, so the viewfinder waits behind
  each long merge submission.

## Change

Native (`native/x217gl.c`, libx96cfa187.so): GCam's `eglCreateContext` import in libgcastartup.so (GOT, same method as
the 217 shader hook) appends `EGL_CONTEXT_PRIORITY_LEVEL_IMG = EGL_CONTEXT_PRIORITY_LOW_IMG` when the display lists
`EGL_IMG_context_priority`. The driver can then run the UI / viewfinder ahead of the merge. Kept unchanged:

- contexts whose config was chosen with an explicit `EGL_WINDOW_BIT` (an on-screen renderer; `eglChooseConfig` is
  hooked only to remember those configs);
- contexts that already ask for a priority;
- displays without the extension.

If creation fails with the extra attribute, the original call is repeated. Image processing is unchanged; the merge
may take slightly longer while the viewfinder is drawing.

Java (`patch235.py`, helper only): `gpu235()` installs the hook at every activity resume (before the camera opens,
X96_142 site) and again at `sq217`; it logs `X96_235 GPU_PRIO hook rc=` when the rc changes (1 installed, −2 GCam lib
not loaded yet, retried). The GR1 `X96_217 SABRE_QUAD` line gets
`| X96_235 GPU_PRIO gcamContexts= lowered= windowKept= retriedPlain= ext= granted= hadPrio= rc=`
(granted 12547 = LOW, 12546 = MEDIUM).

Marker: `x96_gpulow235_off.txt` — new GCam contexts keep the default priority (234 behaviour).

## What to check on the device

A GR1 shot with log level Full, plus a screen video. If the counters show `gcamContexts=0`, GCam created its GL
context before the hook was installed and the approach needs an earlier install point; `lowered=0` with `ext=0`
means the driver does not offer the extension.

## Build

- `python3 patch235.py` on the X96_234 helper_gen.py (d0bcb840…) → f4e4449f…;
  `HOLD=1 ZSLNOISE=1 DFS=0 TBLOG=0 python3 helper_gen.py classes5_235.dex`; tyck / refck: 208 methods, 0 problems.
- Native: `cd native && python3 gen_x217_glsl.py && clang --target=aarch64-linux-android29 -O3 -fPIC -ffreestanding
  -fno-builtin -nostdlib -shared -fuse-ld=lld -fvisibility=hidden -Wl,-soname,libx96cfa187.so -Wl,-z,now
  -Wl,--hash-style=both -Wl,-z,max-page-size=16384 -s -o ../libx96cfa187.so cfa187.c x217gl.c` (no imports).
- Tests: `cc -DX96_HOSTTEST native/test_c235.c native/x217gl.c` (pass-through when off, LOW appended, NULL list,
  existing priority kept, window config kept, retry without priority, no extension, over-long list) and
  `test_x217gl.py` (34 checks, shader hook unchanged).
- `python3 sysz_run.py build_x96_235.py rebuilt_174.apk XENIUS_X96_235_UNSIGNED.apk`
  → SHA-256 e71ce189a3de2cec2a0eb1a02d107aefc7b0f02a1a2fdf85f2e117832649878c (unsigned).
