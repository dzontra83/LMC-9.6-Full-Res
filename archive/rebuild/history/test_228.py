#!/usr/bin/env python3
"""X96_228 host checks: dark one-shot centre AF sweep (X96V.sm / ov / tg228). Usage: python3 test_228.py classes5_228.dex"""
import sys, re
src = open(__file__.replace('test_228.py', 't223_base.py')).read()
# extra ops for X96V
src = src.replace("        elif op == 'check-cast': pass\n", """        elif op == 'check-cast': pass
        elif op in ('iget', 'iget-wide', 'iget-boolean'): R[r[0]] = getattr(R[r[1]], a.split('->')[1].split(':')[0], 0)
        elif op in ('iput', 'iput-wide', 'iput-object', 'iput-boolean'): setattr(R[r[1]], a.split('->')[1].split(':')[0], R[r[0]])
        elif op == 'new-array': R[r[0]] = [None] * R[r[1]]
        elif op == 'aget-object': R[r[0]] = R[r[1]][R[r[2]]]
        elif op == 'aput-object': R[r[1]][R[r[2]]] = R[r[0]]
        elif op == 'array-length': R[r[0]] = len(R[r[1]])
        elif op == 'mul-int/lit8': R[r[0]] = R[r[1]] * int(a.split(', ')[2])
        elif op == 'div-int/lit8': R[r[0]] = int(R[r[1]] / int(a.split(', ')[2]))
        elif op == 'sub-int/2addr': R[r[0]] = R[r[0]] - R[r[1]]
        elif op == 'add-int/2addr': R[r[0]] = R[r[0]] + R[r[1]]
        elif op == 'add-int': R[r[0]] = R[r[1]] + R[r[2]]
        elif op == 'div-long': R[r[0]] = int(R[r[1]] / R[r[2]])
        elif op == 'mul-long': R[r[0]] = R[r[1]] * R[r[2]]
        elif op == 'add-long': R[r[0]] = R[r[1]] + R[r[2]]
        elif op == 'xor-int/lit8': R[r[0]] = R[r[1]] ^ int(a.split(', ')[2])
        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])
        elif op == 'cmpl-float' or op == 'cmpg-float': x_, y_ = R[r[1]], R[r[2]]; R[r[0]] = (x_ > y_) - (x_ < y_)
        elif op == 'sub-float': R[r[0]] = R[r[1]] - R[r[2]]
        elif op == 'sub-int': R[r[0]] = R[r[1]] - R[r[2]]
        elif op == 'neg-float': R[r[0]] = -R[r[1]]
        elif op in ('move', 'move/from16', 'move-wide', 'move-wide/from16', 'move-object', 'move-object/from16'): R[r[0]] = R[r[1]]
        elif op in ('iget-object',): R[r[0]] = getattr(R[r[1]], a.split('->')[1].split(':')[0], None)
""")
src = src.replace("elif op == 'new-instance': R[r[0]] =", "elif op == 'new-instance': R[r[0]] = V() if ('Range' in a or 'Rect;' in a or 'MeteringRectangle' in a) else")
src = src.replace("'Landroid/app/Dialog;': type(o).__name__ == 'Dlg'}[t]", "'Landroid/app/Dialog;': type(o).__name__ == 'Dlg', 'Landroid/util/Range;': type(o).__name__ in ('Rng', 'V') and hasattr(o, 'hi'), 'Landroid/graphics/Rect;': type(o).__name__ == 'Rect', '[Landroid/hardware/camera2/params/MeteringRectangle;': type(o) is list}[t]")
class V: pass
class Prw: pass
exec(src)
class Rng:
    def __init__(s, lo, hi): s.lo, s.hi = lo, hi
    def __repr__(s): return 'Rng(%s,%s)' % (s.lo, s.hi)
class Rect:
    def __init__(s, l, t, r, b): s.left, s.top, s.r, s.b = l, t, r, b
class Bld:
    def __init__(s, vals): s.vals = dict(vals)
_base = call
def call(w, sig, v):
    if 'Builder;->get' in sig: return v[0].vals.get(v[1])
    if 'Builder;->set' in sig: v[0].vals[v[1]] = v[2]; return None
    if 'Range;->getUpper' in sig: return v[0].hi
    if 'Range;->getLower' in sig: return v[0].lo
    if 'Range;-><init>' in sig: v[0].lo, v[0].hi = v[1], v[2]; return None
    if 'Rect;->width' in sig: return v[0].r - v[0].left
    if 'Rect;->height' in sig: return v[0].b - v[0].top
    if 'Rect;-><init>' in sig: v[0].left, v[0].top, v[0].r, v[0].b = v[1:]; return None
    if 'MeteringRectangle;-><init>' in sig: v[0].rect, v[0].w = v[1], v[2]; return None
    if 'MeteringRectangle;->getMeteringWeight' in sig: return getattr(v[0], 'w', 0)
    if 'Ljava/lang/Integer;->valueOf' in sig: return Integer(v[0])
    if 'Ljava/lang/Integer;->intValue' in sig: return int(v[0])
    if 'Ljava/lang/Object;->equals' in sig: return int(v[0] == v[1] or (v[0] is True and v[1] is True))
    if sig.startswith('LX96V;->'):
        key = sig
        if key in METHODS: return run(w, key, v)
    return _base(w, sig, v)
def nm(n): return [k for k in METHODS if k.startswith('LX96V;->' + n + '(')][0]
_newinst = None
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def W(cam, markers=()):
    w = World({'X96CAM': cam}, markers=set(markers)); w.logs = []; return w
# patch new-instance for Range / Rect / MeteringRectangle
import types
_run = run
def run(w, m, args):
    return _run(w, m, args)
src2 = None


_c2 = call
MOCK = set()
def call(w, sig, v):
    for m in ('ri', 'tg228'):
        if sig.startswith('LX96V;->' + m + '(') and m in MOCK: w.calls.append(m); return None
    if sig.startswith('Lpic;->p('): w.calls.append('build:' + str(v[0].a.vals.get('CONTROL_AF_TRIGGER'))); return 'PRJ'
    if sig.startswith('Lpmw;->f('): w.calls.append('capture'); return 1
    if sig.startswith('Lpmw;->h('): w.calls.append('repeat'); return 1
    return _c2(w, sig, v)
sm = 'LX96V;->sm()V'; ovm = 'LX96V;->ov(Ljava/lang/Object;Ljava/lang/Object;)V'
def mkx(m, af, et=80_000_000, iso=12800, since_tap=100_000, markers=(), sw=1, **kw):
    w = W('5', markers); w.now = 10_000_000; w.calls = []; x = V()
    for f in ('ae', 'st', 'la', 'le', 'li', 'fs', 'sc', 'sr', 'nq'): setattr(x, f, 0)
    x.m = m; x.cf = af; x.ce = 2; x.cd = 0.5; x.cx = et; x.cs = iso; x.ca = 1; x.sw = sw
    x.tt = w.now - since_tap; x.tr = w.now; x.tl = 0; x.lx = 0; x.lf = 0.0; x.th = w.now; x.ta = w.now; x.tg = w.now; x.ei = 0; x.ro = None
    for k, val in kw.items(): setattr(x, k, val)
    return w, x
def S(*a, **k):
    MOCK.update({'ri', 'tg228'}); w, x = mkx(*a, **k); run(w, sm, [x]); return x, w
x, w = S(0, 2); check('dark on (no tap) -> m 3 sweep, trigger fired once', x.m == 3 and w.calls == ['tg228'] and x.fs == 0 and x.sc == 0)
x, w = S(0, 2, sw=0); check('sweep off marker -> m 1 continuous-video (227)', x.m == 1 and w.calls == ['ri'])
x, w = S(0, 4, since_tap=2500); check('dark on after a locked tap -> hold, tap focus kept (sr 6), no sweep', x.m == 2 and x.sr == 6 and x.ae == 1 and w.calls == ['ri'])
x, w = S(0, 3, since_tap=2500); check('tap still scanning -> stays m 0 (227 rule)', x.m == 0)
x, w = S(3, 3, tg=10_000_000 - 500); check('m 3 + ACTIVE_SCAN -> scan seen, still m 3', x.m == 3 and x.sc == 1 and w.calls == [])
x, w = S(3, 4, sc=1, tg=10_000_000 - 1300); check('m 3 + FOCUSED_LOCKED after scan -> hold sr 4, AE lock, EI stored', x.m == 2 and x.sr == 4 and x.ae == 1 and x.ei == 80_000 * 12800 and w.calls == ['ri'])
x, w = S(3, 5, sc=1, tg=10_000_000 - 1300); check('m 3 + NOT_FOCUSED_LOCKED -> hold sr 5', x.m == 2 and x.sr == 5)
x, w = S(3, 4, sc=0, tg=10_000_000 - 300); check('stale lock 300 ms after trigger (no scan seen) -> still m 3', x.m == 3)
x, w = S(3, 4, sc=0, tg=10_000_000 - 900); check('lock 900 ms after trigger without a seen scan -> hold', x.m == 2 and x.sr == 4)
x, w = S(3, 1, sc=1, tg=10_000_000 - 2900); check('m 3 still passive at 2.9 s -> waits', x.m == 3)
x, w = S(3, 1, sc=1, tg=10_000_000 - 3100); check('m 3 timeout 3 s -> hold sr 5', x.m == 2 and x.sr == 5)
x, w = S(2, 0, sr=4, ae=0, th=10_000_000 - 15_000, ei=80_000 * 12800); check('focused hold 15 s -> kept (was 10 s)', x.m == 2 and w.calls == [])
x, w = S(2, 0, sr=4, ae=0, th=10_000_000 - 31_000, ei=80_000 * 12800); check('focused hold 31 s -> refocus sweep', x.m == 3 and w.calls == ['tg228'])
x, w = S(2, 0, sr=5, ae=0, th=10_000_000 - 11_000, ei=80_000 * 12800); check('not-focused hold 11 s -> refocus sweep', x.m == 3 and w.calls == ['tg228'])
x, w = S(2, 0, sr=6, ae=0, th=10_000_000 - 100_000, ei=80_000 * 12800); check('tap-kept hold 100 s -> no timed refocus', x.m == 2 and w.calls == [])
x, w = S(2, 0, sr=4, ae=0, th=10_000_000 - 5_000, ei=80_000 * 12800, et=30_000_000, iso=12800); check('brightness / 2.7 -> refocus sweep', x.m == 3 and w.calls == ['tg228'])
x, w = S(2, 0, sr=4, ae=0, th=10_000_000 - 5_000, ei=30_000 * 4000, et=80_000_000, iso=12800); check('brightness x 8.5 -> refocus sweep', x.m == 3)
x, w = S(2, 0, sr=4, ae=0, th=10_000_000 - 5_000, ei=80_000 * 12800, et=60_000_000, iso=11000); check('brightness x0.64 (AE noise) -> kept', x.m == 2 and w.calls == [])
x, w = S(2, 0, sr=4, ae=1, th=10_000_000 - 5_000, ta=10_000_000 - 1000, ei=80_000 * 12800, et=30_000_000); check('AE locked -> no brightness check', x.m == 2)
x, w = S(2, 0, sw=0, ae=0, th=10_000_000 - 11_000); check('sweep off: hold 10 s expiry -> m 1 (227)', x.m == 1 and w.calls == ['ri'])
x, w = S(3, 2, et=10_000_000, iso=400, sc=1, tg=10_000_000 - 500); check('bright again during sweep -> dark off m 0', x.m == 0)
# ov AF mode per state
def OV(m):
    MOCK.clear(); w, x = mkx(m, 0); b = Bld({'SCALER_CROP_REGION': Rect(0, 0, 8000, 6000)}); run(w, ovm, [x, b, [Integer(4), None, None, None]]); return b.vals.get('CONTROL_AF_MODE')
check('ov: m 1 -> VIDEO 3, m 2 -> AUTO 1, m 3 -> AUTO 1', OV(1) == 3 and OV(2) == 1 and OV(3) == 1)
# tg228: one capture with trigger START, builder back to IDLE, then the repeating re-send
MOCK.clear(); MOCK.add('ri'); w, x = mkx(3, 0); b = Bld({'SCALER_CROP_REGION': Rect(0, 0, 8000, 6000), 'CONTROL_AF_MODE': Integer(4)})
pic = V(); pic.a = b; x.rl = pic; x.rw = V(); x.rc = V(); x.rh = V(); x.ro = [Integer(4), None, None, None]
run(w, 'LX96V;->tg228()V', [x])
check('tg228: build with trigger 1 -> capture -> trigger 0 -> ri', w.calls == ['build:1', 'capture', 'ri'] and b.vals['CONTROL_AF_TRIGGER'] == 0 and b.vals['CONTROL_AF_MODE'] == 1)
MOCK.clear(); MOCK.add('ri'); w, x = mkx(3, 0); x.rl = None; run(w, 'LX96V;->tg228()V', [x]); check('tg228: no repeating request yet -> nothing sent', w.calls == [])
print(n, 'X96_228 checks PASS')
