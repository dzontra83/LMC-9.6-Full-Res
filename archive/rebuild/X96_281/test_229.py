#!/usr/bin/env python3
"""X96_229 host checks: no dark mode on the tele + 227 tap wait on the main camera (X96V.sm). Usage: python3 test_229.py classes5_229.dex"""
import sys, re
src = open(__file__.replace('test_229.py', 't223_base.py')).read()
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

sm = 'LX96V;->sm()V'
def S(af, since_tap_ms, markers=(), et=80_000_000, iso=12800, m=0, cam='3'):
    w = W(cam, markers); w.ris = 0; w.now = 1_000_000; x = V()
    for f in ('ae', 'st', 'la', 'le', 'li'): setattr(x, f, 0)
    x.m = m; x.cf = af; x.ce = 1; x.cd = 0.5; x.cx = et; x.cs = iso; x.ca = 1
    x.tt = w.now - since_tap_ms; x.tr = w.now; x.tl = 0; x.lx = 0; x.lf = 0.0; x.th = 0; x.ta = 0; x.ro = None
    run(w, sm, [x]); return x, w
x, w = S(3, 2500); check('tap scan running (af 3) 2.5 s after tap -> stays m 0', x.m == 0)
x, w = S(3, 5900); check('af 3 at 5.9 s -> still m 0', x.m == 0)
x, w = S(3, 6100); check('af 3 at 6.1 s -> dark on (cap)', x.m == 1)
x, w = S(4, 2500); check('tap locked (af 4) 2.5 s -> dark on as in 225', x.m == 1)
x, w = S(5, 2500); check('tap failed (af 5) 2.5 s -> dark on', x.m == 1)
x, w = S(3, 1500); check('af 3 at 1.5 s -> m 0 (2 s rule)', x.m == 0)
x, w = S(4, 1500); check('af 4 at 1.5 s -> m 0 (2 s rule)', x.m == 0)
x, w = S(3, 2500, {'x96_tapwait227_off.txt'}); check('off marker -> 225 behaviour (dark on)', x.m == 1)
x, w = S(3, 2500, iso=800); check('bright (ISO 800) -> m 0', x.m == 0)
x, w = S(3, 10_000_000); check('no tap (tt old) and af 3 -> dark on', x.m == 1)
x, w = S(2, 10_000_000, cam='5'); check('tele, dark, no tap -> stays m 0 (stock GCam AF), nothing re-sent', x.m == 0 and w.ris == 0)
x, w = S(4, 2500, cam='5'); check('tele after a locked tap -> stays m 0', x.m == 0)
x, w = S(2, 10_000_000, cam='5', markers={'x96_tele_dark229_on.txt'}); check('tele + on marker -> dark mode m 1 again', x.m == 1)
x, w = S(2, 10_000_000, cam='4'); check('UW dark -> m 1 (unchanged)', x.m == 1)
print(n, 'X96_229 checks PASS')
