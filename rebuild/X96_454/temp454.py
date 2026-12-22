"""X96_454 (classes5 on X96_452; replaces X96_453): tele 12 MP (DCG) black = driver - 6.0 on all four channels.

Measured 2026-12-22 23:09: covered-lens dark frame, tele ZSL 12 MP DCG (sensor ISO 6400, 1/12.5 s). GCam's DNG with the
driver black (1030.75) declared: R / Gr / Gb / B all 1024.8 (median 1025, std 2.1-2.5, flat across the frame).
The driver black is ~6 DN too high and equal on all channels. 453's estimate (from scene shadows of a merged DNG) was
wrong: R / G -3.5 still crushed, B -5.5 nearly right -> navy shadows. 454 = driver - 6.0 everywhere.

453 notes kept below for the record:

2026-12-22 22:54 tele ZSL (cam 5, 12 MP DCG, 1/12.5 s ISO 20000): the X96_375 driver black (SENSOR_DYNAMIC_BLACK_LEVEL,
1030.0-1030.75 that evening, the same on all four channels) is too high. In GCam's DNG the darkest 32 px blocks sit at
R 1027 / G 1027 / B 1025 against a declared 1030.75, so up to 83 % of blue pixels fall below black: after subtraction
red and blue clip to 0 in the shadows, green noise survives -> black holes with green speckle (bottom-left of the shot).

453: in acquire.apply's 375 branch (driver black chosen over LMC's 1024), on the tele (X96ID 5) only, return a new
array: R / Gr / Gb = driver - 3.5, B = driver - 5.5 (CFA RGGB order). The driver's own array is not modified.
Main / UW / 200 mm keep the driver value (main was checked as right in X96_DCG_FINDINGS).
Off (driver value as 452): x96_teleblack453_off.txt."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
OFF = 'x96_teleblack454_off.txt'
SUB = (0x40c0, 0x40c0, 0x40c0, 0x40c0)    # 6.0 x4 as const/high16


def block():          # before 'return-object v13' (driver black); v6 = props, v13 = float[4]; v0-v5 free
    a = A()
    a.prop(6, 'X96ID', 1, 2)
    a.cs(2, '5'); a.call(OBJ, 'equals', 3, 2, 1, kind=0); a.ifz(3, 'k')
    a.cs(2, OFF); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'k', 0x39)
    a.e(0x12 | 0 << 8 | 4 << 12)                          # const/4 v0, 4
    a.e(0x23 | 1 << 8 | 0 << 12, TYPE('[F'))              # new-array v1, v0, [F
    for i, hi in enumerate(SUB):
        a.e(0x12 | 2 << 8 | i << 12)                      # const/4 v2, i
        a.e(0x44 | 3 << 8, 13 | 2 << 8)                   # aget v3, v13, v2
        a.e(0x15 | 4 << 8, hi)                            # const/high16 v4, offset
        a.e(0xa7 | 3 << 8, 3 | 4 << 8)                    # sub-float v3, v3, v4
        a.e(0x4b | 3 << 8, 1 | 2 << 8)                    # aput v3, v1, v2
    a.e(0x11 | 1 << 8)                                    # return-object v1
    a.label('k')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_452' in old and 'X96_453' not in old and 'X96_454' not in old, old
    new = old + '; X96_454 tele 12 MP (DCG) black: driver - 6.0 all channels, dark-frame measured (off: x96_teleblack454_off.txt)'
    p.strings = sorted(set(d.strings + [new, OFF]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    assert ao[173][0] & 255 == 0x71 and d.methods[ao[173][1]][1] == 'lg'
    assert ao[176] == [0x0d11] and ao[177] == [0x0e11], (ao[176], ao[177])    # return-object v13 / v14
    assert ao[105][0] & 255 == 0x3a and ao[73][0] & 255 == 0x71                 # rate-limit skip; props in v6
    p.IN = {ap: {176: block()}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
