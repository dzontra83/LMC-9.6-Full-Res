"""X96_421 = 420 + ZSL follows the viewfinder exposure in the dark on main, tele and 200 mm.

420 behaviour (fire150 ZSL branch, bytecode 1396-1456): the viewfinder ISO is capped at 3200 and the shutter at
50 ms, then balET254 / balISO254 (-> 212 -> 209) rebalance ISO into a longer shutter, keeping ET*ISO. When the
viewfinder runs above ISO 3200 the shot is therefore darker than the viewfinder (tele 1/15 s ISO 12800 -> shot
1/15 s ISO 2398, 2.4 EV under; GCam then adds x3 digital gain). The 209 ceilings (tele 800 / main 1600) were based on
an analog limit that the 2026-12-18 gain probe disproved.

421: prefix in balET254 (152) and balISO254 (155), the only two functions that produce the ZSL ET / ISO
(fire150 1440/1444 and zsl186 350/354). Active only when ALL hold:
  ZSL (hdre == 0), camera X96ID 3 (main) / 5 (tele) / 9 (200 mm), no manual shutter (X96MANUALNS),
  no 378 motion profile (LMC ZSL frames 1-5), viewfinder X96VISO > 3200 and X96VET present,
  off marker absent: main x96_zslvf421_main_off.txt, tele + 200 mm x96_zslvf421_tele_off.txt.
Then:  cap = 100 ms (main) / 66.7 ms (tele, 200 mm)  (the 209 shutter caps; 200 mm now follows tele)
       target = min(VET, cap) * VISO                 (never brighter than the viewfinder)
       only if target > ET*ISO (420 result would be darker):
       ET'  = max(ET, min(VET, cap))                 (ISO' never above the viewfinder ISO)
       ISO' = target / ET'
Otherwise the 420 code runs unchanged. The existing try/catch now also covers the prefix (any exception -> the
old 212 fallback). No new methods, fields or types.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, TYPE

p.INS = False
MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'; AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'
INT = 'Ljava/lang/Integer;'; LONG = 'Ljava/lang/Long;'
MAIN_OFF = 'x96_zslvf421_main_off.txt'
TELE_OFF = 'x96_zslvf421_tele_off.txt'
LOG = 'X96_421 ZSL follows viewfinder: ET='
NEW = [MAIN_OFF, TELE_OFF, LOG, ' -> ET=', ' ISO=']


def prefix(is_et):
    a = A()
    a.ifz(15, 'orig', 0x39)                              # HDR+e -> 420 path
    a.stat(SYS, 'getProperties', 0)                      # v0 = props
    a.prop(0, 'X96ID', 1, 2)                             # v1 = id
    for k in ('5', '9'):
        a.cs(2, k); a.call(OBJ, 'equals', 3, 2, 1, kind=0); a.ifz(3, 'tele', 0x39)
    a.cs(2, '3'); a.call(OBJ, 'equals', 3, 2, 1, kind=0); a.ifz(3, 'orig')
    a.cs(2, MAIN_OFF); a.stat(AC, 'flag154', 2, 2, kind=0); a.ifz(2, 'orig', 0x39)
    a.e(0x0617, 100000000 & 0xffff, 100000000 >> 16)     # const-wide/32 v6, 100 ms
    a.go('common')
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
    a.e(0x009d | 6 << 8, 4 | 10 << 8)                    # mul-long v6, v4, v10  -> target TET
    a.e(0x0081 | 2 << 8 | 14 << 12)                      # int-to-long v2, v14   (420 ISO)
    a.e(0x009d | 0 << 8, 2 | 12 << 8)                    # mul-long v0, v2, v12  -> 420 ET*ISO
    a.bin(0x31, 2, 6, 0); a.ifz(2, 'orig', 0x3d)         # target <= 420 -> 420 path
    a.e(0x04 | 2 << 8 | 4 << 12)                         # v2 = min(VET, cap)
    a.bin(0x31, 0, 2, 12); a.ifz(0, 'eok', 0x3b); a.e(0x04 | 2 << 8 | 12 << 12)   # ET' = max(., ET)
    a.label('eok')
    a.e(0x009e | 4 << 8, 6 | 2 << 8)                     # div-long v4, v6, v2   -> ISO'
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
    new = old + '; X96_421 ZSL follows the viewfinder above ISO 3200 on main / tele / 200 mm (off: x96_zslvf421_main_off.txt, x96_zslvf421_tele_off.txt)'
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
