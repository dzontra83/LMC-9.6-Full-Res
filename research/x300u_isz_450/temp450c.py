"""X96_450c (classes5 on X96_450b): the 50 MP still burst uses the 2x ISZ quad mode too.
fire150 puts vivo.control.forceSensorMode (int[1]) on every still request: main 3, tele 1, UW 4 (full readout). With
Download/x96_isz450_on.txt the value becomes the session's 2x quad Bayer mode: main 10, UW 21, tele 5."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
NEWS = ['X96_450c still burst: 2x in-sensor zoom sensor mode (quad Bayer)']


def block():   # v6 = X96ID (may be null), v4 = mode for aput, v5 free
    a = A()
    a.skip_if_off('x96_isz450_on.txt', 'on', tmp=5); a.go('end'); a.label('on')
    a.ifz(6, 'end')
    for i, (cid, m) in enumerate((('5', 5), ('4', 21), ('3', 10))):
        a.cs(5, cid); a.call(OBJ, 'equals', 5, 5, 6, kind=0); a.ifz(5, 'n%d' % i)
        a.c(4, m); a.go('set'); a.label('n%d' % i)
    a.go('end')
    a.label('set'); a.log('X96_450c still burst: 2x in-sensor zoom sensor mode (quad Bayer)', tmp=5)
    a.label('end')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_450b' in old and 'X96_450c' not in old, old
    new = old + '; X96_450c still burst in the 2x ISZ mode too'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    fm = method(AC, 'fire150'); fo = ops(fm)
    (q,) = [pc for pc, x in fo.items() if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_107 SR: no forceSensorMode')]
    at = q - 14                                                    # const/4 v5, 0 before aput v4, v3, v5
    assert fo[at][0] == 0x0512 and fo[at + 1][0] & 255 == 0x4b, (hex(fo[at][0]), hex(fo[at + 1][0]))
    assert d.strings[fo[at - 28][1]] == 'X96ID' if (fo[at - 28][0] & 255) == 0x1a else True
    p.IN = {fm: {at: block()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {fm}, (old, new)
