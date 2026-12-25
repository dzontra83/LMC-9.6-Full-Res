"""Host check for X96_471: whole photos through GCam's own frame code (cam471.py), 471 against 470.
python3 verify471.py SMALI470 SMALI471 GCAM_SMALI... [-only WORD]"""
import multiprocessing, os, sys, time
sys.setrecursionlimit(8000)
from cam471 import *
A = sys.argv[1:]; ONLY = A[A.index('-only') + 1] if '-only' in A else ''; A = A[:A.index('-only')] if ONLY else A
OLD, NEW, GC = A[0], A[1], A[2:]; PH = {}
def phones(d): return PH.setdefault(d, phone(d, GC))
V = lambda x: x.a[0] if isinstance(x, Arr) else getattr(x, 'v', x)
MODE = lambda he: 'HDR+E' if he else 'normal'


def start(d, lens='3', he=0, off=(), **k):
    p = phones(d)(lens, he=he, **k); p.files |= set(off); p.viewfinder(); p.advance(900); return p
def faults(p, r, frames, he=0, own=True, order=None, gain=1.0, left=0):
    """what is not as it should be after a photo (nothing = all fine)"""
    f = []; X = lambda m, k: V(p.rd(m, k)); live = {t: q for t, q in p.live}
    if p.crash: f.append('crash %s' % p.crash[:2])
    if r['frames'] != frames or r['late'] or r['none']: f.append('frames %d late %d none %d' % (r['frames'], r['late'], r['none']))
    if order and r['order'] not in order: f.append('order ' + short(r['order']))
    if sum(x.f['open'] for x in p.simg) != left: f.append('%d 50 MP pictures not closed' % sum(x.f['open'] for x in p.simg))
    if len(r['toast']) != 1: f.append('toasts %s' % r['toast'])
    if r['back'] is None or p.rep is None or ''.join(k for _, k in p.trace)[-20:] != 'P' * 20: f.append('viewfinder not back')
    for i, (m, ts, prw, g) in enumerate(r['got']):
        q = live.get(ts)
        if q is None: f.append('frame %d is no picture of this photo' % i); continue
        if own and X(m, 'SENSOR_TIMESTAMP') != ts: f.append('frame %d: time of another frame' % i)
        if own and (X(m, 'SENSOR_EXPOSURE_TIME') != int(p.keyms(q) * 1e6) or X(m, 'SENSOR_SENSITIVITY') != p.iso(q)): f.append('frame %d: exposure of another frame' % i)
        if own and [X(m, k)[-1] for k in ('COLOR_CORRECTION_GAINS', 'STATISTICS_LENS_SHADING_CORRECTION_MAP', 'SENSOR_NOISE_PROFILE')] != ['S'] * 3: f.append('frame %d: colour data of another frame' % i)
        w = .55 if he and p.lens in '59' and p.iso(q) >= 800 else 1.0                       # (379)
        if gain and abs(g - w) > .012: f.append('frame %d: gain %.3f instead of %.2f' % (i, g, w))
    if len({x[1] for x in r['got']}) != len(r['got']): f.append('a frame was used twice')
    for x in p.pmg.f['g'].f['d'] + p.pmg.f['h'].f['g'].f['d'] + [y for z, y in p.ring]:
        if x.f['d'] and x.f['d'].f['b'] in live: f.append("a 50 MP frame in GCam's 12 MP queues"); break
    h = p.pmw.f['a']
    if h.cls == 'LX96Hold;' and (h.f['hold'] or h.f['shot'] or h.f['held'].f['d'] or h.f['stills'].f['d'] or h.f['frames'].f['d']): f.append('stand-in still busy')
    return f
def res(name, f, info=''): return (not f, '%-6s %s  %s%s' % ('ok' if not f else 'WRONG', name, info, '  ' + '; '.join(f[:4]) if f else ''))
def line(r): return '%-22s first %s last %s ready %s viewfinder %s done-message %s' % (short(r['order']), *['%4d' % r[k] if r[k] is not None else '   -' for k in ('first', 'last', 'end', 'back')], r['toast'])


# ---------------------------------------------------------------- the checks; each returns [(fine?, text)]
def plain(lens, he):
    """first, second and third photo after opening"""
    o = []; n = 20 if he else 17; p0, p1 = start(OLD, lens, he), start(NEW, lens, he)
    for k in 1, 2, 3:
        a, b = p0.photo(he=he), p1.photo(he=he)
        o.append((True, '       lens %s %-6s %d  470 %s\n                        471 %s' % (lens, MODE(he), k, line(a), line(b))))
        o.append(res('lens %s %s photo %d: complete, every frame with its own data, nothing in between' % (lens, MODE(he), k), faults(p1, b, n, he, order={'|S' + 'S' * (n - 1) + '|P', '|D|S' + 'S' * (n - 1) + '|P'}) + ([] if b['last'] <= a['last'] + 5 and b['back'] <= a['back'] + 5 else ['slower than 470'])))
    return o
def lost(lens, he, which):
    n = 20 if he else 17; p = start(NEW, lens, he); p.photo(he=he); p.dropS = set(which); r = p.photo(he=he)
    return [res('lens %s %s, frame(s) %s lost' % (lens, MODE(he), which), faults(p, r, n, he), line(r))]
def stall(lens, he, k):
    n = 20 if he else 17; o = []; w = []
    for d in OLD, NEW:
        p = start(d, lens, he); p.photo(he=he); p.muteS = k; r = p.photo(he=he); p.muteS = 0; q = p.photo(he=he); w.append((p, r, q))
    (p0, a, a2), (p1, b, b2) = w; f = [x for x in faults(p1, b, n, he, own=False, gain=None) if 'crash' in x or 'busy' in x] + (['GCam waits longer than in 470'] if b['end'] > a['end'] + 1500 else []) + (['fewer frames than in 470'] if b['frames'] < a['frames'] else []) + faults(p1, b2, n, he)
    x = lambda r: '%s ready %d frames %d late %d without %d' % (line(r).split('done')[0], r['end'], r['frames'], r['late'], r['none'])
    return [(True, '       470 %s\n       471 %s' % (x(a), x(b))), res('lens %s %s, no 50 MP frame from number %d on; next photo fine' % (lens, MODE(he), k), f)]
def memory(lens, he, mb):
    p = start(NEW, lens, he); p.mem = mb; p.photo(he=he); r = p.photo(he=he); return [res('lens %s %s, %d MB free: %d frames' % (lens, MODE(he), mb, r['frames']), faults(p, r, r['frames'], he), line(r))]
def longer(he, et):
    p = start(NEW, '3', he); pl = [(et * 1000000, 1600)] * (20 if he else 2); p.photo(he=he, plan=pl); r = p.photo(he=he, plan=pl); return [res('%s, %d ms frames' % (MODE(he), et), faults(p, r, 20 if he else 17, he), line(r))]
def manual(he, ms):
    """shutter dial of GCam (build 420)"""
    w = []; pl = [(ms * 1000000, 400)] * (6 if he and ms > 250 else 20 if he else 2)
    for d in OLD, NEW:
        p = start(d, '3', he, manual=ms); p.photo(he=he, plan=pl, hang=60000); r = p.photo(he=he, plan=pl, hang=60000, quiet=3500 + 4 * ms); w.append((p, r))
    (p0, a), (p1, b) = w; x = lambda r: '%s frames %d late %d without %d' % (line(r), r['frames'], r['late'], r['none'])
    f = faults(p1, b, 20 if he else 17, he) if ms < 500 else ['not as 470: ' + y for y in ('order', 'first', 'last', 'end', 'back', 'frames', 'late', 'none', 'toast') if a[y] != b[y]]        # half a second and more: nothing changes
    return [(True, '       470 %s\n       471 %s' % (x(a), x(b))), res('manual shutter %d ms, %s' % (ms, MODE(he)), f)]
def ringonly():
    """a photo without stills: GCam takes 15 of the 17 pictures, the other 2 go with the photo after the next one, in 470 too"""
    o = []; w = [start(d) for d in (OLD, NEW)]; [p.photo() for p in w]
    for st, n in (False, 15), (True, 17), (True, 17), (False, 15), (False, 15):
        a, b = [p.photo(plan=[(33000000, 400)] * 2, stills=st) for p in w]; o.append(res('photo %s' % ('with its stills' if st else 'from the ring buffer only'), faults(w[1], b, n, left=sum(x.f['open'] for x in w[0].simg)), line(b)))
    return o


def kick_af(s, st): st[0][2].f['keys']['CONTROL_AF_TRIGGER'] = Box('Integer', 1)
def custom(s, st): [x[2].f['keys'].update(CONTROL_CAPTURE_INTENT=Box('Integer', 0), CONTROL_AE_MODE=Box('Integer', 0), CONTROL_AF_TRIGGER=Box('Integer', 0), CONTROL_AE_PRECAPTURE_TRIGGER=Box('Integer', 0)) for x in st]
def flash(s, st): st[0][2].f['keys']['CONTROL_AE_MODE'] = Box('Integer', 3)
def twin(s, st, fmt=35):
    """GCam wants a second picture of every still: YUV (35) or the viewfinder's (34)"""
    for f, m, *_ in st:
        y = s.mk('pma', f=s.raw.f['f'], a=Obj('Lpmkstub;', a=fmt), b_pma=s.stub, c=1, d=40, e=s.stub, h=s.stub); q = s.mk('pmq', d=Obj('Lowsstub;', d=[]), c=0, g=1); w = s.mk('pmh', a=y, c=q, b=s.jset([])); f.f['b'].f['d'].append(w); s.j('pmh', 'k(Lpir;)V', w, f); s.more[id(_[0])] = [w]
def odd(what, lens, he):
    """requests and events that do not fit"""
    n = 20 if he else 17; k = 20 if he else 2; w = []; name = '%s, lens %s %s' % (what, lens, MODE(he)); f = []
    for d in OLD, NEW:
        p = start(d, lens, he); p.photo(he=he); a = {}; full, own, gain = n, True, 1.0
        if what == 'focus trigger in a still': a['extra'] = kick_af; own = False
        if what == 'flash': a['extra'] = flash; own = False
        if what == 'stills marked as custom': a['extra'] = custom
        if what == 'second picture (YUV) wanted': a['extra'] = twin; own = False
        if what == 'viewfinder picture wanted': a['extra'] = lambda s, st: twin(s, st, 34)
        if what in ('portrait mode', 'night mode', 'motion mode'): p.static['Lmod/what_now;->GetMode:I'] = {'p': 6, 'n': 10, 'm': 16}[what[0]]; own = False
        if what == 'opened by another app': p.static['Lmod/what_now;->GetMode:I'] = 7
        if what == 'camera refuses the stills': a['extra'] = lambda s, st: (kick_af(s, st), setattr(s, 'failnext', 1)); full = n - k
        if what == 'Bento ultra-short frame':
            c = p.call
            def call(m, *v, c=c, p=p):
                x = c(m, *v)
                if m.startswith('Lacquire;->zsl186(') and 'X96UREQ189' not in p.p: p.p['X96UREQ189'] = Obj(REQ, keys={'SENSOR_EXPOSURE_TIME': Box('Long', 2000000), 'SENSOR_SENSITIVITY': Box('Integer', 100)}, tag=None)
                return x
            p.call = call; own = False; gain = None
        r = p.photo(he=he, **a); w.append((p, r)); p.p.pop('X96UREQ189', None); p.__dict__.pop('call', None)
    (p0, a), (p1, b) = w; x = lambda r: '%s frames %d late %d without %d' % (line(r), r['frames'], r['late'], r['none'])
    opn = lambda p: sum(z.f['open'] for z in p.simg)
    if what == 'camera refuses the stills': f = [y for y in faults(p1, b, full, he, own=own, left=opn(p1)) if not y.startswith('frames')] + (['stills not given up at once'] if b['end'] > 6000 or b['none'] != k else []) + (['more pictures left than in 470'] if opn(p1) > opn(p0) else [])
    else: f = faults(p1, b, full, he, own=own, gain=gain, left=opn(p1) if what in ('portrait mode', 'night mode', 'motion mode') else 0)
    if what in ('portrait mode', 'night mode', 'motion mode'): f += ['not as 470: ' + y for y in ('order', 'frames') if a[y] != b[y]]; p1.static['Lmod/what_now;->GetMode:I'] = 1
    for z in 1, 2: q = p1.photo(he=he)
    f += ['later photo: ' + y for y in faults(p1, q, n, he)]
    return [(True, '       470 %s\n       471 %s' % (x(a), x(b))), res(name, f)]


def leave(lens, he, ms, how):
    """GCam gives the camera session up (lens change, app left) ms after the shutter; then the next lens"""
    n = 20 if he else 17; p = start(NEW, lens, he); p.photo(he=he); f = []; other = '4' if lens == '3' else '3'; box = []
    def go(s):
        s.advance(max(0, t0 + ms - s.t)); h = s.pmw.f['a']; box.append(h)
        if how == 'abort': s.j('pmw', 'c()V', s.pmw)
        s.j('pmw', 'close()V', s.pmw)
        for x in list(s.piv.f['c'].f['d']): pass
        s.j('piv', 'q()V', s.piv); s.j('pmg', 'close()V', s.pmg)                          # GCam closes its distributors: waiting frames end empty
    t0 = p.t; r = p.photo(he=he, extra=None, leave=(0, go), hang=1500, limit=1500, quiet=100); h = box[0]
    if p.crash: f.append('crash %s' % p.crash[:2])
    if h.cls == 'LX96Hold;' and (h.f['hold'] or h.f['held'].f['d'] or h.f['stills'].f['d']): f.append('old stand-in still holds something')
    p.reopen(other); p.ring = []; p.newsession(); p.simg = []; nl = len(p.lines); p.viewfinder(); p.advance(900)
    if p.pmw.f['a'].cls != 'LX96Hold;' or p.pmw.f['a'] is h: f.append('no new stand-in')
    for i in 1, 2: q = p.photo(he=he); f += ['photo %d after it: %s' % (i, y) for y in faults(p, q, n, he)]
    return [res('lens %s %s, session closed (%s) %d ms after the shutter, then lens %s' % (lens, MODE(he), how, ms, other), f, short(r['order']) + ' frames %d' % r['frames'])]


def twice(lens, he, ms):
    """shutter pressed again while the first photo is still running"""
    n = 20 if he else 17; o = []; w = []
    for d in OLD, NEW:
        p = start(d, lens, he); p.photo(he=he); box = []; t0 = p.t
        def go(s): s.advance(max(0, t0 + ms - s.t)); box.append(s.photo(he=he, quiet=10))
        r = p.photo(he=he, leave=(0, go), hang=6000); r2 = box[0]; p.photo(he=he); w.append((p, r, r2, p.photo(he=he)))
    (p0, a, a2, a3), (p1, b, b2, b3) = w; f = (['crash %s' % p1.crash[:2]] if p1.crash else []) + (['second photo: %d frames, 470 had %d' % (b2['frames'], a2['frames'])] if b2['frames'] < a2['frames'] else []) + ['fourth photo: ' + y for y in faults(p1, b3, n, he)]
    if b['late'] > a['late']: f.append('first photo: more stills missing than in 470')
    x = lambda r, r2: 'first photo frames %d late %d without %d | second photo %s frames %d' % (r['frames'], r['late'], r['none'], line(r2).split('viewfinder')[0], r2['frames'])
    return [(True, '       470 %s\n       471 %s' % (x(a, a2), x(b, b2))), res('lens %s %s, shutter again after %d ms' % (lens, MODE(he), ms), f)]


def off(lens, he, which):
    """the off files"""
    n = 20 if he else 17; o = []
    if which == 'order':
        p0, p1 = start(OLD, lens, he), start(NEW, lens, he, off=['x96_order471_off.txt', 'x96_fast471_off.txt'])
        for k in 1, 2, 3:
            a, b = p0.photo(he=he), p1.photo(he=he); f = ['%s: %s, 470 %s' % (x, b[x], a[x]) for x in ('order', 'first', 'last', 'end', 'back', 'frames', 'late', 'none', 'toast', 'calls') if a[x] != b[x]]
            strip = lambda r: [re.sub(r'(gen|identity|hash|id)=-?\d+|@\w+|0x[0-9a-f]{6,}', '', l).replace('X96_471', 'X96_470') for l in r['log']]; u, v = strip(a), strip(b)
            if len(u) != len(v) or [i for i in range(len(u)) if u[i] != v[i] and 'RESET' not in u[i]]: f.append('log differs: %s' % next(((x, y) for x, y in zip(u, v) if x != y), (len(u), len(v)))[0][:120])
            o.append(res('lens %s %s photo %d with x96_order471_off.txt: request by request as in 470' % (lens, MODE(he), k), f, short(b['order'])))
    elif which == 'native':
        p = start(NEW, lens, he, off=['x96_native471_off.txt']); p.photo(he=he); r = p.photo(he=he); o.append(res("lens %s %s with x96_native471_off.txt: GCam's own stills after the burst" % (lens, MODE(he)), faults(p, r, n, he, own=not he, order={'|' + 'S' * n + '|' + 'G' * (20 if he else 2) + 'PP'}), line(r)))
    else:
        p = start(NEW, lens, he, off=['x96_fast471_off.txt']); p.photo(he=he); r = p.photo(he=he); o.append(res('lens %s %s with x96_fast471_off.txt' % (lens, MODE(he)), faults(p, r, n, he), line(r) + ' start %d' % r['fired']))
    return o


def chance(lens, he, seed):
    """random phone: delays, lost frames, a slow or fast GCam, photos in a row"""
    r0 = random.Random(seed); n = 20 if he else 17; f = []; p = start(NEW, lens, he, seed=seed, latS=r0.randint(60, 260), latP=r0.randint(30, 150)); p.LEAD, p.DRAIN, p.BUILD = r0.randint(60, 200), r0.randint(20, 200), r0.randint(60, 400); o = []
    for k in range(4):
        p.dropS = set(r0.sample(range(1, n + 3), r0.choice([0, 0, 0, 1, 2, 4]))); p.mem = r0.choice([9000, 9000, 3000, 1500, 900]); prep = r0.choice([5, 45, 60, 120]); et = r0.choice([1, 10, 36, 60, 125, 300]) * 1000000
        pl = [(et // 3, 400)] + [(et, 800)] * 19 if he else [(et, 800)] * 2; r = p.photo(he=he, plan=pl, prep=prep, build=r0.choice([0.3, 1, 3]), view=r0.choice([None, 0, 1]))
        o.append(short(r['order'])); f += ['photo %d: %s' % (k + 1, y) for y in faults(p, r, n, he, own=True)]
    return [res('random phone %d, lens %s %s' % (seed, lens, MODE(he)), f, ' '.join(o))]


JOBS = [(plain, l, h) for l in '3459' for h in (0, 1)] + [(lost, l, h, w) for l, h in (('3', 0), ('3', 1), ('5', 0)) for n in [20 if h else 17] for w in ([1], [3], [9], [n], [n - 1, n], [1, 2, 3], [n, n + 1])] \
    + [(stall, l, h, k) for l, h in (('3', 0), ('3', 1), ('5', 1)) for k in (1, 2, 6, 12, 20 if h else 17)] + [(memory, *x) for x in (('3', 0, 1500), ('3', 1, 1500), ('3', 1, 800), ('4', 0, 800), ('3', 0, 400))] \
    + [(longer, h, e) for h in (0, 1) for e in (100, 250, 450)] + [(manual, h, e) for h in (0, 1) for e in (8, 100, 250, 500, 1000, 4000)] + [(ringonly,)] \
    + [(odd, w, l, h) for w in ('focus trigger in a still', 'flash', 'stills marked as custom', 'viewfinder picture wanted', 'second picture (YUV) wanted', 'camera refuses the stills', 'Bento ultra-short frame', 'portrait mode', 'night mode', 'motion mode', 'opened by another app') for l, h in (('3', 0), ('3', 1))] + [(leave, l, h, ms, w) for l, h in (('3', 0), ('4', 1)) for ms in (150, 600, 1100, 1500) for w in ('abort', 'close')] \
    + [(twice, l, h, ms) for l, h in (('3', 0), ('3', 1)) for ms in (300, 700, 1000, 1400)] + [(off, l, h, w) for w in ('order', 'native', 'fast') for l, h in (('3', 0), ('3', 1), ('4', 0), ('5', 1))] + [(chance, '3459'[i % 4], i // 4 % 2, i) for i in range(48)]
def run(j):
    try: return j[0].__name__, j[0](*j[1:])
    except BaseException as e: import traceback; return j[0].__name__, [(False, 'WRONG  %s%s: %s %s' % (j[0].__name__, j[1:], type(e).__name__, traceback.format_exc()[-600:]))]
if __name__ == '__main__':
    t0 = time.time(); bad = n = 0; last = ''; J = [j for j in JOBS if ONLY in j[0].__name__]
    with multiprocessing.get_context('fork').Pool(os.cpu_count()) as pool:
        for name, o in pool.imap(run, J):
            if name != last: print('--- ' + name); last = name
            for ok, x in o: print(x, flush=True); bad += not ok; n += 1
    print('\n%s, %d jobs in %d s' % ('ALL OK' if not bad else '%d WRONG' % bad, len(J), time.time() - t0)); sys.exit(bool(bad))
