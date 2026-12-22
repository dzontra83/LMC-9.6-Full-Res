"""X96_450d (classes5 on X96_450c): with x96_isz450_on.txt the 50 MP still requests carry NO forceSensorMode at all
(builder.set(key, null) removes it), so the session's 2x ISZ mode stays in force ("leave it as a session key").
450c's request value (10 / 21 / 5) is still computed and logged but then dropped here."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'
NEWS = ['X96_450d still burst: no forceSensorMode on the request (session 2x ISZ mode only)']


def block():   # before const-string v5, 'quick_save'; v3 = int[] value later passed to builder.set
    a = A()
    a.skip_if_off('x96_isz450_on.txt', 'on', tmp=5); a.go('end'); a.label('on')
    a.c(3, 0); a.log('X96_450d still burst: no forceSensorMode on the request (session 2x ISZ mode only)', tmp=5)
    a.label('end')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_450c' in old and 'X96_450d' not in old, old
    new = old + '; X96_450d no request forceSensorMode with ISZ (session only)'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    fm = method(AC, 'fire150'); fo = ops(fm)
    (q,) = [pc for pc, x in fo.items() if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_107 SR: no forceSensorMode')]
    at = q - 11
    assert fo[at][0] == 0x051a and d.strings[fo[at][1]] == 'quick_save', hex(fo[at][0])
    assert fo[at - 2][0] & 255 == 0x4b                               # aput v4, v3, v5 just before
    p.IN = {fm: {at: block()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {fm}, (old, new)
