"""X96_452 (classes5 on X96_451): tele / 200 mm ZSL night shutter up to 1/8 s.

X96_421b caps the 50 MP tele ZSL at ISO 3200 (HAL ceiling) and moves the rest of the viewfinder exposure into the
shutter, but only up to 1/15 s. 2026-12-22 22:44 log: GCam asked 1/15 s ISO 5100, shot 1/15 s ISO 3200 (Ray: 1/15 s
ISO 6400) -> about 0.7-1 EV darker. 452 raises the 421b shutter cap (v6 at balET254 / balISO254 pc 38) from 66.7 ms
to 125 ms. Still never brighter than the viewfinder (target = min(VET, cap) * VISO), ISO still <= 3200.
Off (back to 1/15 s): x96_tele452_off.txt."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops
p.INS = False
AC = 'Lacquire;'
OFF = 'x96_tele452_off.txt'
CAP = 125000000; OLD = 66666667


def back():                # at 421b 'common' (pc 41): v0 = props, v1 / v2 free
    a = A()
    a.cs(2, OFF); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'k')
    a.e(0x0617, OLD & 0xffff, OLD >> 16)                 # const-wide/32 v6, 66.7 ms
    a.label('k')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_451' in old and 'X96_452' not in old, old
    new = old + '; X96_452 tele / 200 mm ZSL night shutter up to 1/8 s at ISO 3200 (off: x96_tele452_off.txt)'
    p.strings = sorted(set(d.strings + [new, OFF]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    ms = set()
    for nm in ('balET254', 'balISO254'):
        m = method(AC, nm); o = ops(m)
        assert o[38] == [0x0617, OLD & 0xffff, OLD >> 16], (nm, o[38])
        assert o[41][0] & 255 == 0x1a and d.strings[o[41][1]] == 'X96MANUALNS', (nm, o[41])
        p.REPL[m] = {38: [0x0617, CAP & 0xffff, CAP >> 16]}
        p.IN[m] = {41: back()}
        ms.add(m)
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), ms, (old, new)
