#!/usr/bin/env python3
"""What the ARM library really makes of GCam's merge source, by running its own code in an emulator (unicorn), for all eight switch settings.

Usage: python3 -B lib479.py libx96cfa187.so libgcastartup.so      (GCam's library only as the source of its own merge program; nothing of it is kept)
Compared with the program X96Merge478 draws in its test, i.e. what is tested is what is used."""
import re, struct, sys
from pathlib import Path
from unicorn import Uc, UC_ARCH_ARM64, UC_MODE_ARM
from unicorn.arm64_const import UC_ARM64_REG_X0, UC_ARM64_REG_SP, UC_ARM64_REG_X30, UC_ARM64_REG_CPACR_EL1
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from patch479 import gcam_program, program, PRE, shader
REWRITE, SWITCH = 0x12244, 0x268e34      # x217_rewrite; the body of Java_X96Cfa187_s behind its wrapper


class Lib:
    def __init__(self, b):
        self.u = u = Uc(UC_ARCH_ARM64, UC_MODE_ARM); u.mem_map(0, 0x400000)
        ph, = struct.unpack_from('<Q', b, 32); n, = struct.unpack_from('<H', b, 56)
        for i in range(n):
            t, f, o, v, p, fs, ms, al = struct.unpack_from('<IIQQQQQQ', b, ph + 56 * i)
            if t == 1: u.mem_write(v, b[o:o + fs])
            if t == 2: dyn = dict(struct.unpack_from('<QQ', b, o + 16 * k) for k in range(fs // 16) if struct.unpack_from('<Q', b, o + 16 * k)[0])
        for k in range(dyn[8] // 24):                                      # pointers inside the library
            r, i, a = struct.unpack('<QQq', u.mem_read(dyn[7] + 24 * k, 24))
            if i == 1027: u.mem_write(r, struct.pack('<q', a))
        u.mem_map(0x1000000, 0x400000); u.mem_map(0x2000000, 0x10000); u.reg_write(UC_ARM64_REG_CPACR_EL1, 3 << 20)

    def call(self, f, *a):
        u = self.u
        for i, x in enumerate(a): u.reg_write(UC_ARM64_REG_X0 + i, x)
        u.reg_write(UC_ARM64_REG_SP, 0x1300000); u.reg_write(UC_ARM64_REG_X30, 0x2000000); u.emu_start(f, 0x2000000, count=80000000); return u.reg_read(UC_ARM64_REG_X0)

    def rewrite(self, src, mode):
        self.call(SWITCH, 0, 0, mode & ~1); u = self.u; u.mem_write(0x1300000, src + b'\0'); u.mem_write(0x1390000, b'\0' * 16)
        n = self.call(REWRITE, 0x1300000, len(src), 0x1340000, 0x40000, 0, 0x1390000); return bytes(u.mem_read(0x1340000, n)), struct.unpack('<i', u.mem_read(0x1390000, 4))[0]


def main():
    lib, gc = Path(sys.argv[1]).read_bytes(), sys.argv[2]; src = gcam_program(gc); l = Lib(lib); bad = 0; text = shader()
    for w in range(8):
        mode = 17 | (w & 1) << 6 | (w >> 1 & 1) << 7 | (w >> 2 & 1) << 9; got, what = l.rewrite(src.encode('latin-1'), mode); want = program(src, PRE(w), text).encode('latin-1')
        ok = got == want and what == 1; bad += not ok; print('W%d mode %4d: %d characters, %s' % (w, mode, len(got), 'the program of the test, character by character' if ok else 'DIFFERENT'))
        if not ok:
            k = next((i for i, (a, b) in enumerate(zip(got, want)) if a != b), min(len(got), len(want))); print(k, got[k - 80:k + 60], want[k - 80:k + 60])
    sys.exit(bad)


if __name__ == '__main__': main()
