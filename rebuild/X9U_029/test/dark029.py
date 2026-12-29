"""python3 dark029.py HOST.so IN.jpg/png OUT.png        runs dark029.c, built for this machine, on a picture (two threads, as on the phone)"""
import ctypes, sys, threading, time
import numpy as np
P = ctypes.c_void_p; I = ctypes.c_int


class Lib:
    """the functions as the phone calls them; env has the two entries of JNI that are used"""
    def __init__(s, so):
        s.l = ctypes.CDLL(__import__('os').path.abspath(so)); s.st, s.sp = s.l.Java_X96Dark029_start, s.l.Java_X96Dark029_step; s.st.argtypes = [P, P, ctypes.c_longlong, I, I, I, I, I, P]; s.sp.argtypes = [P, P, I, I]
        s.f = ctypes.CFUNCTYPE(P, P, P)(lambda e, o: s.room.ctypes.data), ctypes.CFUNCTYPE(ctypes.c_longlong, P, P)(lambda e, o: s.room.nbytes); s.t = (P * 233)(); s.t[230], s.t[231] = (ctypes.cast(f, P).value for f in s.f); s.e = P(ctypes.addressof(s.t)); s.env = P(ctypes.addressof(s.e))
    def both(s, k):
        r = [0, 0]; t = threading.Thread(target=lambda: r.__setitem__(1, s.sp(s.env, None, k, 1))); t.start(); r[0] = s.sp(s.env, None, k, 0); t.join(); return sum(r)
    def __call__(s, a, xs=3, pad=0):
        h, w = a.shape[:2]; b = np.full((h, w * xs + pad), 77, np.uint8); [b[:, c:w * xs:xs].__setitem__(slice(None), a[..., c]) for c in range(3)]; s.room = np.zeros(1024 * (h // 8) * 8, np.float32); s.ms = []
        r = s.st(s.env, None, b.ctypes.data, w, h, xs, w * xs + pad, 1, P(1)); assert r == 0, r; s.n = []
        for k in range(8): t = time.time(); s.n.append(s.both(k)); s.ms.append(round((time.time() - t) * 1000))
        s.sp(s.env, None, 9, 0); s.rest = [b[:, w * xs:], b[:, 3:w * xs:4] if xs == 4 else b[:0]]; return np.stack([b[:, c:w * xs:xs] for c in range(3)], -1)


if __name__ == '__main__':
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None; a = np.asarray(Image.open(sys.argv[2]).convert('RGB')); L = Lib(sys.argv[1]); o = L(a); print('dark cells %d, changed cells %d, pixels %d, ms %s' % (L.n[0], L.n[5], L.n[7], L.ms)); Image.fromarray(o).save(sys.argv[3], compress_level=1)
