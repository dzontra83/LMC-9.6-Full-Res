"""big511.c built for this machine, called as the phone does (JNI, two halves at the same time)."""
import ctypes, threading, time
import numpy as np
class Lib:
    def __init__(s, so):
        l = ctypes.CDLL(so); P, I = ctypes.c_void_p, ctypes.c_int; s.a, s.b, s.c = (l['Java_X96Big511_' + n] for n in ('start', 'step', 'said'))
        s.a.argtypes = [P, P, ctypes.c_longlong] + [I] * 6 + [P]; s.b.argtypes = [P, P, I, I]; s.c.argtypes = [P, P, I]
        s.m = np.zeros(0, np.uint8); s.f = ctypes.CFUNCTYPE(P, P, P)(lambda e, o: s.m.ctypes.data), ctypes.CFUNCTYPE(ctypes.c_longlong, P, P)(lambda e, o: s.m.size); s.tab = (P * 233)(); s.tab[230], s.tab[231] = (ctypes.cast(f, P).value for f in s.f)
        s.e = P(ctypes.addressof(s.tab)); s.env = P(ctypes.addressof(s.e)); s.room = s.c(None, None, 3)
    def both(s, k, order=(1, 0), par=True):
        r = [0, 0]
        def g(h): r[h] = s.b(s.env, None, k, h)
        if not par: [g(h) for h in order]; return sum(r)
        t = threading.Thread(target=g, args=(1,)); t.start(); g(0); t.join(); return sum(r)
    def fine(s, pic, lens, ys=None, par=True, order=(1, 0), room=None):
        """pic: h x w x 3 or h x bytes (then ys), changed in place -> (code, strength in 1000ths, pixels looked at closely, [grain, sharpness], ms per step)"""
        h, w = pic.shape[0], pic.shape[1] if pic.ndim == 3 else None; assert pic.flags.c_contiguous
        if ys is None: ys = w * 3
        s.m = np.zeros(s.room if room is None else room, np.uint8); r = s.a(s.env, None, pic.ctypes.data, w, h, 3, ys, 1, lens, 1); T = [time.time()]; n = t = 0
        if r == 0: s.both(0, order, par); T.append(time.time()); t = s.b(s.env, None, 1, 0); T.append(time.time()); n = s.both(2, order, par) if t > 0 else 0; T.append(time.time())
        said = [s.c(s.env, None, i) for i in range(2)]; s.b(s.env, None, 9, 0); s.m = np.zeros(0, np.uint8); return r, t, n, said, [round(1000 * (b - a)) for a, b in zip(T, T[1:])]
