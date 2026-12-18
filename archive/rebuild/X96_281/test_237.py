#!/usr/bin/env python3
"""X96_237 host checks: main + tele ZSL EV offset by scene light (acquire.ev230 / evt231 + the AeShotParams.g site in apply).
Usage: python3 test_237.py classes5_234.dex"""
import sys, re, math
src = open(__file__.replace('test_237.py', 't223_base.py')).read()
src = src.replace("def run(w, mname, args):", "def run(w, mname, args, pc0=0):").replace("pc, last, steps = 0, None, 0", "pc, last, steps = pc0, None, 0")
src = src.replace("        elif op == 'check-cast': pass\n", """        elif op == 'check-cast': pass
        elif op == 'const-num': R[r[0]] = float(a.split(', ')[1])
        elif op == 'long-to-double': R[r[0]] = float(R[r[1]])
        elif op == 'double-to-float': R[r[0]] = R[r[1]]
        elif op in ('cmpg-double', 'cmpl-double', 'cmp-long'): x_, y_ = R[r[1]], R[r[2]]; R[r[0]] = (x_ > y_) - (x_ < y_)
        elif op == 'mul-double': R[r[0]] = R[r[1]] * R[r[2]]
        elif op == 'add-double': R[r[0]] = R[r[1]] + R[r[2]]
        elif op == 'add-float': R[r[0]] = R[r[1]] + R[r[2]]
        elif op == 'mul-float': R[r[0]] = R[r[1]] * R[r[2]]
        elif op == 'int-to-long': R[r[0]] = int(R[r[1]])
        elif op == 'mul-long': R[r[0]] = R[r[1]] * R[r[2]]
        elif op == 'const/high16': R[r[0]] = 100.0
""")
src = src.replace("'Ljava/lang/Long;': isinstance(o, Long)", "'Ljava/lang/Float;': type(o).__name__ == 'Flt', 'Ljava/lang/Long;': isinstance(o, Long)")
src = src.replace("        elif op == 'const-string':", "        elif op == 'const-num': R[r[0]] = float(a.split(', ')[1])\n        elif op == 'const-string':", 1)
class Prw: pass
exec(src)
import struct
def fixnum(key, lo=None, hi=None):
    name, regs, ins, code = METHODS[key]
    for pc, (op, a) in list(code.items()):
        if (lo is not None and not (lo <= pc <= hi)): continue
        if op == 'const-wide' and '.' not in a:
            r_, v_ = a.split(', '); code[pc] = ('const-num', '%s, %r' % (r_, struct.unpack('<d', struct.pack('<q', int(v_)))[0]))
        elif op == 'const' and lo is None:
            r_, v_ = a.split(', '); code[pc] = ('const-num', '%s, %r' % (r_, struct.unpack('<f', struct.pack('<i', int(v_)))[0]))
        elif op == 'const/high16':
            r_, v_ = a.split(', '); code[pc] = ('const-num', '%s, 100.0' % r_)
fixnum('ev230'); fixnum('evt231')
class Prw: pass
class Flt:
    def __init__(s, v): s.v = v
class AESP: pass
_b = call
def call(w, sig, v):
    if 'Math;->log10' in sig: return math.log10(v[0])
    if 'Math;->round(F)' in sig: return int(math.floor(v[0] + 0.5))
    if 'Float;->valueOf' in sig: return Flt(v[0])
    if 'Float;->floatValue' in sig: return v[0].v
    if sig.startswith('Lacquire;->on()'): return int(w.on)
    if sig.startswith('Lacquire;->he()'): return int(w.he)
    if sig.startswith('Lacquire;->ev230('): return run(w, 'ev230', [v[0], None])
    if sig.startswith('Lacquire;->evt231('): return run(w, 'evt231', [v[0], None])
    if 'StringBuilder;->append(J)' in sig: v[0].append(str(v[1])); return v[0]
    if 'Ljava/lang/Integer;->valueOf' in sig: return Integer(v[0])
    return _b(w, sig, v)
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
EV = 'ev230'
def ev(T): return run(World({}), EV, [T, None])
check('ev230 daylight 5e8 -> -0.2', abs(ev(500_000_000) + 0.2) < 1e-6)
check('ev230 1e9 -> -0.2', abs(ev(1_000_000_000) + 0.2) < 1e-6)
check('ev230 1.58e9 -> ~-0.33 (ramp)', -0.4 < ev(1_581_138_830) < -0.25)
check('ev230 2.5e9 -> -0.5', abs(ev(2_500_000_000) + 0.5) < 1e-4)
check('ev230 indoor room 00:05 (shot 3.6e9, viewfinder ~5e9 .. 7e9) -> -0.5', all(abs(ev(t) + 0.5) < 1e-6 for t in (3_583_573_000, 5_000_000_000, 7_000_000_000)))
check('ev230 9e9 -> -0.5', abs(ev(9_000_000_000) + 0.5) < 1e-4)
check('ev230 1.04e10 -> ~-0.6 (ramp)', -0.65 < ev(10_392_304_845) < -0.55)
check('ev230 1.2e10 -> -0.7', abs(ev(12_000_000_000) + 0.7) < 1e-4)
check('ev230 slider test low 1.31e10 -> -0.7', abs(ev(13_079_996_948) + 0.7) < 1e-6)
check('ev230 slider scene 1.98e10 -> -0.7', abs(ev(19_769_995_387) + 0.7) < 1e-6)
check('ev230 lit street 9.8e10 -> -0.7', abs(ev(97_749_992_000) + 0.7) < 1e-6)
check('ev230 1.2e11 -> -0.7', abs(ev(120_000_000_000) + 0.7) < 1e-3)
check('ev230 2.05e11 -> -0.35 (ramp)', abs(ev(204_939_015_319) + 0.35) < 2e-3)
check('ev230 3.5e11 -> 0', abs(ev(350_000_000_000)) < 1e-3)
check('ev230 dark 1.0e12 -> 0', ev(1_024_000_000_000) == 0)
prev = None; mono = True
for e in range(80, 125):
    v = ev(int(10 ** (e / 10))); mono &= prev is None or (abs(v - prev) < 0.2); prev = v
check('ev230 continuous (no step > 0.2 per 0.1 decade)', mono)
def et_(T): return run(World({}), 'evt231', [T, None])
check('evt231 daylight 1e8 -> -0.1', abs(et_(100_000_000) + 0.1) < 1e-6)
check('evt231 2e9 -> -0.1', abs(et_(2_000_000_000) + 0.1) < 1e-4)
check('evt231 1e10 -> 0', abs(et_(10_000_000_000)) < 1e-4)
check('evt231 4.5e9 -> ~-0.05 (ramp)', -0.1 < et_(4_472_135_955) < 0)
check('evt231 indoor plant 2.3e10 -> 0', et_(23_000_000_000) == 0)
check('evt231 indoor 3.16e10 -> 0', et_(31_622_776_601) == 0)
check('evt231 brightest indoor (log 1eeacab6) 3.6e10 -> 0', et_(36_179_977_086) == 0)
check('evt231 4e10 -> 0', abs(et_(40_000_000_000)) < 1e-4)
check('evt231 4.9e10 -> ~-0.15 (ramp)', -0.2 < et_(48_989_794_855) < -0.1)
check('evt231 6e10 -> -0.3', abs(et_(60_000_000_000) + 0.3) < 1e-4)
check('evt231 lit street 7.5e10 -> -0.3', abs(et_(75_000_000_000) + 0.3) < 1e-6)
check('evt231 lit street 1.6e11 -> -0.3', abs(et_(160_000_000_000) + 0.3) < 1e-6)
check('evt231 4.2e11 -> ~-0.15 (ramp)', -0.2 < et_(418_330_013_267) < -0.1)
check('evt231 7e11 -> 0', abs(et_(700_000_000_000)) < 1e-4)
check('evt231 dark room 1.02e12 -> 0', et_(1_024_000_000_000) == 0)
prev = None; mono = True
for e in range(80, 125):
    v = et_(int(10 ** (e / 10))); mono &= prev is None or (abs(v - prev) < 0.18); prev = v
check('evt231 continuous (no step > 0.18 per 0.1 decade; steepest ramp 1.70 EV/decade x viewfinder response ~0.22 decade/EV = loop gain 0.37 < 1, no flip-flop)', mono)
# the apply() site: start at the X96_230 block
AP = 'apply'
code = METHODS[AP][3]; pcs = sorted(code)
s = [p for p in pcs if code[p][0] == 'const-string' and 'x96_mainev230_off.txt' in code[p][1]][0]
start = max(p for p in pcs if p < s and code[p][0] == 'invoke-static' and 'Lacquire;->on()Z' in code[p][1])
fixnum('apply', start, start + 400)
def site(cam='3', ev0=0.0, et=30_000_000, iso=659, on=True, he=False, markers=(), props=None):
    pr = {'X96ID': cam, 'X96VET': Long(et), 'X96VISO': Integer(iso)} if props is None else props
    w = World(pr, markers=set(markers)); w.on, w.he = on, he
    regs = METHODS[AP][1]; args = [None] * regs; args[13] = AESP(); args[14] = Flt(ev0)
    name, regs_, ins, _ = METHODS[AP]
    METHODS[AP] = (name, regs_, regs_, code)   # all registers as args for the mid-method start
    try: out = run(w, AP, args, pc0=start)
    finally: METHODS[AP] = (name, regs_, ins, code)
    return out, w
o, w = site(); check('main ZSL lit night (T 1.98e10), slider 0 -> -0.7, logged', abs(o.v + 0.7) < 1e-6 and any('ZSL EV offset (main 3 / tele 5) x100=-70' in l for l in w.logs))
o, w = site(ev0=-0.33); check('slider -0.33 adds: -1.03', abs(o.v + 1.03) < 1e-6)
o, w = site(et=1_000_000, iso=50); check('daylight (1 ms ISO 50) -> -0.2', abs(o.v + 0.2) < 1e-6)
o, w = site(et=20_000_000, iso=300); check('main indoor (20 ms ISO 300, 6e9) -> -0.5, logged', abs(o.v + 0.5) < 1e-6 and any('x100=-50' in l for l in w.logs))
o, w = site(et=80_000_000, iso=12800); check('no light (80 ms ISO 12800) -> 0, unchanged', abs(o.v) < 1e-6)
o, w = site(cam='5'); check('tele, T 1.98e10 (indoor) -> 0', abs(o.v) < 1e-6)
o, w = site(cam='5', et=43_237_472, iso=800); check('tele indoor shot (log 1eeacab6, 3.5e10) -> 0', abs(o.v) < 1e-6)
o, w = site(cam='5', et=66_666_667, iso=1127); check('tele lit night (23:25, 7.5e10) -> -0.3, logged', abs(o.v + 0.3) < 1e-6 and any('x100=-30' in l for l in w.logs))
o, w = site(cam='5', et=1_000_000, iso=50); check('tele daylight -> -0.1', abs(o.v + 0.1) < 1e-6)
o, w = site(cam='5', et=80_000_000, iso=12800); check('tele no light -> 0', abs(o.v) < 1e-6)
o, w = site(cam='5', markers={'x96_teleev231_off.txt'}); check('tele off marker -> unchanged', o.v == 0.0)
o, w = site(cam='3', markers={'x96_teleev231_off.txt'}); check('tele marker leaves main on (-0.7)', abs(o.v + 0.7) < 1e-6)
o, w = site(cam='5', et=66_666_667, iso=1127, markers={'x96_mainev230_off.txt'}); check('main marker leaves tele on (lit night -0.3)', abs(o.v + 0.3) < 1e-6)
o, w = site(cam='9'); check('teleconverter 9 -> unchanged', o.v == 0.0)
o, w = site(cam='4'); check('UW -> unchanged', o.v == 0.0)
o, w = site(he=True); check('HDR+e -> unchanged', o.v == 0.0)
o, w = site(on=False); check('12 MP mode -> unchanged', o.v == 0.0)
o, w = site(markers={'x96_mainev230_off.txt'}); check('off marker -> unchanged', o.v == 0.0)
o, w = site(props={'X96ID': '3'}); check('no meter yet -> unchanged', o.v == 0.0)
o, w = site(iso=0); check('meter 0 -> unchanged', o.v == 0.0)
M = {'X96ID': '3', 'X96VET': Long(30_000_000), 'X96VISO': Integer(659), 'X96MANUALNS': Long(125_000_000)}
o, w = site(props=dict(M)); check('237: manual shutter (X96MANUALNS 1/8 s) -> main unchanged, not logged', o.v == 0.0 and not any('ZSL EV offset' in l for l in w.logs))
o, w = site(props=dict(M), ev0=-0.33); check('237: manual shutter keeps the user slider (-0.33)', abs(o.v + 0.33) < 1e-6)
o, w = site(props=dict(M, X96ID='5', X96VET=Long(66_666_667), X96VISO=Integer(1127))); check('237: manual shutter -> tele unchanged', o.v == 0.0)
o, w = site(props=dict(M), markers={'x96_manualev237_keep.txt'}); check('237: keep marker -> offset in manual (-0.7)', abs(o.v + 0.7) < 1e-6)
w = World({'X96ID': '3', 'X96VET': Long(30_000_000), 'X96VISO': Integer(659)}); w.on, w.he = True, False
print(n, 'X96_237 checks PASS')
