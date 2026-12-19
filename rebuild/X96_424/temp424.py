"""X96_424 = 423 + main 50 MP ZSL at dusk: longer shutter instead of high ISO (default ON, Experimental off switch).

Why: 2026-12-19 08:27 dawn, main GR1: GCam plan 26.6 ms ISO 738 -> 283 gave 33.3 ms ISO 589 (283's cap is the 30 fps
frame time). The 50 MP quad frames at ISO ~600 came out smeared (wet-roof reflection, fence grain). RawR in the same
minute ran 1/19 s ISO 198. The main has OIS.

What: in the 283 block of balET254 (@408) and balISO254 (@323), right before the shutter cap is applied, for the main
(X96ID 3) only, ZSL, no manual shutter (283's own gates), x96_main424_off.txt absent:
  if TET / 33.3 ms > ISO 400:  cap = min(TET / 400, 66.7 ms)       (TET = ET * ISO from 212 / 209, unchanged)
283 then does what it always did: ET' = min(TET / 50, cap), ISO' = TET / ET'. Same ET*ISO (same brightness);
ISO lands at 400 until the shutter reaches 1/15 s, then rises. Below ISO 400 at 1/30 s nothing changes. 209 (ISO above
1600 into a longer shutter) runs before 283 and is untouched: if 212/209 already gave a longer shutter, 283 keeps it.
UW (also 283) is unchanged. The ET copy logs 'X96_424 ...'.

Experimental menu: 5th checkbox 'Main 50 MP dusk: no long shutter (424 off)' = x96_main424_off.txt (checked = off).
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
OBJ = 'Ljava/lang/Object;'; MAP = 'Ljava/util/Map;'; AC = 'Lacquire;'
OFF = 'x96_main424_off.txt'
LABEL = 'Main 50 MP dusk: no long shutter (424 off)'
LOG = 'X96_424 main 50 MP ZSL above ISO 400 at 1/30 s: shutter up to 1/15 s, ISO down to 400 (off: x96_main424_off.txt)'
NEW = [OFF, LABEL, LOG]


def cap_block(log):
    # live: v0:v1 ET, v2 ISO, v3 props, v5 (1 = main/UW), v6:v7 TET, v8:v9 TET/50, v10:v11 cap (33.3 ms here)
    # free: v4, v5 (reassigned after this point), v3 after the prop read (reassigned / unused later)
    a = A()
    a.c(4, 1); a.if2(0x33, 5, 4, 'skip')                   # not main / UW -> 283 as before
    a.prop(3, 'X96ID', 4, 5)                               # v4 = props.get("X96ID")
    a.cs(5, '3'); a.call(OBJ, 'equals', 4, 5, 4, kind=0); a.ifz(4, 'skip')
    a.cs(4, OFF); a.stat(AC, 'flag154', 4, 4, kind=0); a.ifz(4, 'skip', 0x39)
    a.e(0x0416, 400)                                       # const-wide/16 v4, 400
    a.bin(0x9e, 4, 6, 4)                                   # div-long v4, v6, v4   -> TET / 400
    a.bin(0x31, 3, 4, 10); a.ifz(3, 'skip', 0x3d)          # TET/400 <= 33.3 ms -> unchanged
    a.e(0x0a17, 66666667 & 0xffff, 66666667 >> 16)         # const-wide/32 v10, 66.7 ms
    a.bin(0x31, 3, 4, 10); a.ifz(3, 'capped', 0x3b)        # TET/400 >= 66.7 ms -> keep 66.7 ms
    a.e(0x04 | 10 << 8 | 4 << 12)                          # move-wide v10, v4
    a.label('capped')
    if log:
        a.cs(3, LOG); a.stat(AC, 'lg', None, 3)
    a.label('skip')
    return a


def menu_items():
    u = A()                                                # onClick(DI, I): 5th item label + checked state
    u.c(6, 4); u.cs(7, LABEL); u.e(0x4d | 7 << 8, 4 | 6 << 8)
    u.cs(7, OFF); u.stat(AC, 'flag154', 7, 7, kind=0); u.e(0x4e | 7 << 8, 5 | 6 << 8)
    v = A()                                                # onClick(DI, I, Z): 5th marker name
    v.c(2, 4); v.cs(3, OFF); v.e(0x4d | 3 << 8, 1 | 2 << 8)
    return u, v


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_423' in x]
    new = old + '; X96_424 main 50 MP ZSL dusk: above ISO 400 shutter up to 1/15 s (Experimental off: x96_main424_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    et = method(AC, 'balET254'); iso = method(AC, 'balISO254')
    m1 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
    m2 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
    u, v = menu_items()
    p.IN = {et: {408: cap_block(True)}, iso: {323: cap_block(False)}, m1: {184: u}, m2: {24: v}}
    p.REPL = {m1: {126: [0x0313, 5]}, m2: {0: [0x0013, 5]}}   # 4 -> 5 Experimental items
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {et, iso, m1, m2}, (old, new)
