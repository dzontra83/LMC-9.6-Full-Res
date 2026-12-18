#!/usr/bin/env python3
"""Exercise real guard290 C entry points; old processing functions are HOST_TEST stubs."""
import ctypes as C
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

D = Path(__file__).resolve().parent
lib = C.CDLL(str(D / 'guard290_host.so'))
# Hold the fake target for the duration of all calls.
target = C.CDLL(str(D / 'libgcastartup.so'))
lib.test_acquire.argtypes = []
lib.test_acquire.restype = C.c_int
lib.test_release.argtypes = []
lib.test_release.restype = None
P, I = C.c_void_p, C.c_int
lib.guard_er.argtypes = [P, I, I, I, I, P, P, P, I]
lib.guard_er.restype = I
lib.guard_nr.argtypes = [P] + [I] * 10
lib.guard_nr.restype = I

def collide(i):
    src = (C.c_uint16 * 4096)(*([73] * 4096))
    dst = (C.c_uint16 * 4096)(*([0x5555] * 4096))
    rgb = (C.c_ubyte * (64 * 64 * 3))(*([123] * (64 * 64 * 3)))
    before = bytes(dst), bytes(rgb)
    assert lib.guard_er(src, 64, 64, 64, 64, None, None, dst, 64) == -290
    assert lib.guard_nr(rgb, 64, 64, 3, 192, 1, 128, 128, 1, 0, 0) == -290
    assert (bytes(dst), bytes(rgb)) == before

assert lib.test_acquire() == 0
try:
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(collide, range(64)))
finally:
    lib.test_release()
assert lib.guard_er(None, 0, 0, 0, 0, None, None, None, 0) == 42
assert lib.guard_nr(None, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0) == 42
print('PASS 64 ER + 64 NR concurrent collisions: no buffer writes; calls resume after release')
