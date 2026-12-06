#!/usr/bin/env python3
"""X96_251 check: the banded GPU ER remosaic (rebuild/X96_251/native/x251_er.glsl) with the same band plan as the
native driver (x251er.inc), on Mesa, against the CPU reference (er_ref.so). GLSL compiled as '#version 310 es'
(the phone's context), so precise comes from OES_gpu_shader5 as on the phone.
Usage: python3 er_band.py [--band N] X96RAW_..._8192x6144_rs16384_q1_m3.raw16 [...]"""
import ctypes, os, sys, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import er_gpu as E                                    # context, helpers, reference, taps
gl = E.gl; I = E.I; U = E.U
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../rebuild/X96_251/native/x251_er.glsl')).read()
def prog(p):
    s = gl.glCreateShader(0x91B9); src = ('#version 310 es\n#define ER_PASS %d\n' % p + SRC).encode()
    cs = ctypes.c_char_p(src); gl.glShaderSource(s, 1, ctypes.byref(cs), None); gl.glCompileShader(s)
    ok = I(); gl.glGetShaderiv(s, 0x8B81, ctypes.byref(ok))
    if not ok.value:
        b = ctypes.create_string_buffer(20000); gl.glGetShaderInfoLog(s, 20000, None, b); raise RuntimeError(b.value.decode())
    pr = gl.glCreateProgram(); gl.glAttachShader(pr, s); gl.glLinkProgram(pr); return pr
P = {k: prog(k) for k in (1, 2, 3, 4)}
def u4(p, n, a, b, c, d): gl.glUniform4i(gl.glGetUniformLocation(p, n.encode()), a, b, c, d)

def er_gpu(raw, W, H, qt, B=512):
    """returns the W x H Bayer (u16), computed band by band exactly as the native driver does"""
    out = np.zeros((H, 8192), np.uint16)
    bh, mw = (H + 1) // 2, ((W + 1) // 2 + 1) // 2
    ts = E.tex(W, B + 32, 0x8234); tc = E.tex(W, B + 32, 0x8236); tg = E.tex(W, B + 20, 0x8236)
    tm = E.tex(mw, B // 2 + 10, 0x8814); to = E.tex(W // 8, B, 0x8D70)        # R16UI, R32UI, R32UI, RGBA32F, RGBA32UI
    q = E.ssbo(qt, 1); tb = E.ssbo(E.tapbuf, 2)
    fb = U(); gl.glGenFramebuffers(1, ctypes.byref(fb)); gl.glBindFramebuffer(0x8D40, fb); gl.glFramebufferTexture2D(0x8D40, 0x8CE0, 0x0DE1, to, 0)
    for y0 in range(0, H, B):
        y1 = min(H, y0 + B)
        s0, s1 = max(0, y0 - 16), min(H, y1 + 16)                       # source / corrected rows
        g0, g1 = max(0, y0 - 10), min(H, y1 + 10)                       # green rows (even)
        m0, m1 = max(0, (y0 >> 1) - 4), min(bh, ((y1 - 1) >> 1) + 5)    # moment block rows
        gl.glBindTexture(0x0DE1, ts); gl.glPixelStorei(0x0CF5, 2); gl.glPixelStorei(0x0CF2, 8192)
        gl.glTexSubImage2D(0x0DE1, 0, 0, 0, W, s1 - s0, 0x8D94, 0x1403, raw[s0:].ctypes.data_as(ctypes.c_void_p)); gl.glPixelStorei(0x0CF2, 0)
        gl.glUseProgram(P[1]); u4(P[1], 'geo', W, H, 64, 0); u4(P[1], 'band', s0, s1 - s0, s0, 0); E.bindtex(P[1], 0, 'src', ts)
        gl.glBindBufferBase(0x90D2, 1, q); gl.glBindImageTexture(0, tc, 0, 0, 0, 0x88B9, 0x8236)
        gl.glDispatchCompute((W + 15) // 16, (s1 - s0 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        gl.glUseProgram(P[2]); u4(P[2], 'geo', W, H, 64, 0); u4(P[2], 'band', g0 // 2, (g1 - g0 + 1) // 2, s0, g0); E.bindtex(P[2], 0, 'src', tc)
        gl.glBindImageTexture(0, tg, 0, 0, 0, 0x88B9, 0x8236)
        gl.glDispatchCompute(((W + 1) // 2 + 15) // 16, ((g1 - g0 + 1) // 2 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        gl.glUseProgram(P[3]); u4(P[3], 'geo', W, H, 64, 0); u4(P[3], 'band', m0, m1 - m0, s0, g0); E.bindtex(P[3], 0, 'src', tc); E.bindtex(P[3], 1, 'grn', tg)
        gl.glBindImageTexture(0, tm, 0, 0, 0, 0x88B9, 0x8814)
        gl.glDispatchCompute(((W + 1) // 2 + 15) // 16, (m1 - m0 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        gl.glUseProgram(P[4]); u4(P[4], 'geo', W, H, 64, 0); u4(P[4], 'band', y0, y1 - y0, s0, g0); gl.glUniform1i(gl.glGetUniformLocation(P[4], b'oym'), m0)
        E.bindtex(P[4], 0, 'src', tc); E.bindtex(P[4], 1, 'grn', tg); E.bindtex(P[4], 2, 'mom', tm); gl.glBindBufferBase(0x90D2, 1, tb)
        gl.glBindImageTexture(0, to, 0, 0, 0, 0x88B9, 0x8D70)
        gl.glDispatchCompute((W // 8 + 15) // 16, (y1 - y0 + 15) // 16, 1); gl.glMemoryBarrier(0xFFFFFFFF)
        gl.glPixelStorei(0x0D02, 8192 // 8)                             # PACK_ROW_LENGTH in texels (16 bytes = 8 px)
        gl.glReadPixels(0, 0, W // 8, y1 - y0, 0x8D99, 0x1405, out[y0:].ctypes.data_as(ctypes.c_void_p)); gl.glPixelStorei(0x0D02, 0)
    err = gl.glGetError(); assert err == 0, hex(err)
    gl.glBindFramebuffer(0x8D40, 0); gl.glDeleteFramebuffers(1, ctypes.byref(fb))
    for t in (ts, tc, tg, tm, to): gl.glDeleteTextures(1, ctypes.byref(U(t)))
    for b in (q, tb): gl.glDeleteBuffers(1, ctypes.byref(U(b)))
    return out[:, :W]

if __name__ == '__main__':
    args = sys.argv[1:]; B = 512
    if args and args[0] == '--band': B = int(args[1]); args = args[2:]
    for p in args:
        raw = np.fromfile(p, np.uint16).reshape(6144, 8192); W, H = E.W, E.H
        ref = np.empty((H, W), np.uint16); qt = np.empty(3 * 4 * 24 * 32, np.float32)
        rc = E.ref.er_ref(raw.ctypes.data, W, H, None, None, ref.ctypes.data, qt.ctypes.data, 0)
        t = time.time(); g = er_gpu(raw, W, H, qt, B); t = time.time() - t
        d = np.abs(g.astype(np.int32) - ref.astype(np.int32))
        print(os.path.basename(p)[:30], f'band {B}: max diff {d.max()}, differ {(d > 0).mean() * 100:.4f} % ({t * 1000:.0f} ms llvmpipe)')
