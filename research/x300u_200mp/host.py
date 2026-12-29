"""cell513.c on this machine: sort(frame, red, blue) -> frame in order R G / G B, order found, gains. ADD=8 python3 ... tries another offset (the build has 64)"""
import ctypes, numpy as np, os, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__)); src = os.path.join(here, '../../rebuild/X96_513/test/host513.c'); add = os.environ.get('ADD', '64'); so = os.path.join(tempfile.mkdtemp(), 'host.so')
subprocess.run(['gcc', '-O2', '-shared', '-fPIC', '-DADD=%s.f' % add, '-o', so, src, '-lpthread', '-lm'], check=True)
L = ctypes.CDLL(so); L.x_need.restype = ctypes.c_long; L.x_set.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_int, ctypes.c_void_p, ctypes.c_long, ctypes.c_int, ctypes.c_float, ctypes.c_float]; L.x_gain.restype = ctypes.POINTER(ctypes.c_float)
def sort(f, red, blue, threads=2):
    f = np.ascontiguousarray(f, dtype=np.uint16).copy(); h, w = f.shape; n = L.x_need(w, h, threads); r = np.zeros(n, np.uint8); assert L.x_set(f.ctypes.data, 2 * w, w, h, r.ctypes.data, n, threads, red, blue) == 0
    o = L.x_step(0, 0, 0); L.x_all(threads); return f, o, np.ctypeslib.as_array(L.x_gain(), (24, 32, 16)).copy()
