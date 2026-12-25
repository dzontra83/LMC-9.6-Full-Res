#!/usr/bin/env python3
"""Runs the libraries' own ARM code (unicorn) for the highlight stretch: every brightness p of the brightest 0.1 % from 0 to 255, on a picture that holds every grey level from 0 to 255.

Usage: python3 -B lib481.py OLD_DIR NEW_DIR      (each with libtbin.so and libx96cfa187.so)
Right means: a brighter pixel never comes out darker, and nothing changes against the old library except for p = 150 and 151."""
import struct, sys
from pathlib import Path
import numpy as np
from unicorn import Uc, UC_ARCH_ARM64, UC_MODE_ARM, UC_HOOK_INTR
from unicorn.arm64_const import *
N = 256


class Lib:
    def __init__(s, path):
        b = Path(path).read_bytes(); s.u = u = Uc(UC_ARCH_ARM64, UC_MODE_ARM); u.mem_map(0, 0x8000000); ph = struct.unpack_from('<Q', b, 32)[0]; s.sym = {}; dyn = {}
        for i in range(struct.unpack_from('<H', b, 56)[0]):
            t, f, o, v, p, fs, ms, al = struct.unpack_from('<IIQQQQQQ', b, ph + 56 * i)
            if t == 1: u.mem_write(v, b[o:o + fs])
            if t == 2: dyn = dict(struct.unpack_from('<QQ', b, o + 16 * k) for k in range(fs // 16))
        for k in range(dyn.get(8, 0) // 24):
            r, i, a = struct.unpack('<QQq', u.mem_read(dyn[7] + 24 * k, 24))
            if i == 1027: u.mem_write(r, struct.pack('<q', a))
        so, n = struct.unpack_from('<Q', b, 40)[0], struct.unpack_from('<H', b, 60)[0]; S = [struct.unpack_from('<IIQQQQIIQQ', b, so + 64 * i) for i in range(n)]
        for x in S:
            if x[1] == 11:
                for k in range(x[5] // 24):
                    nm, inf, oth, shn, val, sz = struct.unpack_from('<IBBHQQ', b, x[4] + 24 * k); q = S[x[6]][4] + nm; s.sym[b[q:b.index(b'\0', q)].decode()] = val
        u.mem_map(0x10000000, 0x4000000); u.mem_map(0x20000000, 0x200000); u.mem_map(0x30000000, 0x20000000); u.mem_map(0x60000000, 0x1000); s.heap = 0x30000000
        u.reg_write(UC_ARM64_REG_CPACR_EL1, 3 << 20); u.hook_add(UC_HOOK_INTR, s.svc)

    def svc(s, u, no, d):                       # system calls: mmap gives memory, everything else "not there"
        if u.reg_read(UC_ARM64_REG_X8) == 222: n = u.reg_read(UC_ARM64_REG_X1) + 0xfff & ~0xfff; u.reg_write(UC_ARM64_REG_X0, s.heap); s.heap += n; assert s.heap < 0x50000000
        else: u.reg_write(UC_ARM64_REG_X0, (1 << 64) - 2)

    def call(s, name, *a):
        u = s.u; sp = 0x20180000
        for i in range(8): u.reg_write(UC_ARM64_REG_X0 + i, a[i] if i < len(a) else 0)
        for i, v in enumerate(a[8:]): u.mem_write(sp + 8 * i, struct.pack('<Q', v))
        u.reg_write(UC_ARM64_REG_SP, sp); u.reg_write(UC_ARM64_REG_X30, 0x60000000); u.emu_start(s.sym[name], 0x60000000); r = u.reg_read(UC_ARM64_REG_X0) & 0xffffffff; return r - (r >> 31 << 32)


def grey(p):
    """N x N: what the code samples (every 4th pixel and row) is p, with 3 of 4096 samples brighter (white) and some darker; everything between holds all levels"""
    a = (np.arange(N * N) * 7 % 256).astype(np.uint8).reshape(N, N); s = np.full((N // 4, N // 4), p, np.uint8); s[:20] = p // 2; s[-1, -3:] = 255; a[::4, ::4] = s; return a


def curve(a, b):
    f = np.full(256, -1); f[a.ravel()] = b.ravel(); assert (f[a] == b).all() and (f >= 0).all(); return f


T, C = 'Java_TemporalBinning_00024N_', 'Java_X96Cfa187_'
def rgb(l, a): i = np.repeat(a[..., None], 3, 2).tobytes(); l.u.mem_write(0x10000000, i); l.call(T + 'y', 0, 0, 0x10000000, N, N, 3, 3 * N, 1, 3, 256); o = np.frombuffer(bytes(l.u.mem_read(0x10000000, 3 * N * N)), np.uint8).reshape(N, N, 3); assert (o[..., 0] == o[..., 1]).all() and (o[..., 0] == o[..., 2]).all(); return o[..., 0], l.call(T + 'h', 0, 0)
def yuv(l, a, n, h): l.u.mem_write(0x10000000, a.tobytes()); l.u.mem_write(0x11000000, b'\x80' * (N * N // 2)); l.call(n, 0, 0, 0x10000000, N, N, 1, N, 0x11000000, N // 2, N // 2, 2, N, 1, 0); return np.frombuffer(bytes(l.u.mem_read(0x10000000, N * N)), np.uint8).reshape(N, N), l.call(h, 0, 0)


def main():
    old, new = ({k: Lib(Path(d) / k) for k in ('libtbin.so', 'libx96cfa187.so')} for d in sys.argv[1:3]); bad = 0
    for what, lib, run in (('final RGB (every photo)', 'libtbin.so', rgb), ('YUV, libtbin', 'libtbin.so', lambda l, a: yuv(l, a, T + 'x', T + 'h')), ('YUV with shoulder', 'libx96cfa187.so', lambda l, a: yuv(l, a, C + 'x', C + 'v'))):
        R = []; wrong_old = []; wrong_new = []; differ = []; same_as_input = []
        for p in range(256):
            a = grey(p); (o, ho), (n, hn) = run(old[lib], a), run(new[lib], a); fo, fn = curve(a, o), curve(a, n)
            if (np.diff(fo) < 0).any(): wrong_old.append(p)
            if (np.diff(fn) < 0).any(): wrong_new.append(p)
            if (fo != fn).any(): differ.append(p); same_as_input.append(bool((fn == np.arange(256)).all()))
            if p in (149, 150, 151, 152, 184): print('   p %d  old: log %7d, levels 128 134 140 146 150 160 -> %s | new: log %6d -> %s' % (p, ho, fo[[128, 134, 140, 146, 150, 160]].tolist(), hn, fn[[128, 134, 140, 146, 150, 160]].tolist()))
        ok = wrong_new == [] and differ == [150, 151] and all(same_as_input); bad += not ok
        print('%s: %s | brighter comes out darker, old: p = %s, new: %s | changed: p = %s, these stay as they came: %s' % ('ok   ' if ok else 'WRONG', what, wrong_old, wrong_new or 'none', differ, all(same_as_input)), flush=True)
    sys.exit(bad)


if __name__ == '__main__': main()
