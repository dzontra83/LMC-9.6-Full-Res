"""X96_451 (classes5 on X96_449c): CameraActivity.onStop logs why the window stopped (x96zoom.stopinfo() in classes8):
finishing, changing configuration (+ mask), window focus, multi-window, destroyed, keyguard, task id / root."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; CLS = 'Ljava/lang/Class;'; MTH = 'Ljava/lang/reflect/Method;'; STR = 'Ljava/lang/String;'
NEWS = ['x96zoom', 'stopinfo']


def block():   # before const-string v1, 'activity onStop (X96_326)'; v0, v1, v2 free
    a = A()
    a.cs(1, 'x96zoom'); a.stat(CLS, 'forName', 1, 1)
    a.c(2, 0); a.e(0x23 | 0 << 8 | 2 << 12, TYPE('[Ljava/lang/Class;'))
    a.cs(2, 'stopinfo'); a.call(CLS, 'getMethod', 1, 1, 2, 0)
    a.c(2, 0); a.e(0x23 | 0 << 8 | 2 << 12, TYPE('[Ljava/lang/Object;'))
    a.call(MTH, 'invoke', 0, 1, 2, 0)
    a.e(0x1f | 0 << 8, TYPE(STR)); a.stat(AC, 'lg', None, 0)
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_449' in old and 'X96_450' not in old and 'X96_451' not in old, old
    new = old + '; X96_451 onStop reason logging'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    (at,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == 'activity onStop (X96_326)']
    assert ao[at][0] == 0x011a and ao[at - 3][0] & 255 == 0x71 and d.methods[ao[at - 3][1]][1] == 'lg'
    p.IN = {ap: {at: block()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
