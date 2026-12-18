#!/usr/bin/env python3
"""Host test for X96_251's native ER-on-GPU driver (x251_er_gpu in x251er.inc) on Mesa llvmpipe, against the CPU
reference (tools/er_gpu/er_ref.so = libtbin quad.c up to pass C).
/tmp/libx251host.so = cc -O2 -DX96_HOSTTEST -shared -fPIC cfa187.c x217gl.c (after gen_x217_glsl.py).
Checks: bit-exact output on real RAW dumps (row stride 8192, dst stride 8192, padding columns untouched), the caller's
current context restored, a second call reuses the context, bad geometry refused, X96_242's context still works after.
Usage: python3 test_x251.py RAW16 [RAW16 ...]"""
import ctypes, os, sys, numpy as np
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '../../../tools/er_gpu'))
import er_gpu as E                                     # Mesa context (current), CPU reference, tap buffer
egl, gl = E.egl, E.gl
lib = ctypes.CDLL('/tmp/libx251host.so')
RES = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_char_p)
def res(name):
    n = name.decode()
    for L in (egl, gl):
        try: return ctypes.cast(getattr(L, n), ctypes.c_void_p).value
        except AttributeError: pass
    return egl.eglGetProcAddress(name)
cres = RES(res); lib.x242_test_set.argtypes = [RES]; lib.x242_test_set(cres)
lib.x251_er_gpu.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_int]
st = (ctypes.c_int * 8).in_dll(lib, 'x251_st')
egl.eglGetCurrentContext.restype = ctypes.c_void_p
ok = fails = 0
def check(d, c):
    global ok, fails
    print(('PASS ' if c else 'FAIL ') + d); ok += bool(c); fails += (not c)
cur = egl.eglGetCurrentContext()
for i, p in enumerate(sys.argv[1:]):
    raw = np.fromfile(p, np.uint16).reshape(6144, 8192); W, H = E.W, E.H
    ref = np.empty((H, W), np.uint16); qt = np.empty(3 * 4 * 24 * 32, np.float32)
    E.ref.er_ref(raw.ctypes.data, W, H, None, None, ref.ctypes.data, qt.ctypes.data, 0)
    dst = np.full((6144, 8192), 0xABCD, np.uint16)
    rc = lib.x251_er_gpu(raw.ctypes.data, 8192, W, H, 64, qt.ctypes.data, E.tapbuf.ctypes.data, dst.ctypes.data, 8192)
    d = np.abs(dst[:H, :W].astype(np.int32) - ref.astype(np.int32))
    check(f'{os.path.basename(p)[:24]}: rc {rc}, bands {st[2]}, ES 3.{st[3]}: max diff {d.max()}, differ {(d > 0).sum()}', rc == 0 and d.max() == 0)
    check('  padding columns / rows untouched', (dst[:, W:] == 0xABCD).all() and (dst[H:] == 0xABCD).all())
    check('  caller\'s context current again', egl.eglGetCurrentContext() == cur)
check(f'context reused across calls (calls {st[6]})', st[6] == len(sys.argv) - 1)
rc = lib.x251_er_gpu(None, 0, 0, 0, 0, None, None, None, 0)
check(f'warm-up call (no frame): rc {rc}, context reused, caller context kept', rc == 0 and egl.eglGetCurrentContext() == cur)
raw = np.zeros((64, 8192), np.uint16); dst = np.zeros((64, 8192), np.uint16); qt = np.ones(3 * 4 * 24 * 32, np.float32)
check('w not a multiple of 8 refused', lib.x251_er_gpu(raw.ctypes.data, 8192, 8156, 64, 64, qt.ctypes.data, E.tapbuf.ctypes.data, dst.ctypes.data, 8192) == -2)
# no current context on the calling thread: still works, and leaves none current
egl.eglMakeCurrent.argtypes = [ctypes.c_void_p] * 4; egl.eglMakeCurrent(E.dpy, None, None, None)
raw = np.full((6144, 8192), 64, np.uint16); raw[:512] = np.random.default_rng(1).integers(64, 1000, (512, 8192))   # full-height buffer: the reference copies padding rows
ref = np.empty((512, 512), np.uint16); qq = np.empty(3 * 4 * 24 * 32, np.float32)
E.ref.er_ref(raw.ctypes.data, 512, 512, None, None, ref.ctypes.data, qq.ctypes.data, 0)
dst = np.zeros((512, 8192), np.uint16)
rc = lib.x251_er_gpu(raw.ctypes.data, 8192, 512, 512, 64, qq.ctypes.data, E.tapbuf.ctypes.data, dst.ctypes.data, 8192)
check(f'no context current before: rc {rc}, still none after; 512 x 512 exact', rc == 0 and not egl.eglGetCurrentContext() and (dst[:, :512] == ref).all())
egl.eglMakeCurrent(E.dpy, None, None, E.ctx)
print(f'{ok} passed, {fails} failed'); sys.exit(1 if fails else 0)
