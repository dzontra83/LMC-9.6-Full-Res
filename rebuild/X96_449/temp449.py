"""X96_449 stage (classes5 on X96_448d): acquire.apply 'open' calls x96zoom.start() (classes8) by reflection."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; CLS = 'Ljava/lang/Class;'; MTH = 'Ljava/lang/reflect/Method;'
NEWS = ['x96zoom', 'start']


def block():
    a = A()
    a.cs(1, 'x96zoom'); a.stat(CLS, 'forName', 1, 1)
    a.c(10, 0); a.e(0x23 | 0 << 8 | 10 << 12, TYPE('[Ljava/lang/Class;'))
    a.cs(10, 'start'); a.call(CLS, 'getMethod', 1, 1, 10, 0)
    a.c(10, 0); a.e(0x23 | 0 << 8 | 10 << 12, TYPE('[Ljava/lang/Object;'))
    a.call(MTH, 'invoke', None, 1, 10, 0)
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_448d' in old and 'X96_449' not in old, old
    new = old + '; X96_449 zoom chain UW / main / tele with the soft lens switch (off: x96_zoom449_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    (lg,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == 'X96_090 open camera ']
    at = lg - 5
    assert ao[at][0] == 0x0a22, hex(ao[at][0])                        # new-instance v10, StringBuilder
    assert ao[at - 3][0] & 255 == 0x6e and d.methods[ao[at - 3][1]][1] == 'rz'
    p.IN = {ap: {at: block()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
