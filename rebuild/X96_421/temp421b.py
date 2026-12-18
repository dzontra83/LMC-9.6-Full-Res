"""X96_421b = 420 + tele / 200 mm ZSL in the dark uses the ISO the vivo HAL really delivers on the 50 MP RAW stream.

Background: 420 caps ZSL at ISO 3200 / 50 ms, then 209 moves tele ISO into the shutter up to 1/15 s (tele 1/15 s
ISO 12800 viewfinder -> shot 1/15 s ISO 2398). 421 asked for the viewfinder ISO, but the 2026-12-18 21:35 log shows the
HAL delivers at most ISO 3200 (tele) / 1600 (main) on the 50 MP stream (asked 12800 / 9084 / 4551), and on the main
421 shortened the shutter (1/10 -> 1/16.7 s at the same ISO 1600). 421 is superseded; main stays exactly 420.

421b: prefix in balET254 (152) and balISO254 (155). Active only when ALL hold: ZSL (hdre == 0), X96ID 5 (tele) or 9
(200 mm), no manual shutter (X96MANUALNS), no 378 motion profile (LMC ZSL frames 1-5), viewfinder X96VISO > 3200 and
X96VET present, x96_zslvf421_tele_off.txt absent. Then
  upper  = min(VET, 66.7 ms)            target = upper * VISO          (never brighter than the viewfinder)
  only if target > 420 ET*ISO:
  ET'    = min(max(target / 3200, 420 ET), 66.7 ms)
  ISO'   = min(target / ET', 3200)
Never darker than 420 and never brighter than the viewfinder; ISO never above 3200, shutter never longer than 1/15 s. Otherwise the 420 code
runs unchanged; the existing try/catch covers the prefix. No new methods, fields or types.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, TYPE

p.INS = False
MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'; AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
INT = 'Ljava/lang/Integer;'; LONG = 'Ljava/lang/Long;'
TELE_OFF = 'x96_zslvf421_tele_off.txt'
LOG = 'X96_421b tele ZSL 50 MP HAL ceiling ISO 3200: ET='
NEW = [TELE_OFF, LOG, ' -> ET=', ' ISO=']


def prefix(is_et):
    a = A()
    a.ifz(15, 'orig', 0x39)                              # HDR+e -> 420 path
    a.stat(SYS, 'getProperties', 0)                      # v0 = props
    a.prop(0, 'X96ID', 1, 2)                             # v1 = id
    for k in ('5', '9'):
        a.cs(2, k); a.call(OBJ, 'equals', 3, 2, 1, kind=0); a.ifz(3, 'tele', 0x39)
    a.go('orig')                                         # main / UW / front: 420 path
    a.label('tele')
    a.cs(2, TELE_OFF); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'orig', 0x39)
    a.e(0x0617, 66666667 & 0xffff, 66666667 >> 16)       # const-wide/32 v6, 66.7 ms
    a.label('common')
    a.prop(0, 'X96MANUALNS', 1, 2); a.ifz(1, 'orig', 0x39)
    a.stat('Lmod/add;', 'setZSLFrames', 1, kind=0)       # 378 motion profile active -> 420 path
    a.ifz(1, 'nomo', 0x3d)
    a.c(2, 5); a.if2(0x36, 1, 2, 'nomo')
    a.cs(2, 'x96_motion378_off.txt'); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'orig')
    a.label('nomo')
    a.prop(0, 'X96VISO', 1, 2)
    a.iof(2, 1, TYPE(INT)); a.ifz(2, 'orig'); a.cast(1, TYPE(INT)); a.call(INT, 'intValue', 8, 1, kind=0)
    a.c(2, 3200); a.if2(0x37, 8, 2, 'orig')               # viewfinder ISO <= 3200 -> 420 path
    a.prop(0, 'X96VET', 1, 2)
    a.iof(2, 1, TYPE(LONG)); a.ifz(2, 'orig'); a.cast(1, TYPE(LONG)); a.call(LONG, 'longValue', 4, 1, kind=1)
    a.bin(0x31, 2, 4, 6); a.ifz(2, 'vok', 0x3d); a.e(0x04 | 4 << 8 | 6 << 12)   # v4 = min(VET, cap)
    a.label('vok')
    a.e(0x0a81 | 8 << 12)                                # int-to-long v10, v8   (VISO)
    a.e(0x009d | 8 << 8, 4 | 10 << 8)                    # mul-long v8, v4, v10  -> target TET (v6 keeps 1/15 s)
    a.e(0x0081 | 2 << 8 | 14 << 12)                      # int-to-long v2, v14   (420 ISO)
    a.e(0x009d | 0 << 8, 2 | 12 << 8)                    # mul-long v0, v2, v12  -> 420 ET*ISO
    a.bin(0x31, 2, 8, 0); a.ifz(2, 'orig', 0x3d)         # target <= 420 -> 420 path
    a.e(0x0a16, 3200)                                    # const-wide/16 v10, 3200 (50 MP HAL ceiling)
    a.e(0x009e | 2 << 8, 8 | 10 << 8)                    # div-long v2, v8, v10  -> shutter for ISO 3200
    a.bin(0x31, 0, 2, 12); a.ifz(0, 'e1', 0x3b); a.e(0x04 | 2 << 8 | 12 << 12)    # >= 420 ET
    a.label('e1')
    a.bin(0x31, 0, 2, 6); a.ifz(0, 'e2', 0x3d); a.e(0x04 | 2 << 8 | 6 << 12)      # <= 1/15 s
    a.label('e2')
    a.e(0x009e | 4 << 8, 8 | 2 << 8)                     # div-long v4, v8, v2   -> ISO'
    a.bin(0x31, 0, 4, 10); a.ifz(0, 'e3', 0x3d); a.e(0x04 | 4 << 8 | 10 << 12)    # ISO' <= 3200
    a.label('e3')
    a.e(0x0084 | 0 << 8 | 4 << 12)                       # long-to-int v0, v4
    if is_et:
        a.msg(8, 9, LOG, ('J', 12), ' ISO=', ('I', 14), ' -> ET=', ('J', 2), ' ISO=', ('I', 0))
        a.e(0x0010 | 2 << 8)                             # return-wide v2
    else:
        a.e(0x000f)                                      # return v0
    a.label('orig')
    return a


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and x.endswith('(off: x96_dec418_off.txt)')]
    new = old + '; X96_421b tele / 200 mm ZSL above ISO 3200: ISO 3200 (50 MP HAL ceiling) + shutter up to 1/15 s, main as 420 (off: x96_zslvf421_tele_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    et = method(AC, 'balET254'); iso = method(AC, 'balISO254')
    p.IN = {et: {0: prefix(True)}, iso: {0: prefix(False)}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = b''
    return bytes(p.build()), {et, iso}, (old, new)
