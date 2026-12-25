"""X96_466 (classes5 on X96_465): the photo info of a DCG shot shows the real ISO.

The vivo driver reports the DCG ISO 8x too high on the 35, 14 and 85 mm (docs/X96_DCG_FINDINGS.md), GCam copies it: his 35 mm DCG shot of
2026-12-23 21:49 says ISO 10133, the 50 MP shot of the same scene 685. The 200 mm has a single gain (x1) and stays as it is.
exif162, after its log line and before exif163 (v6 = Linl; shot, v7 = ExifInterface, v0 - v5 free, inside the catch-all):
  reference frame has a black level over 512 (= 14-bit DCG frame; 50 MP and normal 12 MP: 64), camera 3 / 4 / 5, no manual ISO
  -> ISO tag = (ISO + 4) / 8, at least 1.
Picture, exposure and merge are not touched. x96_dcgiso466_off.txt: old number."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, field, ops, RS, OBJ, INT, TYPE
p.INS = False
AC, EX, INL, PRO = 'Lacquire;', 'Lcom/google/android/libraries/camera/exif/ExifInterface;', 'Linl;', 'Lpro;'
OFF, MANUAL = 'x96_dcgiso466_off.txt', 'x96_manualiso238_off.txt'


def iso():
    a = A()
    a.skip_if_off(OFF, 'end', tmp=0)
    a.e(0x54 | 0 << 8 | 6 << 12, field(INL, 'f')); a.ifz(0, 'end')                      # v0 = metadata of the reference frame
    a.e(0x62 | 1 << 8, field(RS, 'SENSOR_DYNAMIC_BLACK_LEVEL'))
    a.call(PRO, 'a', 1, 0, 1, op=0x72)
    a.iof(2, 1, TYPE('[F')); a.ifz(2, 'end'); a.cast(1, TYPE('[F'))
    a.c(2, 0); a.bin(0x44, 1, 1, 2)                                                     # aget v1 = black of the first channel
    a.cf(2, 512.); a.bin(0x2d, 1, 1, 2); a.ifz(1, 'end', 0x3d)                          # cmpl-float, if-lez (NaN ends here too)
    a.call(PRO, 'b', 1, 0, op=0x72)
    for k in ('3', '4', '5'):
        a.cs(2, k); a.call(OBJ, 'equals', 2, 2, 1, kind=0); a.ifz(2, 'lens', 0x39)
    a.go('end')
    a.label('lens')
    a.stat('Ljava/lang/System;', 'getProperties', 2); a.prop(2, MANUAL, 3, 3); a.ifz(3, 'end', 0x39)      # a manual ISO stays as set
    a.e(0x60 | 1 << 8, field(EX, 'J')); a.call(EX, 'b', 2, 7, 1); a.ifz(2, 'end')
    a.call(INT, 'intValue', 3, 2, kind=0)
    a.e(0xd8 | 4 << 8, 3 | 4 << 8); a.e(0xdb | 4 << 8, 4 | 8 << 8)                      # v4 = (v3 + 4) / 8
    a.ifz(4, 'set', 0x3c); a.c(4, 1)
    a.label('set')
    a.stat(INT, 'valueOf', 5, 4, sig='(I)' + INT)
    a.call(EX, 'i', 5, 7, 1, 5); a.ifz(5, 'end')
    a.call(EX, 'y', None, 7, 5)
    a.msg(0, 1, 'X96_466 DCG photo info: ISO ', ('I', 3), ' / 8 = ', ('I', 4))
    a.label('end')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_465' in old and 'X96_466' not in old, old
    new = old + '; X96_466 DCG photo info ISO / 8 on 35 / 14 / 85 mm (off: x96_dcgiso466_off.txt)'
    ex = method(AC, 'exif162'); ren = {old: new}
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [OFF, 'X96_466 DCG photo info: ISO ', ' / 8 = ']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o = ops(ex)
    assert st(o, 32) == 'X96_162 JPEG_EXIF shotTime=' and o[156][:2] == [0x2071, method(AC, 'exif163')] and o[159][0] == 0x0e
    assert d.u2(d.codes[ex]) == 8 and d.u2(d.codes[ex] + 4) == 3
    p.IN[ex] = {156: iso()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN) | used[old], (old, new)
