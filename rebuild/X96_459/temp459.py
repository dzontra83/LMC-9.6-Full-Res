"""X96_459 (classes5 on X96_458): the 200 mm is recognised, tele DCG black no longer pushed too low at low ISO.

Owner log / photos 2026-12-23 20:12-20:14 (X96_458):
1. apply's session hook stores X96ID = '5' when camera 9 (200 mm) opens (pc 5418-5439), so every `X96ID == '9'` test is dead.
   X96CAM (put by the open hook) keeps the real id. Two rules that need the 200 mm now read X96CAM:
   a. 458's 1/15 s shutter cap (balET254 / balISO254) - it never ran in 458;
   b. 422's 'single gain, no /8' DCG rule (LX96V;->pv): 200 mm DCG stills were planned ISO 3235, requested 404 and
      delivered at gain 8.06 (ISO 403), 3 stops under. Now the plan ISO is sent, at most 6400 (sensor top 128x).
   Off as before: x96_tc458_off.txt, x96_dcg200_422_off.txt.
2. 455 subtracts 6.0 from the driver black at every ISO, but only the driver's high-ISO value is too high:
   driver 1030.25-1030.75 at ISO 6400 (dark frame 1024.8), 1024.75 at ISO 1272 (85 mm) and 1025.75 at ISO 403 (200 mm), so
   GCam got 1018.75 / 1019.75 there. Now black = min(driver, 1024.75): the same 1024.75 at ISO 6400, driver value below that.
   Off (455's driver - 6.0): x96_teleblack459_off.txt; driver value: x96_teleblack454_off.txt."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE, V
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
OFF = 'x96_teleblack459_off.txt'
BLACK = s.unpack('<I', s.pack('<f', 1024.75))[0]


def cam9():                                               # bal*254 pc 41: v1 = X96ID -> real id; v2 free, v0 = props
    a = A(); a.prop(0, 'X96CAM', 1, 2); return a


def single():                                             # pv pc 630: v0 = '9'.equals(X96ID); v1 = props; v2, v3 free
    a = A()
    a.ifz(0, 'k', 0x39)
    a.prop(1, 'X96CAM', 3, 2); a.cs(2, '9'); a.call(OBJ, 'equals', 0, 2, 3, kind=0)
    a.label('k')
    return a


def top():                                                # pv pc 641: v10 = plan ISO; v0 free
    a = A()
    a.c(0, 6400); a.if2(0x37, 10, 0, 'k')                 # if-le v10, v0
    a.e(0x01 | 10 << 8 | 0 << 12)                         # move v10, v0
    a.label('k')
    return a


def black():                                              # apply pc 198: v13 = driver float[4]; v0-v5 free
    a = A()
    a.skip_if_off(OFF, 'old', tmp=2)
    a.c(0, 4)
    a.e(0x23 | 1 << 8 | 0 << 12, TYPE('[F'))              # new-array v1, v0, [F
    a.c(2, 0)
    a.e(0x14 | 4 << 8, BLACK & 0xffff, BLACK >> 16)       # const v4, 1024.75f
    a.label('loop')
    a.e(0x44 | 3 << 8, 13 | 2 << 8)                       # aget v3, v13, v2
    a.bin(0x2d, 5, 3, 4); a.ifz(5, 'keep', 0x3d)          # cmpl-float v5, v3, v4; if-lez -> keep
    a.e(0x01 | 3 << 8 | 4 << 12)                          # move v3, v4
    a.label('keep')
    a.e(0x4b | 3 << 8, 1 | 2 << 8)                        # aput v3, v1, v2
    a.e(0xd8 | 2 << 8, 2 | 1 << 8)                        # add-int/lit8 v2, v2, 1
    a.if2(0x34, 2, 0, 'loop')                             # if-lt v2, v0
    a.e(0x11 | 1 << 8)                                    # return-object v1
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_458' in old and 'X96_459' not in old, old
    new = old + '; X96_459 200 mm recognised (X96CAM): 1/15 s cap and 422 DCG ISO rule work; tele DCG black = min(driver, 1024.75) (off: x96_teleblack459_off.txt)'
    p.strings = sorted(set(d.strings + [new, OFF, 'X96CAM', '9']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    for nm in ('balET254', 'balISO254'):
        m = method(AC, nm); o = ops(m)
        assert st(o, 41) == '9' and st(o, 49) == 'x96_tc458_off.txt' and st(o, 60) == 'x96_tele452_off.txt', nm
        p.IN[m] = {41: cam9()}
    pv = method(V, 'pv'); o = ops(pv)
    assert st(o, 624) == '9' and o[629] == [0x000a] and o[630][0] == 0x0038 and st(o, 632) == 'x96_dcg200_422_off.txt'
    assert o[640] == [0x9a01] and st(o, 641).startswith('X96_422 200 mm DCG')      # move v10, v9
    p.IN[pv] = {630: single(), 641: top()}
    ap = method(AC, 'apply'); o = ops(ap)
    assert st(o, 190) == 'x96_teleblack454_off.txt' and o[198] == [0x4012] and o[204] == [0x0415, 0x40c0]
    p.IN[ap] = {198: black()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN), (old, new)
