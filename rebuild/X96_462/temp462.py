"""X96_462 (classes5 on X96_461): 14 mm EV by scene light - -0.5 EV indoors, 0 in daylight, in 50 MP and in DCG.

Owner 2026-12-24: the fixed -0.5 EV of the XML (HEX slots 4 + 5) is right indoors but too dark outside (11:36, 14 000 - 16 500 lux:
GCam wanted 1.79 ms, got 1.29 ms, nothing clipped). "-0.5 use only indoor".

apply, AeShotParams.g(F) site, old pc 1831 (v13 = AeShotParams, v14 = the slider's Float): camera 4 gets its own branch before the
50 MP / HDR+E tests of the 230 / 231 rule, so it works in every mode, as the XML patch did.
  T = X96VET * X96VISO of the viewfinder; / 8 in DCG (X96DCG339 = '4': the driver's DCG ISO is 8x too high); at most 1e11
  EV = ev230(T) * 5/3: 0 up to 1e9 (about 2000 lux), -0.5 from 2.5e9 (about 800 lux) on, linear in log T between; no return to 0 in the dark
  then the shared tail at 2040 (adds it to the slider, logs a change).
No offset with a manual shutter (as 230), without a meter, or with x96_uwev462_off.txt. The XML must have the original bytes at slot 5."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE, OBJ, INT, LONG
p.INS = False
AC = 'Lacquire;'
OFF = 'x96_uwev462_off.txt'
CAP, FACTOR, TAIL = 100_000_000_000, 5 / 3, 2040
TEXT = {'X96_230/231 ZSL EV offset (main 3 / tele 5) x100=': 'X96_230/231/462 EV offset (main 3 / UW 4 / tele 5) x100='}


def wide(a, r, v): a.e(0x18 | r << 8, *(v >> 16 * i & 65535 for i in range(4)))          # const-wide


def uw():                                                 # v0-v3, v5-v10 are free here; v11, v12 are not
    a = A()
    a.stat('Ljava/lang/System;', 'getProperties', 5)
    a.prop(5, 'X96ID', 7, 6); a.ifz(7, 'old', 0x38)
    a.cs(6, '4'); a.call(OBJ, 'equals', 8, 6, 7, kind=0); a.ifz(8, 'old', 0x38)
    a.skip_if_off(OFF, 'old', tmp=6)
    a.prop(5, 'X96MANUALNS', 7, 6); a.ifz(7, 'old', 0x39)
    a.prop(5, 'X96VET', 7, 6); a.iof(8, 7, TYPE(LONG)); a.ifz(8, 'old', 0x38); a.cast(7, TYPE(LONG)); a.call(LONG, 'longValue', 0, 7, kind=1)
    a.prop(5, 'X96VISO', 7, 6); a.iof(8, 7, TYPE(INT)); a.ifz(8, 'old', 0x38); a.cast(7, TYPE(INT)); a.call(INT, 'intValue', 8, 7, kind=0)
    a.e(0x81 | 2 << 8 | 8 << 12); a.bin(0x9d, 0, 0, 2)               # int-to-long v2, v8; mul-long v0, v0, v2
    a.prop(5, 'X96DCG339', 7, 6); a.cs(6, '4'); a.call(OBJ, 'equals', 8, 6, 7, kind=0); a.ifz(8, 'mp', 0x38)
    a.c(8, 3); a.e(0xc4 | 0 << 8 | 8 << 12)                          # shr-long/2addr v0, v8
    a.label('mp')
    wide(a, 2, CAP); a.bin(0x31, 8, 0, 2); a.ifz(8, 'cap', 0x3d); a.e(0x04 | 0 << 8 | 2 << 12)   # T > cap -> move-wide v0, v2
    a.label('cap')
    a.wide(2, 0); a.bin(0x31, 8, 0, 2); a.ifz(8, 'old', 0x3d)        # T <= 0
    a.stat(AC, 'ev230', 9, 0, 1, kind=0)
    a.cf(8, FACTOR); a.bin(0xa8, 9, 9, 8)                            # mul-float v9, v9, v8
    a.go(TAIL)
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_461' in old and 'X96_462' not in old, old
    new = old + '; X96_462 14 mm EV -0.5 indoors, 0 in daylight, 50 MP and DCG (off: x96_uwev462_off.txt; XML without the 14 mm EV patch)'
    ap = method(AC, 'apply'); ren = dict(TEXT); ren[old] = new
    for t in TEXT: assert used[t] == {ap}, t
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [OFF]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o = ops(ap)
    assert o[1823][0] == 0x20 | 1 << 8 | 13 << 12 and d.types[o[1823][1]].endswith('/AeShotParams;')
    assert o[1827][0] == 0x20 | 8 << 8 | 14 << 12 and d.types[o[1827][1]] == 'Ljava/lang/Float;'
    assert o[1831][:2] == [0x0071, method(AC, 'on')] and o[TAIL][0] == 0x1f | 14 << 8 and st(o, 2174) == 'x96_bright291_on.txt'
    p.IN[ap] = {1831: uw()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN), (old, new)
