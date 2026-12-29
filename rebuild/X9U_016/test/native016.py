#!/usr/bin/env python3
"""The RAW10 helper of X9U_016 (ARM code of libx96raw10.so, in unicorn) against numpy and against our step for two bytes per pixel (187, libx96cfa187.so out of the APK).
Every frame lies alone in its memory, its last pixel at the very end: one byte read or written outside stops the test.
Usage: python3 -B native016.py libx96raw10.so libx96cfa187.so      (needs numpy, unicorn)"""
import struct, sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / 'X96_481/test'))
import lib481
from unicorn import Uc
from unicorn.arm64_const import UC_CPU_ARM64_MAX
from lib481 import Lib
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc
bad = 0; rng = np.random.default_rng(16)
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)
def pack(a, rs, fill):
    h, w = a.shape; o = np.full((h, rs), fill, np.uint8); g = a.reshape(h, w // 4, 4)
    p = np.concatenate([(g >> 2).astype(np.uint8), (g[..., :1] & 3 | (g[..., 1:2] & 3) << 2 | (g[..., 2:3] & 3) << 4 | (g[..., 3:] & 3) << 6).astype(np.uint8)], 2); o[:, :w // 4 * 5] = p.reshape(h, -1); return o
def open_(o, w): h = o.shape[0]; g = o[:, :w // 4 * 5].reshape(h, w // 4, 5).astype(np.uint16); return np.stack([g[..., i] << 2 | g[..., 4] >> 2 * i & 3 for i in range(4)], 2).reshape(h, w)
def quad(a): o = np.empty_like(a); m = [0, 2, 1, 3]; [o.__setitem__((slice(m[r], None, 4), slice(m[c], None, 4)), a[r::4, c::4]) for r in range(4) for c in range(4)]; return o


class Phone:
    """the library with a JNIEnv that only knows buffers: address and size"""
    E, S, D = 0x58000000, 0x70000000, 0x90000000
    def __init__(s, lib):
        s.l = Lib(lib); u = s.u = s.l.u; u.mem_map(s.E, 0x4000); u.mem_write(s.E, struct.pack('<Q', s.E + 0x100)); u.mem_write(s.E + 0x100 + 230 * 8, struct.pack('<QQ', s.E + 0x2000, s.E + 0x2010))
        u.mem_write(s.E + 0x2000, bytes.fromhex('200040f9c0035fd6')); u.mem_write(s.E + 0x2010, bytes.fromhex('200440f9c0035fd6'))              # ldr x0, [x1] / [x1, 8]; ret
        s.n = 0
    def buf(s, area, data):
        """data ends at the end of a page, nothing behind it, nothing in front of its page"""
        n = len(data); full = -n % 4096 + n; s.u.mem_map(area, full); at = area + full - n; s.u.mem_write(at, data); s.n += 1; b = s.E + 0x3000 + 16 * s.n; s.u.mem_write(b, struct.pack('<QQ', at, n)); return b, at, n, full
    def drop(s, area, full): s.u.mem_unmap(area, full)


if __name__ == '__main__':
    p = Phone(sys.argv[1]); old = Lib(sys.argv[2])
    for w, h, rs in (4080, 3064, 5120), (4096, 3072, 5120), (4080, 3072, 5104), (4096, 3072, 5376), (4, 4, 5), (12, 4, 15), (16, 8, 20), (20, 4, 32), (4084, 8, 5105):
        a = rng.integers(0, 1024, (h, w), np.uint16); o = pack(a, rs, 0xA5); data = o.tobytes()[:rs * (h - 1) + w // 4 * 5]; assert np.array_equal(open_(o, w), a)
        b, at, n, f = p.buf(p.S, data); d, dat, dn, df = p.buf(p.D, b'\xEE' * (2 * w * h))
        r = p.l.call('Java_X96Raw10_unpack', p.E, 0, b, d, w, h, rs); g = np.frombuffer(bytes(p.u.mem_read(dat, dn)), np.uint16).reshape(h, w); ok('%dx%d, rows of %d: unpacked' % (w, h, rs), r == 1 and np.array_equal(g, a) and bytes(p.u.mem_read(at, n)) == data)
        r = p.l.call('Java_X96Raw10_quad', p.E, 0, b, w, h, rs); q = np.frombuffer(bytes(p.u.mem_read(at, n)) + b'\xA5' * (rs * h - n), np.uint8).reshape(h, rs); good = r == 1 and np.array_equal(open_(q, w), quad(a)) and (q[:, w // 4 * 5:] == 0xA5).all()
        if w == 4096 and rs == 5120:                                         # the step of the X300 Ultra on the same picture
            old.u.mem_map(0x70000000, 2 * w * h); old.u.mem_write(0x70000000, a.tobytes()); rr = old.call('Java_X96Cfa187_q', 0, 0, 0x70000000, w, h, 2 * w, 0); good &= rr == 1 and np.array_equal(np.frombuffer(bytes(old.u.mem_read(0x70000000, 2 * w * h)), np.uint16).reshape(h, w), quad(a))
        ok('   put in quad order, the space between the rows untouched', good); r = p.l.call('Java_X96Raw10_quad', p.E, 0, b, w, h, rs); ok('   and back', r == 1 and bytes(p.u.mem_read(at, n)) == data)
        if h == 8: ok('   too small a buffer, wrong numbers: refused', [p.l.call('Java_X96Raw10_unpack', p.E, 0, b, d, *x) & 0xffffffff for x in ((w, h + 4, rs), (w + 1, h, rs), (w, h, w // 4 * 5 - 1), (w, h - 1, rs))] == [0xfffffffe, 0xffffffff, 0xffffffff, 0xffffffff] and p.l.call('Java_X96Raw10_quad', p.E, 0, b, w, h + 4, rs) & 0xffffffff == 0xfffffffe and bytes(p.u.mem_read(at, n)) == data)
        p.drop(p.S, f); p.drop(p.D, df)
    print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bad)
