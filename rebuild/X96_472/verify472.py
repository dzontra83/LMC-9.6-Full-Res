"""Host check for X96_472: the photos of verify471.py again, now with GCam's HDR+ library as the judge (cam472.py), and what is new.
python3 verify472.py SMALI470 SMALI472 GCAM_SMALI... [-471 SMALI471] [-only WORD]"""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
BEFORE = sys.argv.pop(sys.argv.index('-471') + 1) if '-471' in sys.argv else None
if BEFORE: sys.argv.remove('-471')
_s = (HERE.parent / 'X96_471' / 'verify471.py').read_text()
for a, b in (("from cam471 import *", "from cam472 import *"),
             ("\n    if len({x[1] for x in r['got']}) != len(r['got']): f.append('a frame was used twice')", "\n    if not getattr(p, 'judge', 1): p.refusal = []\n    f += ['library: ' + x for x in p.refusal]\n    if len({x[1] for x in r['got']}) != len(r['got']): f.append('a frame was used twice')"),
             ("if what == 'flash': a['extra'] = flash; own = False", "if what == 'flash': a['extra'] = flash; own = False; p.judge = 0"),
             ("    for z in 1, 2: q = p1.photo(he=he)\n", "    p1.judge = 1\n    for z in 1, 2: q = p1.photo(he=he)\n"),
             ("if __name__ == '__main__':", "if __name__ == '__main__' and MAIN:")): assert _s.count(a) == 1, a; _s = _s.replace(a, b)
MAIN = False; exec(compile(_s, 'verify471.py', 'exec'), globals())


def before(lens, he):
    """471 in the same model: it has to fail as on his phone (log 25 Dec 05:51-05:56), or the model still misses the point"""
    if not BEFORE: return []
    p = phones(BEFORE)(lens, he=he); p.viewfinder(); p.advance(900); r = p.photo(he=he); x = p.refusal
    return [('photo thrown away' in ' '.join(x) and r['frames'] == (20 if he else 17), '%-6s lens %s %s, build 471: %s' % ('ok' if x else 'WRONG', lens, MODE(he), '; '.join(x[-2:]) or 'taken by the library, but his phone says no'))]
def values(lens, he):
    """what the library reads about every frame of the photo: 470 (GCam's own stills) and 472, value by value"""
    K = list(ASKED) + ['CONTROL_AF_STATE', 'SENSOR_EXPOSURE_TIME', 'SENSOR_SENSITIVITY', 'COLOR_CORRECTION_GAINS', 'STATISTICS_LENS_SHADING_CORRECTION_MAP']; w = []
    for d in OLD, NEW:
        p = start(d, lens, he); p.photo(he=he); r = p.photo(he=he); w.append([[V(p.rd(m, k)) for k in K] + [round(g, 2)] for m, ts, prw, g in r['got']])
    f = []
    for i, (a, b) in enumerate(zip(*w)):
        la, lb = a[K.index('SENSOR_EXPOSURE_TIME')] * a[K.index('SENSOR_SENSITIVITY')] * a[-1], b[K.index('SENSOR_EXPOSURE_TIME')] * b[K.index('SENSOR_SENSITIVITY')] * b[-1]
        if abs(la / lb - 1) > .012: f.append('frame %d: light %.0f, 470 %.0f' % (i, lb, la))
        f += ['frame %d: %s %s, 470 %s' % (i, k, y, x) for k, x, y in zip(K, a, b) if k in ASKED and x != y]
    return [res('lens %s %s: 3A settings and light of all %d frames as with GCam\'s own stills' % (lens, MODE(he), len(w[1])), f)]
def net(lens, he):
    """a library that never takes our frames: one photo lost, then GCam's own stills again (HDR+ Enhanced as in 470)"""
    n = 20 if he else 17; o = []; p0, p = start(OLD, lens, he), start(NEW, lens, he); p.deaf = True; q = [p0.photo(he=he) for i in range(3)]; r = [p.photo(he=he) for i in range(3)]
    said = [x for x in p.lines if 'X96_472 GCam gave our frames back' in x]; own = lambda x: any('its stills get our frames' in l for l in x['log'][:]) 
    o.append(res('lens %s %s: refused once, noticed' % (lens, MODE(he)), [] if len(said) == 1 and own(r[0]) and not own(r[1]) and not own(r[2]) else ['log %s, native %s' % (said, [own(x) for x in r])]))
    opn = lambda p: sum(x.f['open'] for x in p.simg)                      # (470's spare frames stay in the reader until the next photo)
    p.refusal = []; f = faults(p, r[2], n, he, own=not he, left=opn(p0) if he else 0)
    if he: f += ['not as 470: %s %s, 470 %s' % (x, r[2][x], q[2][x]) for x in ('order', 'frames', 'late', 'none') if r[2][x] != q[2][x]] + ['not as 470: %s %d, 470 %d' % (x, r[2][x], q[2][x]) for x in ('first', 'last', 'end', 'back') if abs(r[2][x] - q[2][x]) > 40]
    o.append(res('lens %s %s: the photos after it' % (lens, MODE(he)), f, line(r[2]))); return o
def kept(lens, he):
    """frames that come back after the merge (3.7 s and later) are no refusal; neither is a camera that is closed"""
    p = start(NEW, lens, he); f = []
    for i in range(3):
        r = p.photo(he=he, quiet=3700); [p.call('LX96Hold;->gone(J)V', t) for m, t, prw, g in r['got']]
        if not any('its stills get our frames' in l for l in r['log']): f.append('photo %d not native' % (i + 1))
    r = p.photo(he=he, quiet=5); p.j('pmw', 'c()V', p.pmw); [p.call('LX96Hold;->gone(J)V', t) for m, t, prw, g in r['got']]
    if [x for x in p.lines if 'X96_472 GCam gave' in x]: f.append('false alarm')
    return [res('lens %s %s: normal end of three photos, then the camera closed right after one: no false alarm' % (lens, MODE(he)), f)]


def closing(c):
    """X96F / X96R.close: the picture is closed and counted as before, and the stand-in hears of it"""
    o = []; w = []
    for d in OLD, NEW:
        p = start(d, '3', 1); heard = []; run = p.call
        def call(k, *v, run=run): heard.append(v[0]) if k == 'LX96Hold;->gone(J)V' else 0; return run(k, *v)
        img = Obj('Landroid/media/Image;', ts=77000000123, open=1); g = Obj('Lpng;', g=img, d=77000000123, a=32, b=8192, c=6144)
        x = Obj('L%s;' % c, k=0, i=g, b=None, geomW306=8160, geomH306=6128, geomStride306=16384); p.p['X96Held393'] = Obj('Ljava/util/HashMap;', d={Box('Long', 77000000123): 1, Box('Long', 5): 1}); n = len(p.lines); shut = []
        p.call = call; old = p.invoke
        def invoke(kind, cls, sig, name, params, ret, v, old=old):
            if cls == 'Lpng;' and name == 'close': shut.append(v[0] is g); return
            if cls == 'Lpng;' and name == 'd': return 77000000123
            if cls.startswith('LTemporalBinning'): return 0
            return old(kind, cls, sig, name, params, ret, v)
        p.invoke = invoke; run('L%s;->close()V' % c, x); w.append((shut, [re.sub(r'tNs=.*', '', l) for l in p.lines[n:]], len(p.p['X96Held393'].f['d']), heard))
    (a, b) = w; f = ([] if a[:3] == b[:3] and a[0] == [True] else ['470 %s, 472 %s' % (a, b)]) + ([] if a[3] == [] and b[3] == [77000000123] else ['heard %s' % b[3]])
    return [res('%s.close: %s' % (c, b[1]), f)]


JOBS = [(before, l, h) for l in '3459' for h in (0, 1)] + [(values, l, h) for l in '3459' for h in (0, 1)] + [(net, l, h) for l in '35' for h in (0, 1)] + [(kept, l, h) for l in '35' for h in (0, 1)] + [(closing, c) for c in ('X96F', 'X96R')] + JOBS
MAIN = True; exec(compile(_s[_s.index("if __name__ == '__main__'"):], 'verify471.py', 'exec'), globals())
