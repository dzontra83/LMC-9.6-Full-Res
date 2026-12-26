"""Host check for X96_489 with the phone model of 471 / 472 (GCam's own frame code): how many 50 MP frames leave and arrive when GCam's number and ours differ.
python3 verify489.py SMALI488 SMALI489 GCAM_SMALI... [-only WORD]      (smali of classes5; the model does not know X96Fast476, X96Merge478, X96Timer475 -> stand-ins as for verify486.py)"""
import sys, types
from pathlib import Path
HERE = Path(__file__).resolve().parent; R = HERE.parent; sys.dont_write_bytecode = True
for d in ('X96_467', 'X96_471', 'X96_472'): sys.path.insert(0, str(R / d))
_c = (R / 'X96_472' / 'cam472.py').read_text(); _a = "(P471 / 'cam471.py').read_text()"; assert _c.count(_a) == 1                       # GCam's ring in the model: 40 frames instead of 25
m = types.ModuleType('cam472'); m.__file__ = str(R / 'X96_472' / 'cam472.py'); sys.modules['cam472'] = m
exec(compile(_c.replace(_a, _a + ".replace('s.ring[:-25]', 's.ring[:-40]').replace('s.ring[-25:]', 's.ring[-40:]')"), 'cam472.py', 'exec'), m.__dict__)
_s = (R / 'X96_472' / 'verify472.py').read_text(); _i = _s.index('\nMAIN = True'); _s = _s[:_i].replace("HERE = Path(__file__).resolve().parent", "HERE = R / 'X96_472'"); exec(compile(_s, 'verify472.py', 'exec'), globals())
START = start


def begin(d, lens, he, ours, gcam, **k):
    """ours: LMC's setting of this lens; gcam: what GCam took over (only 489 knows it)"""
    p = START(d, lens, he, **k); p.advance(1500); p.zsl = ours
    if d == NEW and gcam: p.static['LX96Mem489;->gcam:I'] = gcam
    p.photo(he=he, zsl=min(ours, 15)) if he else p.photo(zsl=gcam or ours); return p


def through(p):
    """489 as apply uses it: X96Mem489.next in place of next150, leave for a frame that never came. -> what leave said"""
    run = p.call; said = []
    def call(k, *v):
        if k != 'Lacquire;->next150(Lprw;)Lpng;' or getattr(p, 'inside', 0): return run(k, *v)
        p.inside = 1
        try:
            x = run('LX96Mem489;->next(Lprw;)Lpng;', *v)
            if not x: said.append(bool(run('LX96Mem489;->leave(Lprw;)Z', *v)))
            return x
        finally: p.inside = 0
    p.call = call; return said


def left(lens, he, k):
    """the frames that never came are all left out, the photo after it is not touched; without a single 50 MP frame everything stays as in 488; off file: never"""
    p = begin(NEW, lens, he, 15, 15); need = 20 if he else 17; said = through(p); p.muteS = k; r = p.photo(he=he); p.muteS = 0; n = len(said); q = p.photo(he=he); want = [k > 1] * (need - k + 1)
    z = begin(NEW, lens, he, 15, 15, off=('x96_mem489_off.txt',)); no = through(z); z.muteS = k; z.photo(he=he)
    return [res('lens %s %s, %d of %d come: %d left out' % (lens, MODE(he), k - 1, need, sum(said)), ([] if said[:n] == want and r['frames'] == k - 1 else ['leave %s' % said[:n]]) + ([] if len(said) == n else ['next photo %s' % said[n:]]) + (['off file: %s' % no] if any(no) else []) + faults(p, q, need, he))]


def say(p, r): return '%2d sent, GCam got %2d, without %d, ready %5d ms%s' % (r['n'], r['frames'], r['none'], r['end'], ''.join('  [%s]' % l.split('RETRY')[1][:70].strip(': ') for l in r['log'] if 'RETRY' in l))


def log5(lens, before, ours, gcam):
    """the tester's photos: 488 with GCam's number `before` / 489 where GCam has `gcam`"""
    o = []
    p = begin(OLD, lens, 0, ours, before); r = p.photo(zsl=before); bad = r['n'] > 28; o.append((bad == (before + 2 > min(28, ours + 2)), '       488 lens %s, setting %d, GCam %d: %s' % (lens, ours, before, say(p, r))))
    p = begin(NEW, lens, 0, ours, gcam); r = p.photo(zsl=gcam); f = [] if (r['n'], r['frames'], r['none']) == (gcam + 2,) * 2 + (0,) and 'RETRY' not in say(p, r) else ['frames']
    o.append(res('489 lens %s, setting %d, GCam %d: %s' % (lens, ours, gcam, say(p, r)), f + faults(p, r, gcam + 2))); return o


def every(lens, n):
    """each number from 6 to 26: exactly as many as GCam takes, as with 488"""
    w = []
    for d in OLD, NEW: p = begin(d, lens, 0, n, n); r = p.photo(zsl=n); w.append(r)
    f = [x for x in ('n', 'frames', 'order', 'first', 'last', 'end', 'toast') if w[0][x] != w[1][x]]; return [res('lens %s, %d frames: %s' % (lens, n, say(p, w[1])), f + faults(p, w[1], n + 2))]


def short(lens, n, more):
    """GCam asks for more than it said: 488 sends the whole burst again, 489 goes on at once with what is there"""
    o = []
    for d in OLD, NEW: p = begin(d, lens, 0, n, n); r = p.photo(zsl=n + more, hang=30000); o.append((p, r))
    (p0, a), (p, b) = o; f = [] if (b['n'], b['frames'], b['none']) == (n + 2, n + 2, more) and b['end'] < 2600 and not p.crash and not [x for x in p.simg if x.f['open']] else ['frames']
    return [(True, '       488 lens %s, %d frames, GCam wants %d more: %s' % (lens, n, more, say(p0, a))), res('489 lens %s, %d frames, GCam wants %d more: %s' % (lens, n, more, say(p, b)), f)]


def stop(lens, he, n, k):
    """the camera sends k - 1 frames of the photo and then nothing more, also not when asked again. The next photo is whole"""
    o = []; need = 20 if he else n + 2
    for d in OLD, NEW:
        p = begin(d, lens, he, n, n); p.muteS = k; r = p.photo(he=he, **({} if he else dict(zsl=n))); p.muteS = 0; q = p.photo(he=he, **({} if he else dict(zsl=n))); o.append((p, r, q))
    (p0, a, a2), (p, b, b2) = o; had = k - 1; near = had >= need - max(1, (need + 5) // 10)
    f = (['fewer frames than 488'] if b['frames'] < a['frames'] else []) + (['longer than 488'] if b['end'] > a['end'] + 100 else []) + (['only %d of %d' % (b['frames'], had)] if had and b['frames'] < had else []) + (['asked again'] if near and 'more sent' in say(p, b) else []) \
        + (['not asked again'] if not near and had and 'more sent' not in say(p, b) else []) + (['too slow'] if had and b['end'] > (5500 if near else 9500) else []) + faults(p, b2, need, he)
    return [(True, '       488 lens %s %s, %d of %d come: %s' % (lens, MODE(he), had, need, say(p0, a))), res('489 lens %s %s, %d of %d come: %s' % (lens, MODE(he), had, need, say(p, b)), f)]


def gone(lens, he, which):
    """frames the camera loses once: they are asked for again one by one (179), as before"""
    o = []
    for d in OLD, NEW: p = begin(d, lens, he, 15, 15); p.dropS = set(which); r = p.photo(he=he); w = faults(p, r, 20 if he else 17, he); q = p.photo(he=he); o.append((p, r, q, w))
    (p0, a, a2, w0), (p, b, b2, w) = o; f = [x for x in ('n', 'frames', 'order', 'end') if a[x] != b[x]] + w + faults(p, b2, 20 if he else 17, he)
    return [res('lens %s %s, %s lost: %s' % (lens, MODE(he), which, say(p, b)), f)]


def tight(lens, he, mb):
    """8 frames come and hardly any memory is left: no more is asked for than fits (HDR+ Enhanced: at most the 9 of its first part)"""
    p = begin(NEW, lens, he, 15, 15); p.photo(he=he); p.mem = mb; p.muteS = 9; r = p.photo(he=he); p.muteS = 0; m = [int(l.split(' are in, ')[1].split()[0]) for l in r['log'] if 'more sent' in l]; most = max(0, (mb - 700) // 110)
    return [res('489 lens %s %s, %d MB free: %s' % (lens, MODE(he), mb, say(p, r)), [] if (m == [min(most, 9 if he else 17 - 8)] if most else not m) and r['frames'] >= 8 and not p.crash else ['asked for %s' % m])]


def off489(lens):
    """x96_mem489_off.txt: as 488, also with a wrong number"""
    w = [begin(d, lens, 0, 15, 15, off=('x96_mem489_off.txt',)).photo(zsl=20) for d in (OLD, NEW)]; return [res('off file, lens %s' % lens, [x for x in ('n', 'frames', 'order', 'end', 'log') if (w[0][x] != w[1][x] if x != 'log' else len(w[0][x]) != len(w[1][x]))])]


JOBS = [(log5, '5', 30, 30, 26), (log5, '3', 30, 25, 25), (log5, '3', 25, 25, 25), (log5, '3', 15, 25, 25), (log5, '4', 10, 15, 15)] + [(every, l, n) for l, a in (('3', range(6, 27)), ('5', (7, 15, 20, 26)), ('4', (10, 15, 26)), ('9', (15, 25))) for n in a] \
    + [(short, l, 15, k) for l in '35' for k in (1, 2, 5, 9)] + [(stop, l, 0, 25, k) for l in '35' for k in (27, 26, 25, 20)] + [(stop, l, h, 15, k) for l in '35' for h in (0, 1) for k in (17, 16, 12, 6, 2)] + [(stop, '3', 1, 15, k) for k in (19, 20)] \
    + [(gone, l, h, w) for l in '35' for h in (0, 1) for w in ([3], [4, 5, 9])] + [(tight, l, h, mb) for l in '35' for h in (0, 1) for mb in (400, 1000, 3000)] + [(left, l, h, k) for l in '35' for h in (0, 1) for k in (1, 2, 12, 16)] + [(off489, l) for l in '35']
_m = (R / 'X96_471' / 'verify471.py').read_text(); MAIN = True; exec(compile(_m[_m.index("if __name__ == '__main__'"):], 'verify471.py', 'exec'), globals())
