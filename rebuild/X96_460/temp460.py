"""X96_460 (classes5 on X96_459): X96_375 is off by default - DCG frames use the XML's manual black level.

Owner 2026-12-23 (X96_459, `x96_dcgblack375_off.txt` + XML black 35 mm 1024.0, 85 / 200 mm 1024.75): blue shadows of the 35 mm gone.
The driver's SENSOR_DYNAMIC_BLACK_LEVEL drifts (35 mm 1021.25-1025.5) while the real black stays near 1024 (DNG dark areas
1024.2, dark frame 1025.0); GCam got 1021.5 and the rest became blue. Tele: driver 1030.75, dark frame 1024.8.
Owner: "Make 375 off default".

apply, float[] prologue, after the log (pc 178, v6 = system properties, v13 = driver float[4+], v14 = LMC's value):
  LMC's value is a float[] with 4 values in [512, 4096) and not the driver's own values -> return it (XML black).
  Otherwise (XML without a manual 14-bit black, or black mode 'driver') the old path: driver value with 455 / 459's corrections.
Back to the driver for everything: x96_dcgblack375_on.txt. x96_dcgblack375_off.txt still returns LMC's value unchecked."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'
ON = 'x96_dcgblack375_on.txt'
TEXT = {'X96_375 DCG black from the camera driver ': 'X96_460 DCG black: driver ', ' (XML / LMC: ': ' (XML / LMC, used when manual: '}


def xml():                                                # v2 = 'X96ID', v6 = props stay; v0, v1, v3-v5, v7, v8 free
    F = TYPE('[F'); a = A()
    a.skip_if_off(ON, 'old', tmp=0)
    a.e(0x20 | 0 << 8 | 14 << 12, F); a.ifz(0, 'old', 0x38)          # instance-of v0, v14, [F
    a.e(0x07 | 5 << 8 | 14 << 12)                                    # move-object v5, v14
    a.e(0x1f | 5 << 8, F)                                            # check-cast v5, [F
    a.e(0x21 | 0 << 8 | 5 << 12); a.c(1, 4); a.if2(0x34, 0, 1, 'old')  # array-length v0, v5; < 4
    a.c(3, 0); a.c(7, 0)
    a.label('loop')
    a.e(0x44 | 4 << 8, 5 | 3 << 8)                                   # aget v4, v5, v3
    a.e(0x15 | 8 << 8, 0x4400); a.bin(0x2d, 0, 4, 8); a.ifz(0, 'old', 0x3a)   # v4 < 512 (or NaN)
    a.e(0x15 | 8 << 8, 0x4580); a.bin(0x2e, 0, 4, 8); a.ifz(0, 'old', 0x3b)   # v4 >= 4096
    a.e(0x44 | 8 << 8, 13 | 3 << 8)                                  # aget v8, v13, v3
    a.bin(0x2d, 0, 4, 8); a.ifz(0, 'same', 0x38)
    a.c(7, 1)
    a.label('same')
    a.e(0xd8 | 3 << 8, 3 | 1 << 8)                                   # add-int/lit8 v3, v3, 1
    a.if2(0x34, 3, 1, 'loop')
    a.ifz(7, 'old', 0x38)                                            # the driver's own values: old path
    a.e(0x11 | 5 << 8)                                               # return-object v5
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_459' in old and 'X96_460' not in old, old
    new = old + '; X96_460 375 off by default: DCG black = the XML manual black (driver value back: x96_dcgblack375_on.txt)'
    ap = method(AC, 'apply'); ren = dict(TEXT); ren[old] = new
    for t in TEXT: assert used[t] == {ap}, t
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [ON]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o = ops(ap)
    assert st(o, 65) == 'x96_dcgblack375_off.txt' and st(o, 176) == 'X96ID' and o[178][0] & 255 == 0x72 and st(o, 190) == 'x96_teleblack454_off.txt'
    p.IN[ap] = {178: xml()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN), (old, new)
