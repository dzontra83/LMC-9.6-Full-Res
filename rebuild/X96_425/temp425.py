"""X96_425 = 424 + main ZSL daylight EV offset 0 instead of -0.2 (230 curve), night levels unchanged.

Why: 2026-12-19 10:50 / 10:51 A/B, same overcast scene 29 s apart: 230 off (0 EV) median 79 vs 72, near-black 7.7 % vs
9.2 %, brightest 1 % at 222 vs 212, nothing clipped in either. The -0.2 only darkened shadows / midtones.

What: ev230(J)F (log10 of viewfinder ET*ISO -> EV):
  TET <= 1e9 (daylight):          -0.2  -> 0
  1e9 .. 2.5e9 (ramp):            -0.2 .. -0.3  -> 0 .. -0.3   (log10 9.0 .. 9.398)
  above (indoor / night):         unchanged (-0.3 plateau, ramp to 0 above 3.5e11)
Each change is a block inserted before the old instruction: when x96_day425_off.txt is set, the old code runs.
x96_mainev230_off.txt still turns the whole curve off.
Experimental menu: 6th checkbox 'Daylight ZSL -0.2 EV back (425 off)' = x96_day425_off.txt.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
AC = 'Lacquire;'
OFF = 'x96_day425_off.txt'
LABEL = 'Daylight ZSL -0.2 EV back (425 off)'
NEW = [OFF, LABEL]
SLOPE = -0.3 / 0.39794000867203705         # 0 at log10 9.0, -0.3 at log10 9.39794
ICPT = -SLOPE * 9.0


def dbl(x): return s.unpack('<q', s.pack('<d', x))[0]


def cw(a, r, x):                              # const-wide vAA, #+BBBBBBBBBBBBBBBB
    q = dbl(x) & 0xffffffffffffffff
    a.e(0x18 | r << 8, q & 0xffff, q >> 16 & 0xffff, q >> 32 & 0xffff, q >> 48 & 0xffff)


def off_check(a):
    a.cs(4, OFF); a.stat(AC, 'flag154', 4, 4, kind=0); a.ifz(4, 'old', 0x39)


def day_zero():                               # before pc 14 (return -0.2): v0:v1 = log10(TET) <= 9
    a = A(); off_check(a); a.c(4, 0); a.e(0x0f | 4 << 8); a.label('old'); return a


def ramp():                                   # before pc 27: 9 < log10 < 9.398
    a = A(); off_check(a)
    cw(a, 2, SLOPE); a.bin(0xad, 2, 2, 0)     # mul-double v2, v2, v0
    cw(a, 4, ICPT); a.bin(0xab, 2, 2, 4)      # add-double v2, v2, v4
    a.e(0x8c | 4 << 8 | 2 << 12); a.e(0x0f | 4 << 8)   # double-to-float v4, v2; return v4
    a.label('old'); return a


def menu_items():
    u = A(); u.c(6, 5); u.cs(7, LABEL); u.e(0x4d | 7 << 8, 4 | 6 << 8)
    u.cs(7, OFF); u.stat(AC, 'flag154', 7, 7, kind=0); u.e(0x4e | 7 << 8, 5 | 6 << 8)
    v = A(); v.c(2, 5); v.cs(3, OFF); v.e(0x4d | 3 << 8, 1 | 2 << 8)
    return u, v


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_424' in x]
    new = old + '; X96_425 main ZSL daylight EV 0 (was -0.2), night curve unchanged (Experimental off: x96_day425_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ev = method(AC, 'ev230')
    m1 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
    m2 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
    u, v = menu_items()
    p.IN = {ev: {14: day_zero(), 27: ramp()}, m1: {197: u}, m2: {29: v}}
    p.REPL = {m1: {126: [0x0313, 6]}, m2: {0: [0x0013, 6]}}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ev, m1, m2}, (old, new)
