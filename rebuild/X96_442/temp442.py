"""X96_442 classes5: acquire.rg (final RGB of every photo, after GCam's native finish) publishes System property
X96RG442 = Long(elapsedRealtimeNanos). The soft lens switch (classes7) waits for it before re-patching libgcam
(RamPatcher) while an earlier photo is still processing."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops

p.INS = False
AC = 'Lacquire;'


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_429' in old
    new = old + '; X96_442 final-RGB stamp for lens-switch patch timing'
    p.strings = sorted(set(d.strings + [new, 'X96RG442']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    rg = method(AC, 'rg')
    o = ops(rg)
    assert o[0][0] & 255 == 0x71 and o[3][0] == 0x000b and o[4][0] & 255 == 0x22
    a = A()
    a.stat('Ljava/lang/System;', 'getProperties', 2)
    a.stat('Ljava/lang/Long;', 'valueOf', 3, 0, 1, sig='(J)Ljava/lang/Long;')
    a.cs(4, 'X96RG442')
    a.call('Ljava/util/Map;', 'put', None, 2, 4, 3, op=0x72)
    p.IN = {rg: {4: a}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {rg}, (old, new)
