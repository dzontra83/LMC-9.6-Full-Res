#!/usr/bin/env python3
"""The frame copy of X200U_V3_0 (ARM code of libx96twin.so, in unicorn): source and copy lie alone in their memory, one byte read or written outside stops the test.
Usage: python3 -B native200.py libx96twin.so      (needs numpy, unicorn)"""
import sys
from pathlib import Path
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R / 'X96_481/test'))
import lib481
from unicorn import Uc, UC_HOOK_CODE
from unicorn.arm64_const import *
from lib481 import Lib
def _uc(*a): u = Uc(*a); u.ctl_set_cpu_model(UC_CPU_ARM64_MAX); return u
lib481.Uc = _uc
SRC, DST, ROW, bad = 0x70000000, 0x90000000, 16384, 0
def ok(what, good, more=''):
    global bad; bad += not good; print('%s %s%s' % ('ok   ' if good else 'WRONG', what, more and ': ' + more), flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(200)
    for what, w, h, row in ('35 and 14 mm', 8192, 6144, 16384), ('85 mm', 8160, 6144, 16320), ('85 mm, if its rows were longer', 8160, 6144, 16384), ('odd rows', 1001, 64, 2048):
        l = Lib(sys.argv[1]); s = rng.integers(0, 65536, (h, row // 2), np.uint16); n, m = row * h, ROW * h; assert n % 4096 == 0 and m % 4096 == 0
        l.u.mem_map(SRC, n); l.u.mem_write(SRC, s.tobytes()); l.u.mem_map(DST, m); l.u.mem_write(DST, b'\xa5' * m)
        for k in range(4): a, b = (h * k // 4) & ~7, h if k == 3 else (h * (k + 1) // 4) & ~7; l.call('Java_X96Twin_copy', 0, 0, DST, SRC, row, w, a, b)
        d = np.frombuffer(bytes(l.u.mem_read(DST, m)), np.uint16).reshape(h, ROW // 2); ok(what + ': every pixel', np.array_equal(d[:, :w], s[:, :w]) and np.array_equal(np.frombuffer(bytes(l.u.mem_read(SRC, n)), np.uint16).reshape(s.shape), s))
        if w < ROW // 2: ok('   what is left of a row goes on in the same order of colours', np.array_equal(d[:, w:], d[:, w - 4:-4]))
    # memory: the calls to the system
    l = Lib(sys.argv[1]); seen, state = [], [0, None]
    def step(u, at, n, _):                                                      # right before every instruction; the harness answers the calls itself (mmap: a real address)
        if state[0] and state[1] is not None: u.reg_write(UC_ARM64_REG_X0, state[1])
        state[0] = bytes(u.mem_read(at, 4)) == b'\x01\0\0\xd4'
        if state[0]: seen.append([u.reg_read(r) for r in (UC_ARM64_REG_X8, UC_ARM64_REG_X0, UC_ARM64_REG_X1, UC_ARM64_REG_X2, UC_ARM64_REG_X3, UC_ARM64_REG_X4, UC_ARM64_REG_X5)])
    l.u.hook_add(UC_HOOK_CODE, step); size = ROW * 6144; M = (1 << 64) - 1
    r = l.call('Java_X96Twin_make', 0, 0, size) & M; ok('memory: mmap(0, size, read | write, private | anonymous, -1, 0), then a hint for large pages', r and seen == [[222, 0, size, 3, 0x22, M, 0], [233, r, size, 14, 0, 0, 0]], str([[hex(y) for y in x] for x in seen]))
    seen.clear(); state[1] = M - 11; r = l.call('Java_X96Twin_make', 0, 0, size); state[1] = None; ok('no memory (-ENOMEM): 0', r == 0 and len(seen) == 1)
    seen.clear(); l.call('Java_X96Twin_drop', 0, 0, 0x7a00000000, size); l.call('Java_X96Twin_drop', 0, 0, 0, size); ok('given back: munmap, once', [x[:3] for x in seen] == [[215, 0x7a00000000, size]], str([[hex(y) for y in x] for x in seen]))
    print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bad)
