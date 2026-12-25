"""X96_465 (classes5 on X96_464): 14 mm EV in two steps - 0 outside, -0.25 in a room with daylight, -0.5 in lamp light.

Owner 2026-12-24: living room at 14:55 (viewfinder T 8.7e9) at -0.5 was too dark, picked -0.25 from the comparison. The evening rooms he called
too bright at 0 EV had T 4.6e10 - 8.1e10, they keep -0.5.
apply, 14 mm branch of X96_462, before its * 5/3 (v0 / v1 = T in ns * ISO, DCG already / 8, at most 1e11; v9 = ev230(T)):
  v9 = (ev230(T) + ev230(T / 10)) / 2, then * 5/3 as before
  = 0 up to 1e9, -0.25 from 2.5e9 to 1e10, -0.5 from 2.5e10 on, linear in log T between.
  Not later than 2.5e10: in DCG the viewfinder stops at ISO 6400, his evening room read only 2.4e10 there (6.6e10 in 50 MP).
x96_uwday465_off.txt: X96_462's curve (-0.5 from 2.5e9). x96_uwev462_off.txt: no 14 mm offset, as before."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops
p.INS = False
AC = 'Lacquire;'
OFF, OFF462 = 'x96_uwday465_off.txt', 'x96_uwev462_off.txt'


def two():                                                # v2 / v3, v6, v8 free; v0 / v1 (T), v5 (properties), v9 not
    a = A()
    a.skip_if_off(OFF, 'old', tmp=6)
    a.wide(2, 10); a.bin(0x9e, 2, 0, 2)                   # div-long v2, v0, v2 (v0 / v1 stay: the log prints T)
    a.stat(AC, 'ev230', 8, 2, 3, kind=0); a.bin(0xa6, 9, 9, 8)       # add-float v9, v9, v8
    a.cf(8, .5); a.bin(0xa8, 9, 9, 8)                     # mul-float v9, v9, v8
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_464' in old and 'X96_465' not in old, old
    new = old + '; X96_465 14 mm EV -0.25 in a room with daylight, -0.5 in lamp light (off: x96_uwday465_off.txt)'
    ap = method(AC, 'apply'); ren = {old: new}
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [OFF]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o = ops(ap)
    assert st(o, 1851) == OFF462 and o[1934][:2] == [0x2071, method(AC, 'ev230')] and o[1937][0] == 0x0a | 9 << 8 and o[1938][0] == 0x14 | 8 << 8 and o[1941][0] == 0xa8 | 9 << 8
    p.IN[ap] = {1938: two()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN) | used[old], (old, new)
