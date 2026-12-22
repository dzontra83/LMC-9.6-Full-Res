"""X96_450b test (classes5 on X96_449d): 2x in-sensor zoom with quad Bayer output (GR1 keeps its quad path).
In acquire.apply's session-key block (before the camera 9 extLensInfo key): with Download/x96_isz450_on.txt the session
parameter vivo.control.forceSensorMode = 10 on camera 3 (35 -> 70 mm), 21 on camera 4 (14 -> 28 mm), 5 on camera 5
(85 -> 170 mm). All three are "2x ISZ (Quad Bayer)" in the X300U community list (2026-12-21)."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; KEY = 'Landroid/hardware/camera2/CaptureRequest$Key;'; INT = 'Ljava/lang/Integer;'
LENS = (('3', 10), ('4', 21), ('5', 5))
NEWS = ['x96_isz450_on.txt', 'X96_450b session vivo.control.forceSensorMode=', ' on camera ', ' (2x in-sensor zoom, quad Bayer)'] + [c for c, _ in LENS]


def block():
    a = A()
    a.skip_if_off('x96_isz450_on.txt', 'on', tmp=1); a.go('end'); a.label('on')
    for i, (cid, m) in enumerate(LENS):
        a.cs(1, cid); a.call(OBJ, 'equals', 1, 1, 0, kind=0); a.ifz(1, 'n%d' % i)
        a.c(3, m); a.go('set'); a.label('n%d' % i)
    a.go('end')
    a.label('set')
    a.e(0x22 | 2 << 8, TYPE(KEY))
    a.cs(4, 'vivo.control.forceSensorMode'); a.e(0x1c | 5 << 8, TYPE(INT))
    a.call(KEY, '<init>', None, 2, 4, 5, op=0x70)
    a.stat(INT, 'valueOf', 4, 3, sig='(I)' + INT)
    a.call('Lpic;', 'q', None, 14, 2, 4)
    a.msg(5, 1, 'X96_450b session vivo.control.forceSensorMode=', (OBJ, 4), ' on camera ', (OBJ, 0), ' (2x in-sensor zoom, quad Bayer)')
    a.label('end')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_449' in old and 'X96_450' not in old, old
    new = old + '; X96_450b 2x ISZ quad Bayer test: session forceSensorMode 35 mm 10 / 14 mm 21 / 85 mm 5 (x96_isz450_on.txt)'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    ext = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == 'vivo.control.extLensInfo']
    assert len(ext) == 2, ext
    at = ext[1] - 10                                              # const-string v1, '9' before the second extLensInfo
    assert ao[at][0] == 0x011a and d.strings[ao[at][1]] == '9', (hex(ao[at][0]), d.strings[ao[at][1]])
    assert ao[at - 3][0] & 255 == 0x71 and d.methods[ao[at - 3][1]][1] == 'lg'
    p.IN = {ap: {at: block()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
