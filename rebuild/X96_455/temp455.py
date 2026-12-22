"""X96_455 (classes5 on X96_452; replaces 453 / 454): per-camera correction of the driver black in 12 MP (DCG) mode.

Hook: acquire.apply's X96_375 branch (GCam's per-frame black: driver SENSOR_DYNAMIC_BLACK_LEVEL chosen over LMC 1024).
Dark frames (lens covered, GCam DNG, 2026-12-22):
- tele (X96ID 5), 23:09, sensor ISO 6400: R / Gr / Gb / B = 1024.8; driver 1030.75 -> driver - 6.0 on all channels (= 454).
- main (X96ID 3), 23:16, sensor ISO 3200, 1/12.5 s: DNG black 1928.36 / 1928.36 / 1928.83 / 1928.36 (= driver 1025.5 /
  1025.5 / 1025.75 / 1025.5 x 1.8804), measured 1927.32 / 1927.39 / 1927.06 / 1927.25 -> driver too high by
  0.55 / 0.52 / 0.94 / 0.59 sensor DN -> driver - 0.5 (R, Gr, B), - 1.0 (Gb).
  Small, but the main scene shot (23:15:43, ISO 20000) had blue clipped to 0 in 39 % of pixels (olive shadows).
Other cameras keep the driver value. Off: x96_teleblack454_off.txt (tele), x96_mainblack455_off.txt (main).
Channel order = CFA RGGB (R, Gr, Gb, B)."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
OFF5 = 'x96_teleblack454_off.txt'; OFF3 = 'x96_mainblack455_off.txt'
SUB5 = (0x40c0, 0x40c0, 0x40c0, 0x40c0)   # 6.0 x4
SUB3 = (0x3f00, 0x3f00, 0x3f80, 0x3f00)   # 0.5, 0.5, 1.0, 0.5


def sub(a, hi4):
    a.e(0x12 | 0 << 8 | 4 << 12)                          # const/4 v0, 4
    a.e(0x23 | 1 << 8 | 0 << 12, TYPE('[F'))              # new-array v1, v0, [F
    for i, hi in enumerate(hi4):
        a.e(0x12 | 2 << 8 | i << 12)                      # const/4 v2, i
        a.e(0x44 | 3 << 8, 13 | 2 << 8)                   # aget v3, v13, v2
        a.e(0x15 | 4 << 8, hi)                            # const/high16 v4, offset
        a.e(0xa7 | 3 << 8, 3 | 4 << 8)                    # sub-float v3, v3, v4
        a.e(0x4b | 3 << 8, 1 | 2 << 8)                    # aput v3, v1, v2
    a.e(0x11 | 1 << 8)                                    # return-object v1


def block():          # before 'return-object v13' (driver black); v6 = props, v13 = float[4]; v0-v5 free
    a = A()
    a.prop(6, 'X96ID', 5, 2)                              # v5 = X96ID (kept)
    a.cs(2, '5'); a.call(OBJ, 'equals', 3, 2, 5, kind=0); a.ifz(3, 'm')
    a.cs(2, OFF5); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'k', 0x39)
    sub(a, SUB5)
    a.label('m')
    a.cs(2, '3'); a.call(OBJ, 'equals', 3, 2, 5, kind=0); a.ifz(3, 'k')
    a.cs(2, OFF3); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'k', 0x39)
    sub(a, SUB3)
    a.label('k')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_452' in old and 'X96_453' not in old and 'X96_454' not in old and 'X96_455' not in old, old
    new = old + '; X96_455 12 MP (DCG) black from dark frames: tele driver - 6.0 (off: x96_teleblack454_off.txt), main driver - 0.5 / 0.5 / 1.0 / 0.5 (off: x96_mainblack455_off.txt)'
    p.strings = sorted(set(d.strings + [new, OFF5, OFF3]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    assert ao[173][0] & 255 == 0x71 and d.methods[ao[173][1]][1] == 'lg'
    assert ao[176] == [0x0d11] and ao[177] == [0x0e11], (ao[176], ao[177])
    assert ao[105][0] & 255 == 0x3a and ao[73][0] & 255 == 0x71
    p.IN = {ap: {176: block()}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
