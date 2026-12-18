#!/usr/bin/env python3
"""Host model of the X96_242 GPU night denoise: runs native/x242_nr.glsl on Mesa (GLES 3.2 surfaceless) with the same
strip flow, noise estimates and parameters as the native code. Usage as a module: nr(rgb_uint8, luma, chroma, flags,
hfac) -> uint8 RGB. CLI: python3 nr.py in.jpg out.png [luma 0..1] [chroma 0..1] [hfac]"""
import ctypes, os, sys, numpy as np
os.environ.setdefault('EGL_PLATFORM', 'surfaceless')
egl = ctypes.CDLL('libEGL.so.1'); gl = ctypes.CDLL('libGLESv2.so.2')
egl.eglGetProcAddress.restype = ctypes.c_void_p
_pd = ctypes.CFUNCTYPE(ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p)(egl.eglGetProcAddress(b'eglGetPlatformDisplayEXT'))
dpy = _pd(0x31DD, None, None)
egl.eglInitialize.argtypes = [ctypes.c_void_p] * 3; egl.eglInitialize(dpy, None, None); egl.eglBindAPI(0x30A0)
cfg = ctypes.c_void_p(); n = ctypes.c_int()
egl.eglChooseConfig.argtypes = [ctypes.c_void_p] * 5; egl.eglChooseConfig(dpy, (ctypes.c_int * 5)(0x3040, 0x0040, 0x3038, 0, 0), ctypes.byref(cfg), 1, ctypes.byref(n))
egl.eglCreateContext.restype = ctypes.c_void_p; egl.eglCreateContext.argtypes = [ctypes.c_void_p] * 4
ctx = egl.eglCreateContext(dpy, cfg, None, (ctypes.c_int * 5)(0x3098, 3, 0x30FB, 2, 0x3038))
egl.eglMakeCurrent.argtypes = [ctypes.c_void_p] * 4; egl.eglMakeCurrent(dpy, None, None, ctx)
U = ctypes.c_uint; I = ctypes.c_int
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../native/x242_nr.glsl')).read()

def prog(p):
    s = gl.glCreateShader(0x91B9); src = ('#version 310 es\n#define X242_PASS %d\n' % p + SRC).encode()
    cs = ctypes.c_char_p(src); gl.glShaderSource(s, 1, ctypes.byref(cs), None); gl.glCompileShader(s)
    ok = I(); gl.glGetShaderiv(s, 0x8B81, ctypes.byref(ok))
    if not ok.value:
        b = ctypes.create_string_buffer(20000); gl.glGetShaderInfoLog(s, 20000, None, b); raise RuntimeError(b.value.decode())
    pr = gl.glCreateProgram(); gl.glAttachShader(pr, s); gl.glLinkProgram(pr); gl.glGetProgramiv(pr, 0x8B82, ctypes.byref(ok))
    if not ok.value:
        b = ctypes.create_string_buffer(20000); gl.glGetProgramInfoLog(pr, 20000, None, b); raise RuntimeError(b.value.decode())
    return pr
P = {k: prog(k) for k in (1, 2, 3, 4)}

def tex(w, h, ifmt, linear=False):
    t = U(); gl.glGenTextures(1, ctypes.byref(t)); gl.glBindTexture(0x0DE1, t)
    gl.glTexStorage2D(0x0DE1, 1, ifmt, w, h)
    f = 0x2601 if linear else 0x2600
    for pn, v in ((0x2801, f), (0x2800, f), (0x2802, 0x812F), (0x2803, 0x812F)): gl.glTexParameteri(0x0DE1, pn, v)
    return t.value
def bindtex(pr, unit, name, t):
    gl.glActiveTexture(0x84C0 + unit); gl.glBindTexture(0x0DE1, t); gl.glUniform1i(gl.glGetUniformLocation(pr, name.encode()), unit)
def u(pr, name): return gl.glGetUniformLocation(pr, name.encode())
F = ctypes.c_float

def noise_sig(rgb):
    """luma noise sigma per 32-level bin: |Y - mean of 4 neighbours| on every 4th pixel of the flattest half of each
    bin, median * 1.4826 / sqrt(1.25). Mirrors x242_sig() in the native code."""
    Y = (77.0 * rgb[..., 0] + 150.0 * rgb[..., 1] + 29.0 * rgb[..., 2]) / 256.0
    c = Y[2:-2:4, 2:-2:4]; nb = (Y[1:-3:4, 2:-2:4] + Y[3:-1:4, 2:-2:4] + Y[2:-2:4, 1:-3:4] + Y[2:-2:4, 3:-1:4]) / 4
    gr = np.abs(Y[4::4, 2:-2:4][:c.shape[0]] - Y[0:-4:4, 2:-2:4][:c.shape[0]]) + np.abs(Y[2:-2:4, 4::4][:, :c.shape[1]] - Y[2:-2:4, 0:-4:4][:, :c.shape[1]])
    e = np.abs(c - nb); b = np.clip(c.astype(int) >> 5, 0, 7); sig = np.zeros(8)
    for k in range(8):
        m = b == k
        if m.sum() < 200: continue
        g = gr[m]; ek = e[m][g <= np.median(g)]
        sig[k] = np.median(ek) * 1.4826 / np.sqrt(1.25)
    have = sig > 0
    if not have.any(): return np.full(8, 1.0)
    for k in range(8):       # empty bins take the nearest measured one
        if not have[k]: sig[k] = sig[np.argmin(np.where(have, np.abs(np.arange(8) - k), 99))]
    return np.maximum(sig, 0.3)

def nr(img, luma=0.6, chroma=1.0, flags=1 | 2 | 8, hfac=0.8, T=8.0, strip=512, passes=None, neut=(0.0, 0.0, 0.0)):
    if passes is None: passes = 5
    h, w, _ = img.shape; lw, lh = w // 4, h // 4
    rgba = np.concatenate([img, np.full((h, w, 1), 255, np.uint8)], -1)
    sig = noise_sig(img.astype(np.float32))
    lo = tex(lw, lh, 0x881A); lo2 = tex(lw, lh, 0x881A); lorg = tex(lw, lh, 0x881A, True)
    # pass 1 per strip
    for y0 in range(0, h, strip):
        sh = min(strip, h - y0); st = tex(w, sh, 0x8058)
        gl.glTexSubImage2D(0x0DE1, 0, 0, 0, w, sh, 0x1908, 0x1401, rgba[y0:y0 + sh].ctypes.data_as(ctypes.c_void_p))
        gl.glUseProgram(P[1]); bindtex(P[1], 0, 'src', st); gl.glBindImageTexture(0, lo, 0, 0, 0, 0x88B9, 0x881A)
        gl.glUniform2i(u(P[1], 'lo_off'), 0, y0 // 4); gl.glUniform2i(u(P[1], 'lo_size'), lw, lh)
        gl.glDispatchCompute((lw + 15) // 16, (sh // 4 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        gl.glDeleteTextures(1, ctypes.byref(U(st)))
    # low-res readback -> noise floors (X96_212: median |difference| of horizontal neighbours on every 2nd cell)
    fb = U(); gl.glGenFramebuffers(1, ctypes.byref(fb)); gl.glBindFramebuffer(0x8D40, fb)
    gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, lo, 0)
    L = np.zeros((lh, lw, 4), np.float32); gl.glReadPixels(0, 0, lw, lh, 0x1908, 0x1406, L.ctypes.data_as(ctypes.c_void_p))
    s = L[::2, 0:-1:2]; s1 = L[::2, 1::2][:, :s.shape[1]]
    ny = np.median(np.abs(s1[..., 0] - s[..., 0])); nc = np.median(np.abs(s1[..., 1] - s[..., 1]) + np.abs(s1[..., 2] - s[..., 2]))
    gl.glBindTexture(0x0DE1, lorg); gl.glTexSubImage2D(0x0DE1, 0, 0, 0, lw, lh, 0x1908, 0x1406, L.ctypes.data_as(ctypes.c_void_p))
    # pass 2: five (seven with flag 32, X96_243) a-trous passes, steps 1..16 (..64)
    a, b = lo, lo2
    gl.glUseProgram(P[2]); gl.glUniform2f(u(P[2], 'noise_yc'), F(ny), F(nc))
    for k in range(passes):
        bindtex(P[2], 0, 'lsrc', a); gl.glBindImageTexture(0, b, 0, 0, 0, 0x88B9, 0x881A); gl.glUniform1i(u(P[2], 'step_px'), 1 << k)
        gl.glDispatchCompute((lw + 15) // 16, (lh + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF); a, b = b, a
    lden = tex(lw, lh, 0x881A, True)
    gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, a, 0); gl.glReadPixels(0, 0, lw, lh, 0x1908, 0x1406, L.ctypes.data_as(ctypes.c_void_p))
    gl.glBindTexture(0x0DE1, lden); gl.glTexSubImage2D(0x0DE1, 0, 0, 0, lw, lh, 0x1908, 0x1406, L.ctypes.data_as(ctypes.c_void_p))
    out = np.zeros((h, w, 4), np.uint8)
    for y0 in range(0, h, strip):
        sh = min(strip, h - y0); top = min(4, y0); bot = min(4, h - y0 - sh); rows = top + sh + bot
        st = tex(w, rows, 0x8058); gl.glTexSubImage2D(0x0DE1, 0, 0, 0, w, rows, 0x1908, 0x1401, rgba[y0 - top:y0 + sh + bot].ctypes.data_as(ctypes.c_void_p))
        yl = tex(w, rows, 0x822E); ds = tex(w, sh, 0x8058)
        gl.glUseProgram(P[3]); bindtex(P[3], 0, 'src', st); gl.glBindImageTexture(0, yl, 0, 0, 0, 0x88B9, 0x822E)
        gl.glDispatchCompute((w + 15) // 16, (rows + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        p = P[4]; gl.glUseProgram(p); bindtex(p, 0, 'src', st); bindtex(p, 1, 'ylum', yl); bindtex(p, 2, 'lden', lden); bindtex(p, 3, 'lorg', lorg)
        gl.glBindImageTexture(0, ds, 0, 0, 0, 0x88B9, 0x8058)
        gl.glUniform4i(u(p, 'geo'), top, sh, y0, flags); gl.glUniform4f(u(p, 'str'), F(luma), F(chroma), F(T), F(hfac))
        gl.glUniform1fv(u(p, 'sig'), 8, (F * 8)(*sig)); gl.glUniform3f(u(p, 'neut'), F(neut[0]), F(neut[1]), F(neut[2])); gl.glUniform3f(u(p, 'wbc'), F(0), F(0), F(0))
        gl.glDispatchCompute((w + 15) // 16, (sh + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, ds, 0)
        gl.glReadPixels(0, 0, w, sh, 0x1908, 0x1401, out[y0:y0 + sh].ctypes.data_as(ctypes.c_void_p))
        for t in (st, yl, ds): gl.glDeleteTextures(1, ctypes.byref(U(t)))
    for t in (lo, lo2, lorg, lden): gl.glDeleteTextures(1, ctypes.byref(U(t)))
    gl.glDeleteFramebuffers(1, ctypes.byref(fb))
    e = gl.glGetError()
    if e: raise RuntimeError('gl error %x' % e)
    return out[..., :3], sig, (ny, nc)

if __name__ == '__main__':
    from PIL import Image
    im = np.asarray(Image.open(sys.argv[1]).convert('RGB'))
    a = [float(x) for x in sys.argv[3:]]
    o, sig, nf = nr(im, *(a[:2] if a else []), **({'hfac': a[2]} if len(a) > 2 else {}))
    print('sig', sig.round(2), 'floors', nf); Image.fromarray(o).save(sys.argv[2])
