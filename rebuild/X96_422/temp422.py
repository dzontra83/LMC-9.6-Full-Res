"""X96_422 = 421b + DCG ISO rules follow the measured sensor gains (2026-12-18 root traces, docs/X96_DCG_FINDINGS.md).

DCG still requests are rewritten in LX96V;->pv (HDR+e, vivo.control.forceSensorMode set): plan ISO v9 -> request
v10 = v9 / 8 (335, the driver multiplies by 8), floor 400 / top 3200 in driver ISO (336 / 337).
Measured: main / tele / UW really do DCG (high / low gain ratio 8) and report 8 x the request; main high gain tops at
64x (driver ISO 3200), tele and UW reach 128x (driver ISO 6400). The 200 mm runs a single gain and reports the request
unchanged, so 335 made every 200 mm DCG still 3 stops dark (plan 400 -> 50).

422 (two changes in the same rule block, separate off files):
  a) pv @624: camera 9 (200 mm) -> request = plan ISO, no /8, no floor / top
     (off: x96_dcg200_422_off.txt)
  b) pv @648: DCG top for camera 5 (tele) and 4 (UW) = driver ISO 6400 (request 800); main stays 3200 (request 400).
     @650 'const/16 v10, 400' -> 'div-int/lit8 v10, v0, 8' (v0 = top), log X96_422 when the 6400 top is used.
     (off: x96_dcgtop422_off.txt). The 374 stretch (opt-in) still computes with 3200; the 336 log still says
     '-> 3200' and is followed by the X96_422 line.
Registers: v0, v2, v3 are rewritten before any read on every path after both insert points; v8 = X96ID, v9 = plan ISO,
v10 = request. No new methods, fields or types.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
OBJ = 'Ljava/lang/Object;'; AC = 'Lacquire;'
OFF200 = 'x96_dcg200_422_off.txt'
OFFTOP = 'x96_dcgtop422_off.txt'
LOG200 = 'X96_422 200 mm DCG: single gain, ISO sent unchanged (no /8)'
LOGTOP = 'X96_422 DCG top: driver ISO 6400 (request 800) on tele / UW'
NEW = [OFF200, OFFTOP, LOG200, LOGTOP]


def ins_200():
    a = A()
    a.cs(0, '9'); a.call(OBJ, 'equals', 0, 0, 8, kind=0); a.ifz(0, 'n')
    a.cs(0, OFF200); a.stat(AC, 'flag154', 0, 0, kind=0); a.ifz(0, 'n', 0x39)
    a.e(0x0001 | 10 << 8 | 9 << 12)          # move v10, v9
    a.log(LOG200, 0)
    a.go(821)                                # set SENSOR_SENSITIVITY = v10, cache, X96_335 log
    a.label('n')
    return a


def ins_top():
    a = A()
    a.cs(2, '5'); a.call(OBJ, 'equals', 3, 2, 8, kind=0); a.ifz(3, 't', 0x39)
    a.cs(2, '4'); a.call(OBJ, 'equals', 3, 2, 8, kind=0); a.ifz(3, 'd')
    a.label('t')
    a.cs(2, OFFTOP); a.stat(AC, 'flag154', 3, 2, kind=0); a.ifz(3, 'd', 0x39)
    a.c(0, 6400)
    a.label('d')
    return a


def ins_toplog():
    a = A()
    a.c(2, 3200); a.if2(0x32, 0, 2, 's')     # if-eq v0, v2 -> main top, no log
    a.log(LOGTOP, 2)
    a.label('s')
    return a


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_421b' in x]
    new = old + '; X96_422 DCG ISO: 200 mm no /8 (off: x96_dcg200_422_off.txt), tele / UW top 6400 (off: x96_dcgtop422_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    pv = method('LX96V;', 'pv')
    p.IN = {pv: {624: ins_200(), 648: ins_top(), 650: ins_toplog()}}
    p.REPL = {pv: {650: [0x0adb, 0x0800]}}   # div-int/lit8 v10, v0, 8
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {pv}, (old, new)
