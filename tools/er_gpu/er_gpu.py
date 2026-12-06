#!/usr/bin/env python3
"""ER remosaic on the GPU, step 1: run er_gpu.glsl (QSC, pass A, M, C) on Mesa (GLES 3.2 surfaceless) and compare
each stage with the CPU reference (er_ref.so = libtbin quad.c up to pass C, single thread).
Usage: python3 er_gpu.py X96RAW_..._8192x6144_rs16384_q1_m3.raw16 [...]
Build the reference first: cc -O2 -shared -fPIC -I<X96_136 native sources> -o /tmp/er_ref.so er_ref.c -lm"""
import ctypes, os, sys, time, numpy as np
os.environ.setdefault('EGL_PLATFORM', 'surfaceless')
egl = ctypes.CDLL('libEGL.so.1'); gl = ctypes.CDLL('libGLESv2.so.2')
egl.eglGetProcAddress.restype = ctypes.c_void_p
_pd = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p)(egl.eglGetProcAddress(b'eglGetPlatformDisplayEXT'))
dpy = _pd(0x31DD, None, None)
egl.eglInitialize.argtypes = [ctypes.c_void_p] * 3; egl.eglInitialize(dpy, None, None); egl.eglBindAPI(0x30A0)
cfg = ctypes.c_void_p(); n_ = ctypes.c_int()
egl.eglChooseConfig.argtypes = [ctypes.c_void_p] * 5; egl.eglChooseConfig(dpy, (ctypes.c_int * 5)(0x3040, 0x0040, 0x3038, 0, 0), ctypes.byref(cfg), 1, ctypes.byref(n_))
egl.eglCreateContext.restype = ctypes.c_void_p; egl.eglCreateContext.argtypes = [ctypes.c_void_p] * 4
ctx = egl.eglCreateContext(dpy, cfg, None, (ctypes.c_int * 5)(0x3098, 3, 0x30FB, 2, 0x3038))
egl.eglMakeCurrent.argtypes = [ctypes.c_void_p] * 4; egl.eglMakeCurrent(dpy, None, None, ctx)
U = ctypes.c_uint; I = ctypes.c_int
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, 'er_gpu.glsl')).read()
W, H = 8160, 6128                                       # valid area of the 8192 x 6144 quad RAW (as the phone passes it)

def prog(p):
    s = gl.glCreateShader(0x91B9); src = ('#version 320 es\n#define ER_PASS %d\n' % p + SRC).encode()
    cs = ctypes.c_char_p(src); gl.glShaderSource(s, 1, ctypes.byref(cs), None); gl.glCompileShader(s)
    ok = I(); gl.glGetShaderiv(s, 0x8B81, ctypes.byref(ok))
    if not ok.value:
        b = ctypes.create_string_buffer(20000); gl.glGetShaderInfoLog(s, 20000, None, b); raise RuntimeError(b.value.decode())
    pr = gl.glCreateProgram(); gl.glAttachShader(pr, s); gl.glLinkProgram(pr); gl.glGetProgramiv(pr, 0x8B82, ctypes.byref(ok))
    if not ok.value:
        b = ctypes.create_string_buffer(20000); gl.glGetProgramInfoLog(pr, 20000, None, b); raise RuntimeError(b.value.decode())
    return pr
P = {k: prog(k) for k in (1, 2, 3, 4)}
def tex(w, h, ifmt):
    t = U(); gl.glGenTextures(1, ctypes.byref(t)); gl.glBindTexture(0x0DE1, t); gl.glTexStorage2D(0x0DE1, 1, ifmt, w, h)
    for pn in (0x2801, 0x2800): gl.glTexParameteri(0x0DE1, pn, 0x2600)
    for pn in (0x2802, 0x2803): gl.glTexParameteri(0x0DE1, pn, 0x812F)
    return t.value
def bindtex(pr, unit, name, t): gl.glActiveTexture(0x84C0 + unit); gl.glBindTexture(0x0DE1, t); gl.glUniform1i(gl.glGetUniformLocation(pr, name.encode()), unit)
def ssbo(arr, binding):
    b = U(); gl.glGenBuffers(1, ctypes.byref(b)); gl.glBindBuffer(0x90D2, b)
    gl.glBufferData(0x90D2, arr.nbytes, arr.ctypes.data_as(ctypes.c_void_p), 0x88E4); gl.glBindBufferBase(0x90D2, binding, b); return b.value
def readu32(t, w, h):
    fb = U(); gl.glGenFramebuffers(1, ctypes.byref(fb)); gl.glBindFramebuffer(0x8D40, fb); gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, t, 0)
    out = np.empty((h, w, 4), np.uint32); gl.glReadPixels(0, 0, w, h, 0x8D99, 0x1405, out.ctypes.data_as(ctypes.c_void_p))   # RGBA_INTEGER / UNSIGNED_INT
    gl.glBindFramebuffer(0x8D40, 0); gl.glDeleteFramebuffers(1, ctypes.byref(fb)); return out[..., 0].astype(np.uint16)

ref = ctypes.CDLL('/tmp/er_ref.so')
ref.er_ref.argtypes = [ctypes.c_void_p, I, I, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p, I]
ntap = np.zeros(16, np.int32); tapv = np.zeros((16 * 64, 3), np.int32)
ref.er_taps(ntap.ctypes.data_as(ctypes.c_void_p), tapv.ctypes.data_as(ctypes.c_void_p))
tapbuf = np.concatenate([ntap, np.concatenate([tapv, np.zeros((1024, 1), np.int32)], 1).ravel()]).astype(np.int32)

def run(path):
    raw = np.fromfile(path, np.uint16).reshape(6144, 8192)
    corr = np.empty((H, W), np.uint16); grn = np.empty_like(corr); out = np.empty_like(corr); qt = np.empty(3 * 4 * 24 * 32, np.float32)
    t0 = time.time()
    rc = ref.er_ref(raw.ctypes.data, W, H, corr.ctypes.data, grn.ctypes.data, out.ctypes.data, qt.ctypes.data, 0)
    tc = time.time() - t0
    assert rc in (0, 1), rc
    # GPU: source as R16UI (full 8192 x 6144 buffer, the valid area is W x H)
    s = tex(8192, 6144, 0x8234)                                                     # R16UI
    gl.glPixelStorei(0x0CF5, 2); gl.glTexSubImage2D(0x0DE1, 0, 0, 0, 8192, 6144, 0x8D94, 0x1403, raw.ctypes.data_as(ctypes.c_void_p))   # RED_INTEGER / USHORT
    tc_ = tex(W, H, 0x8236); tg = tex(W, H, 0x8236); to = tex(W, H, 0x8236)       # R32UI
    mw, bh = ((W + 1) // 2 + 1) // 2, (H + 1) // 2; tm = tex(mw, bh, 0x8814)        # RGBA32F
    q = ssbo(qt, 1)
    t1 = time.time()
    gl.glUseProgram(P[1]); gl.glUniform4i(gl.glGetUniformLocation(P[1], b'geo'), W, H, 64, 0); bindtex(P[1], 0, 'src', s)
    gl.glBindImageTexture(0, tc_, 0, 0, 0, 0x88B9, 0x8236); gl.glDispatchCompute((W + 15) // 16, (H + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
    gl.glUseProgram(P[2]); gl.glUniform4i(gl.glGetUniformLocation(P[2], b'geo'), W, H, 64, 0); bindtex(P[2], 0, 'src', tc_)
    gl.glBindImageTexture(0, tg, 0, 0, 0, 0x88B9, 0x8236); gl.glDispatchCompute(((W + 1) // 2 + 15) // 16, ((H + 1) // 2 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
    gl.glUseProgram(P[3]); gl.glUniform4i(gl.glGetUniformLocation(P[3], b'geo'), W, H, 64, 0); bindtex(P[3], 0, 'src', tc_); bindtex(P[3], 1, 'grn', tg)
    gl.glBindImageTexture(0, tm, 0, 0, 0, 0x88B9, 0x8814); gl.glDispatchCompute(((W + 1) // 2 + 15) // 16, ((H + 1) // 2 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
    tb = ssbo(tapbuf, 1)
    gl.glUseProgram(P[4]); gl.glUniform4i(gl.glGetUniformLocation(P[4], b'geo'), W, H, 64, 0); bindtex(P[4], 0, 'src', tc_); bindtex(P[4], 1, 'grn', tg); bindtex(P[4], 2, 'mom', tm)
    gl.glBindImageTexture(0, to, 0, 0, 0, 0x88B9, 0x8236); gl.glDispatchCompute((W + 15) // 16, (H + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
    gl.glFinish(); tg_ = time.time() - t1
    err = gl.glGetError(); assert err == 0, hex(err)
    res = []
    for name, t, r in (('QSC', tc_, corr), ('green', tg, grn), ('out', to, out)):
        g = readu32(t, W, H); d = np.abs(g.astype(np.int32) - r.astype(np.int32))
        res.append((name, int(d.max()), float((d > 0).mean() * 100), float((d > 1).mean() * 100)))
        if name == 'out': gout = g
    for t in (s, tc_, tg, to, tm): gl.glDeleteTextures(1, ctypes.byref(U(t)))
    for b in (q, tb): gl.glDeleteBuffers(1, ctypes.byref(U(b)))
    return rc, tc, tg_, res, gout, out

if __name__ == '__main__':
    for p in sys.argv[1:]:
        rc, tc, tg, res, g, r = run(p)
        print(os.path.basename(p)[:30], f'qsc={rc} cpu {tc*1000:.0f} ms (1 thread) gpu(llvmpipe) {tg*1000:.0f} ms |',
              ' | '.join(f'{n}: max {m}, differ {a:.4f} %, >1 {b:.4f} %' for n, m, a, b in res))
