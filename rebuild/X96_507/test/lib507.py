"""fin507.c built for this machine, called as the phone does (JNI, two halves at the same time)."""
import ctypes, threading, time
import numpy as np
class Lib:
    def __init__(s, so):
        l = ctypes.CDLL(so); P, I = ctypes.c_void_p, ctypes.c_int; s.a, s.b, s.c, s.d = (l[n] for n in ('Java_X96Fine507_start', 'Java_X96Fine507_step', 'Java_X96Fine507_said', 'Java_X96Map507_warp'))
        s.a.argtypes = [P, P, ctypes.c_longlong] + [I] * 7 + [P]; s.b.argtypes = [P, P, I, I]; s.c.argtypes = [P, P, I]; s.d.argtypes = [P, P, ctypes.c_longlong] + [I] * 8 + [P]
        s.m = np.zeros(0, np.uint8); s.f = ctypes.CFUNCTYPE(P, P, P)(lambda e, o: s.m.ctypes.data), ctypes.CFUNCTYPE(ctypes.c_longlong, P, P)(lambda e, o: s.m.size); s.tab = (P * 233)(); s.tab[230], s.tab[231] = (ctypes.cast(f, P).value for f in s.f); s.e = P(ctypes.addressof(s.tab)); s.env = P(ctypes.addressof(s.e)); s.room = s.c(s.env, None, 3)
    def both(s, k, order=(1, 0), par=True):
        r = [0, 0]
        def g(h): r[h] = s.b(s.env, None, k, h)
        if not par: [g(h) for h in order]; return sum(r)
        t = threading.Thread(target=g, args=(1,)); t.start(); g(0); t.join(); return sum(r)
    def fine(s, pic, lens, sky=0, ys=None, par=True, order=(1, 0), room=None):
        """pic: h x w x 3 or h x bytes (then ys), changed in place -> (code, strength, tiles' pixels, what it says, ms per step)"""
        h, w = pic.shape[0], pic.shape[1] if pic.ndim == 3 else None; assert pic.flags.c_contiguous
        if ys is None: ys = w * 3
        s.m = np.zeros((s.room if room is None else room) if lens >= 0 else 0, np.uint8); r = s.a(s.env, None, pic.ctypes.data, w, h, 3, ys, 1, lens, sky, 1 if lens >= 0 else None); T = [time.time()]; n = t = 0
        if r == 0:
            if lens >= 0: s.both(0, order, par); T.append(time.time()); t = s.b(s.env, None, 1, 0); T.append(time.time()); n = s.both(2, order, par) if t > 0 else 0
            if sky and not (lens >= 0 and t > 0): s.both(3, order, par)
            T.append(time.time())
        said = [s.c(s.env, None, i) for i in range(3)]; s.b(s.env, None, 9, 0); s.m = np.zeros(0, np.uint8); return r, t, n, said, [round(1000 * (b - a)) for a, b in zip(T, T[1:])]
    def glow(s, m, W, H, room=None):
        c = m.shape[2] if m.ndim == 3 else 1; s.m = np.zeros(m.size if room is None else room, np.uint8); r = s.d(s.env, None, m.ctypes.data, m.shape[1], m.shape[0], c, m.shape[1] * c, 1, c, W, H, 1); s.m = np.zeros(0, np.uint8); return r
