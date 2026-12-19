"""X96_429 = 428 + DCG bright-scene highlight AE in ZSL (default on), and 428 (P2 -> HDR+ Enhanced) becomes opt-in.

Why: 428 traded zero shutter lag away. In 12 MP DCG ZSL the merged frames are viewfinder frames exposed by the vivo AE;
GCam cannot steer them (viewfinder_short_tet 0). The 13:39:59 window shot: frames 10 ms ISO 406, sky 69 % clipped,
GCam's plan 2.33 ms ISO 400 (-2.1 EV). HDR+ (Google) needs the ZSL frames themselves to protect highlights.

How: revive the X96_332 viewfinder clip servo (hp278 RAW sampler + apply's aeExposureCompensation on 12 MP requests),
pinned off since 423, with these changes:
- marker 'x96_hlev332_on.txt' -> 'x96_dcgev429_off.txt' and both gates inverted: on unless the off file exists;
- runs only on DCG viewfinder requests (X96DCG339 == X96ID) in bright scenes (last viewfinder ISO X96VISO <= 1600,
  i.e. not at the DCG night limit where 332 showed the driver only moves its post-RAW boost); otherwise the state is
  reset to 0 at once (no compensation, GCam's own value stays);
- cap -12 AE steps = -2 EV (GCam's AE step is 1/6 EV, 368), steps of 2 (1/3 EV), one decision every 8th 12 MP RAW
  frame (was 4th) so the vivo AE can settle between steps; thresholds unchanged (clipped share > 0.2 % darker,
  < 0.02 % brighter, hold between), clip thresholds main / UW 8600, tele / 200 mm 16300 (DCG clip 8696 / 16382).
- 428: marker 'x96_p2hdre428_off.txt' -> 'x96_p2hdre428_on.txt', pf branch inverted (Enhanced on P2 only with the
  file / checkbox). Leaving it off restores a saved HDR+ mode through 428's own restore path.
Experimental menu: 8th item relabelled, 9th 'DCG ZSL highlight AE, max -2 EV (429 off)'.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops

p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; INT = 'Ljava/lang/Integer;'; MAP = 'Ljava/util/Map;'
OFF429 = 'x96_dcgev429_off.txt'
ON428 = 'x96_p2hdre428_on.txt'
LABEL429 = 'DCG ZSL highlight AE, max -2 EV (429 off)'
LABEL428 = 'P2 (DCG): HDR+ Enhanced instead of ZSL (428)'
REN = {'x96_hlev332_on.txt': OFF429,
       'x96_p2hdre428_off.txt': ON428,
       'P2 (DCG) uses HDR+ Enhanced (428 off)': LABEL428,
       'X96_332 HL_EV id=': 'X96_429 HL_EV id=',
       ' (x0.1 EV)': ' (1/6 EV steps, max -12)'}


def flip(mi, pc, frm, to):           # invert a 21t branch, keep its target
    w = list(ops(mi)[pc]); assert w[0] & 255 == frm, (pc, hex(w[0])); w[0] = (w[0] & 0xff00) | to; return w


def gate():                          # hp278 before pc 932: DCG + bright, else state 0 and skip the servo
    a = A()
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.prop(1, 'X96ID', 2, 0)
    a.ifz(2, 'reset')
    a.prop(1, 'X96DCG339', 3, 0)
    a.call(OBJ, 'equals', 0, 2, 3, kind=0)
    a.ifz(0, 'reset')
    a.prop(1, 'X96VISO', 3, 0)
    a.unbox(3, INT, 'reset', tmp=0, dst=4)
    a.c(5, 1600)
    a.if2(0x36, 4, 5, 'reset')         # if-gt viewfinder ISO > 1600 -> reset
    a.go('cont')                       # bright DCG frame: fall into the 332 servo at the original pc 932
    a.label('reset')
    a.c(4, 0)
    a.stat(INT, 'valueOf', 3, 4, sig='(I)' + INT)
    a.cs(0, 'X96EV332')
    a.call(MAP, 'put', None, 1, 0, 3, op=0x72)
    a.go(1347)
    a.label('cont')
    return a


def menu_items():
    u = A(); u.c(6, 8); u.cs(7, LABEL429); u.e(0x4d | 7 << 8, 4 | 6 << 8)
    u.cs(7, OFF429); u.stat(AC, 'flag154', 7, 7, kind=0); u.e(0x4e | 7 << 8, 5 | 6 << 8)
    v = A(); v.c(2, 8); v.cs(3, OFF429); v.e(0x4d | 3 << 8, 1 | 2 << 8)
    return u, v


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_428' in x]
    new = old + '; X96_429 DCG ZSL highlight AE max -2 EV (off: x96_dcgev429_off.txt), 428 opt-in (x96_p2hdre428_on.txt)'
    ren = dict(REN); ren[old] = new
    p.strings = sorted(set(d.strings + list(ren.values()) + [LABEL429, 'X96EV332', 'X96DCG339', 'X96VISO']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    hp = method(AC, 'hp278'); ap = method(AC, 'apply'); pf = method(AC, 'pf')
    o = ops(hp)
    assert d.strings[o[918][1]] == 'x96_hlev332_on.txt' and o[932][0] & 255 == 0x20
    assert o[967][0] & 255 == 0xdd and o[967][1] >> 8 == 3
    assert o[1268][1] == 200 and o[1274] == [0x0013, 0xfff6]
    assert d.strings[ops(ap)[5279][1]] == 'x96_hlev332_on.txt'
    assert d.strings[ops(pf)[153][1]] == 'x96_p2hdre428_off.txt'
    p.IN = {hp: {932: gate()}}
    p.REPL = {hp: {924: flip(hp, 924, 0x38, 0x39),
                   967: [o[967][0], (o[967][1] & 0xff) | 7 << 8],
                   1274: [0x0013, 0xfff4]},
              ap: {5285: flip(ap, 5285, 0x38, 0x39)},
              pf: {159: flip(pf, 159, 0x39, 0x38)}}
    m1 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
    m2 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
    u, v = menu_items()
    p.IN[m1] = {236: u}; p.IN[m2] = {44: v}
    p.REPL[m1] = {126: [0x0313, 9]}; p.REPL[m2] = {0: [0x0013, 9]}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {hp, ap, pf, m1, m2}, (old, new)
