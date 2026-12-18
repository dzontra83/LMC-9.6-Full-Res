#!/usr/bin/env python3
"""X96_226 host checks: tele dark AF mode + FPS floor (X96V ov / rs / pv / tele226 / afx226). Usage: python3 test_226.py classes5_226.dex"""
import sys, re
src = open(__file__.replace('test_226.py', 't223_base.py')).read()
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
check('tele226: X96CAM 5 -> 1', run(W('5'), nm('tele226'), []) == 1)
check('tele226: main 3 -> 0', run(W('3'), nm('tele226'), []) == 0)
check('afx226: tele -> continuous-PICTURE 4', run(W('5'), nm('afx226'), []) == 4)
check('afx226: main -> continuous-VIDEO 3', run(W('3'), nm('afx226'), []) == 3)
check('afx226: tele + off marker -> 3', run(W('5', {'x96_tele_darkpic226_off.txt'}), nm('afx226'), []) == 3)

K = lambda k: 'CONTROL_' + k
def mk(m, cam, gaf=4, fps=(5, 30), markers=(), ae=0, reg=None):
    w = W(cam, markers); x = V(); x.m = m; x.ae = ae; x.exp152 = 0
    b = Bld({'SCALER_CROP_REGION': Rect(0, 0, 8000, 6000), K('AE_TARGET_FPS_RANGE'): Rng(Integer(fps[0]), Integer(fps[1])) if fps else None})
    orig = [Integer(gaf), None, reg, reg, b.vals[K('AE_TARGET_FPS_RANGE')]]
    return w, x, b, orig
def fr(b): r = b.vals[K('AE_TARGET_FPS_RANGE')]; return (int(r.lo), int(r.hi))
ov = 'LX96V;->ov(Ljava/lang/Object;Ljava/lang/Object;)V'; rs = 'LX96V;->rs(Ljava/lang/Object;Ljava/lang/Object;)V'
E0 = V(); E0.w = 0
w, x, b, o = mk(1, '5', reg=[E0]); run(w, ov, [x, b, o])
check('ov tele dark: AF mode continuous-PICTURE (4)', b.vals[K('AF_MODE')] == 4)
check('ov tele dark: FPS [5,30] -> [12,30]', fr(b) == (12, 30))
check('ov tele dark: centre AF/AE regions still set', getattr(b.vals.get(K('AF_REGIONS'), [None])[0], 'w', 0) == 1000 and b.vals.get(K('AE_REGIONS')) is b.vals.get(K('AF_REGIONS')))
w, x, b, o = mk(2, '5'); run(w, ov, [x, b, o])
check('ov tele hold: AF AUTO (1)', b.vals[K('AF_MODE')] == 1)
check('ov tele hold: FPS floor still 12', fr(b) == (12, 30))
w, x, b, o = mk(1, '3'); run(w, ov, [x, b, o])
check('ov main dark: AF continuous-VIDEO (3) as before', b.vals[K('AF_MODE')] == 3)
check('ov main dark: FPS untouched', fr(b) == (5, 30))
w, x, b, o = mk(1, '5', markers={'x96_tele_darkfps226_off.txt'}); run(w, ov, [x, b, o])
check('ov tele + fps off marker: FPS untouched, AF still 4', fr(b) == (5, 30) and b.vals[K('AF_MODE')] == 4)
w, x, b, o = mk(1, '5', markers={'x96_tele_darkpic226_off.txt'}); run(w, ov, [x, b, o])
check('ov tele + pic off marker: AF 3, FPS still raised', b.vals[K('AF_MODE')] == 3 and fr(b) == (12, 30))
w, x, b, o = mk(1, '5', fps=(15, 30)); run(w, ov, [x, b, o])
check('ov tele: lower already >= 12 -> untouched', fr(b) == (15, 30))
w, x, b, o = mk(1, '5', fps=(8, 10)); run(w, ov, [x, b, o])
check('ov tele: upper < 12 -> untouched (no invalid range)', fr(b) == (8, 10))
w, x, b, o = mk(1, '5', fps=None); run(w, ov, [x, b, o])
check('ov tele: no FPS range in request -> no crash, none set', b.vals.get(K('AE_TARGET_FPS_RANGE')) is None)
w, x, b, o = mk(1, '5', gaf=1); run(w, ov, [x, b, o])
check('ov tele: GCam AF AUTO (tap) -> AF mode not overridden', K('AF_MODE') not in b.vals)
w, x, b, o = mk(1, '5'); run(w, ov, [x, b, o]); run(w, rs, [x, b, o])
check('rs restores AF mode 4 and FPS [5,30]', b.vals[K('AF_MODE')] == 4 and fr(b) == (5, 30))
w, x, b, o = mk(1, '5'); run(w, ov, [x, b, o]); run(w, rs, [x, b, o[:4]])
check('rs with old 4-entry array: no crash, FPS left', fr(b) == (12, 30))
print(n, 'X96_226 checks PASS')
