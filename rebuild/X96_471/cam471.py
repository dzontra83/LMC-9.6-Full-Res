"""Model of the camera for the checks of X96_471: vivo's driver (one mode at a time, every change drains and rebuilds), GCam's session wrapper, its camera
callbacks, frames, picture and metadata distributors as their real code (smali of GCam, not in this repo), our classes5 as built. One clock, no real threads."""
import heapq, random, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; P467 = HERE.parent / 'X96_467'; sys.path.insert(0, str(P467)); sys.dont_write_bytecode = True
import types
_t = (P467 / 'smalivm.py').read_text(); _a = "                if op.startswith('goto'): pc = L[a[0]]; continue\n"; assert _t.count(_a) == 1       # GCam's code also has switches
_t = _t.replace(_a, _a + """                if op.endswith('-switch'):
                    x, k = D[a[1]], r[a[0]]; T = {s.lit(x[0].split()[1]) + i: y for i, y in enumerate(x[1:])} if x[0].startswith('.packed') else {s.lit(y.split(' -> ')[0]): y.split(' -> ')[1] for y in x[1:]}
                    pc = L[T[k]] if k in T else pc + 1; continue
""")
_a = "            t = p.read_text(); c = re.search("; assert _t.count(_a) == 1
_t = _t.replace(_a, "            t = re.sub(r'^ *\\.annotation .*?^ *\\.end annotation\\n', '', p.read_text(), flags=re.S | re.M); c = re.search(")
smalivm = types.ModuleType('smalivm'); sys.modules['smalivm'] = smalivm; exec(compile(_t, 'smalivm.py', 'exec'), smalivm.__dict__)
from smalivm import VM, Obj, Box, Arr, JThrow, Raise, jstr, split_proto
SRC = (P467 / 'verify467.py').read_text().split('\nbad = 0\n')[0]
SES, REQ, CB = 'Landroid/hardware/camera2/CameraCaptureSession;', 'Landroid/hardware/camera2/CaptureRequest;', 'Landroid/hardware/camera2/CameraCaptureSession$CaptureCallback;'
TCR, HND = 'Landroid/hardware/camera2/TotalCaptureResult;', 'Landroid/os/Handler;'
GCAM = 'pmw pmv pll plm phg pgj phx piv pir pmh pmc pmq pmp pmg pmd pme pol pom prt pmr phk pgi pjk pim pnb pnd pnq sce sby scd puq pnc pnx pmm pma pck pke pkm png pip pjo'.split()


def model(d):
    g = {'__file__': str(P467 / 'verify467.py'), '__name__': 'm'}; a, sys.argv = sys.argv, ['', d]
    try: exec(compile(SRC, 'verify467.py', 'exec'), g)
    finally: sys.argv = a
    return g['Phone']


class Cam:
    pass


def camera(d, gcam):
    """d: smali of our classes5; gcam: folders with GCam's smali"""
    Phone = model(d)

    class C(Phone):
        LEAD, DRAIN, BUILD = 120, 100, 170                 # ms: a request is taken this long before its exposure; last results in; session rebuilt
        def __init__(s, lens='3', he=0, plan=None, psz=None, native=True, seed=1, latS=110, latP=60, **k):
            s.impl_, s.rnd = {}, random.Random(seed); s.EP = 33.3
            super().__init__(lens=lens, he=he, **k); s.stub = Obj('Lstub;')
            for c in GCAM: s.load(c, gcam)
            for x in Path(d).glob('*.smali'): i = re.findall(r'^\.implements (\S+)', x.read_text(), re.M); s.impl_.update({'L%s;' % x.stem: i} if i else {})
            s.latS, s.latP = latS, latP; s.hq, s.rep, s.free, s.sig, s.last_end, s.busy, s.fno, s.dead, s.stalled = [], None, s.t, 'P', s.t, 0, 100, 0, 0; s.crash = []
            s.trace, s.ring, s.gimg, s.gclosed, s.dropS, s.nS, s.failnext, s.muteS = [], [], [], 0, set(), 0, 0, 0; s.boxes = {}; s.gen = 0; s.calls = []; s.live = []; s.simg = []; s.more = {}
            for k in [k for k in s.m if k.startswith('LX96Hold') and '<clinit>' in k]: s.call(k)
            s.static['Lpng;->e:Lprs;'] = Obj('Lpnfstub;'); s.static['Lpmc;->a:Lpci;'] = s.stub
            s.static['Lmod/what_now;->GetMode:I'] = 1; s.gh = Obj(HND, looper='gcamcb'); s.newsession()
        # ---- classes of GCam on demand, interfaces for instance-of
        def load(s, c, dirs):
            for x in dirs:
                p = Path(x) / (c + '.smali')
                if p.exists(): break
            else: raise SystemExit('missing ' + c)
            t = re.sub(r'^ *\.annotation .*?^ *\.end annotation\n', '', p.read_text(), flags=re.S | re.M); n = 'L%s;' % c
            if n in s.super: return
            for x in s.own.get(re.search(r'^\.super L(\S+);', t, re.M)[1], ()):                                      # a field of the same name in the parent class is another field
                t = re.sub(r'^(\.field (?!.*static)[^\n]*?) %s:' % x, r'\1 %s_%s:' % (x, c), t, flags=re.M)
            t = re.sub(r'(L(pnq|pma);->([ab]))(?=:)', lambda m: m[1] + '_' + m[2] if m[3] in s.own[{'pnq': 'pnd', 'pma': 'pmm'}[m[2]]] else m[1], t)
            s.super[n] = re.search(r'^\.super (\S+)', t, re.M)[1]; s.impl_[n] = re.findall(r'^\.implements (\S+)', t, re.M)
            for m in re.finditer(r'^\.field ([^\n]*?)(\S+):(\S+)(?: = (.*))?$', t, re.M):
                if 'static' in m[1]: s.static[n + '->' + m[2] + ':' + m[3]] = s.lit(m[4]) if m[4] else (0 if m[3] in 'IJZBSCFD' else None)
                else: s.fields.setdefault(n, {})[m[2]] = 0 if m[3] in 'IJZBSCFD' else None
            for m in re.finditer(r'^\.method ([^\n]*?)(\S+)(\([^\n]*)\n(.*?)^\.end method', t, re.S | re.M): s.m[n + '->' + m[2] + m[3]] = [m[1], m[3], m[4], None]
        def ifs(s, c):
            r, todo = set(), [c]
            while todo:
                x = todo.pop()
                if x in r: continue
                r.add(x); todo += s.impl_.get(x, []) + ([s.super[x]] if x in s.super else [])
            return r
        own = {'pnd': 'ab', 'pmm': 'b'}
        BASE = {'Lpmh;': 'Lpmo;', 'Lpmc;': 'Lpmo;'}
        def isa(s, x, t, cast):
            c = getattr(x, 'cls', None)
            if c in s.impl_ and t.startswith('L') and not t.startswith('Ljava/lang/O'): return t in s.ifs(c) or cast and t in ('Lprw;', 'Lprd;', 'Lpre;', 'Lprk;')
            if c == 'Lset;' and t in ('Ljava/util/Set;', 'Ljava/util/List;', 'Ljava/util/Collection;', 'Lryy;', 'Lryb;', 'Lrzd;', 'Ljava/util/Map;', 'Ljava/util/Queue;', 'Ljava/util/Deque;'): return True
            if c == 'Ljava/util/ArrayList;' and t in ('Ljava/util/List;', 'Ljava/util/Collection;'): return True
            return super().isa(x, t, cast)
        def mk(s, c, /, **f): o = s.new('L%s;' % c); o.f.update(f); return o
        def jset(s, l): return Obj('Lset;', d=list(l))
        def jmap(s, m): return Obj('Lset;', d=m)
        def j(s, c, sig, *a): return s.call('L%s;->%s' % (c, sig), *a)
        # ---- a new camera session with GCam's objects around it
        def newsession(s):
            s.gen += 1; s.ses = Obj(SES, id=s.gen, closed=0); s.p['X96S'] = s.ses; s.hq, s.rep = [], None
            s.pmw = s.mk('pmw', a=s.ses); s.raw = s.mk('pma', f=s.mk('pnx', a=s.lens, b=7), a=Obj('Lpmkstub;', a=32), b_pma=s.stub, c=1, d=40, e=s.stub, h=s.stub)
            s.pmg = s.mk('pmg', a=Obj('Lpsbstub;'), b=32, c=Obj('Lexec;'), e=s.stub, f=s.stub, j=s.stub, l=s.stub, m=s.stub, o=s.stub, p=s.mk('pmd', a=0, b=0), r='d', s=s.raw.f['f'], t=1, w=Box('Long', -1),
                         x=s.jmap({}), g=s.jset([]), h=s.mk('sce', g=s.jset([]), h=s.stub), q=1)
            s.pmg.f['n'], s.pmg.f['d'] = s.mk('pke', a=s.pmg, b=7), s.mk('pke', a=s.pmg, b=8); s.raw.f['a'].f['d'] = s.jset([s.pmg]); s.gimg = []
            s.piv = s.mk('piv', b=s.stub, c=s.jset([]), a=s.jset([]), d=Obj('Lsparse;', d={})); s.plm = s.mk('plm', a=s.stub, b=s.stub, d=s.jmap({}), f=s.mk('pkm', a=s.stub, d=s.jset([]))); s.tag = 0
            s.pgo = s.mk('pip', a=s.jset([s.raw]), c=s.jset([s.raw]), b=s.jset([])); s.sess_seen = []
        def pir(s):
            q = s.mk('pmq', d=Obj('Lowsstub;', d=[]), c=0, g=1); m = s.mk('pmh', a=s.raw, c=q, b=s.jset([])); w = s.mk('pmc', b=Obj('Lview;'), c=None)           # picture slot and the slot of the viewfinder's surface
            f = s.mk('pir', a=s.pgo, b=s.jset([m, w]), i=s.stub, d=s.jset([])); s.j('pmc', 'k(Lpir;)V', w, f); s.j('pmh', 'k(Lpir;)V', m, f); f.f['keep'] = s.j('pir', 'a(Z)Lpci;', f, 0); return f, m       # whoever waits for the frame holds it
        def request(s, kind, frames, /, **keys):
            """one request as GCam builds it: tag, listeners (frame distributor + metadata distributor), its callback"""
            t = Box('Long', s.tag); s.tag += 1; x = s.mk('phx', a=s.piv, b=s.jset([s.pgo]), c=s.stub, d=s.jset(frames), e=s.jset([s.raw]), i=Obj('Lhonstub;', still=kind == 'G'), k=s.stub, h=0)
            y = s.mk('pgj', a=s.jset([s.mk('puq'), x, s.piv]), b=s.stub, c='CaptureRequestListeners', d=s.jmap({})); l = s.mk('phg', b=y) if kind == 'G' else y
            return Obj(REQ, keys=dict(keys, CONTROL_CAPTURE_INTENT=Box('Integer', 2 if kind == 'G' else 1)), tag=t, kind=kind), t, l
        def pll(s, r): p = s.mk('pll', c=s.plm, a=s.jmap({t: l for _, t, l in r}), b=s.jmap({})); return p
        def viewfinder(s, force=False):
            r, t, l = s.request('P', []); s.j('pmw', 'h(Lprj;Lpll;Landroid/os/Handler;)I', s.pmw, s.mk('pnb', a=r), s.pll([(r, t, l)]), s.gh)
        # ---- driver
        def submit(s, reqs, cb, h, rep=False):
            it = [(q, cb, h) for q in reqs]
            if rep: s.rep = it[0]
            else: s.hq += it
            s.calls.append((round(s.t), 'repeat' if rep else 'burst %d' % len(it) if len(it) > 1 else 'one', s.kind(it[0][0]))); s.kick()
        def kind(s, q): return q.f.get('kind') or ('D' if q.f.get('dec') else 'S')
        def kick(s):
            if not s.busy and (s.hq or s.rep) and not s.dead: s.busy = 1; s.at(max(0, s.free - s.LEAD - s.t), s.take)
        def take(s):
            s.busy = 0
            if s.stalled: return
            if not s.hq and not s.rep: return
            q, cb, h = s.hq.pop(0) if s.hq else s.rep; k = s.kind(q); sig = 'P' if k in 'PG' else k
            e = s.EP if k == 'P' else 60 if k == 'D' else s.keyms(q); start = max(s.free, s.t + 25)
            if sig != s.sig: start = max(s.t + 25, s.last_end + s.DRAIN) + s.BUILD; s.sig = sig; s.trace.append((round(start), '|'))
            s.free = start + max(e, 33.3); s.last_end = start + e; s.fno += 1; n = s.fno; s.trace.append((round(start), k)); ses = s.ses
            if k == 'D': s.kick(); return
            ts = int(start * 1e6); lat = s.latS if k == 'S' else s.latP
            if k == 'S':
                s.nS += 1; lost = s.nS in s.dropS; mute = s.muteS and s.nS > s.muteS - 1; tcr = s.tcr(ts, n, int(e * 1e6), s.iso(q), 'S'); s.live.append((ts, q))
                def res():
                    if s.gone(ses) or mute: return
                    if lost: s.call('LX96C;->onCaptureBufferLost(%s%sLandroid/view/Surface;J)V' % (SES, REQ), cb, ses, q, None, n); s.call('LX96C;->onCaptureFailed(%s%sLandroid/hardware/camera2/CaptureFailure;)V' % (SES, REQ), cb, ses, q, Obj('Lcfail;', n=n)); return
                    s.call('LX96C;->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, ses, q, tcr)
                def im():
                    if s.gone(ses) or lost or mute: return
                    s.simg.append(Obj('Landroid/media/Image;', ts=ts, open=1)); s.reader.append(s.simg[-1]); s.arrived.append(s.t); s.call('Lacquire;->onImageAvailable(Landroid/media/ImageReader;)V', s.listener, s.p['X96R'])
            else:
                tcr = s.tcr(ts, n, int(e * 1e6), s.iso(q) if k == 'G' else s.vfiso, k)
                s.at(start + 5 - s.t, lambda: s.gone(ses) or s.onh(h, lambda: s.call('Lpmv;->onCaptureStarted(%s%sJJ)V' % (SES, REQ), cb, ses, q, ts, n)))
                def res(): s.gone(ses) or s.onh(h, lambda: s.call('Lpmv;->onCaptureCompleted(%s%s%s)V' % (SES, REQ, TCR), cb, ses, q, tcr))
                def im():
                    if s.gone(ses): return
                    s.gimg.append(s.image12(ts)); s.pump()
                    for w in s.more.pop(id(q), []): s.at(5, lambda w=w: s.j('pmh', 'i(Lphk;)V', w, s.mk('phk', a=s.raw.f['f'], b=s.image12(ts))))          # another picture of the same frame
            d = start + e + lat - s.t; a, b = (d, d + s.rnd.uniform(0, 6)); 
            if s.rnd.random() < .4: a, b = b, a
            s.at(a, res); s.at(b, im); s.kick()
        def gone(s, ses): return ses is not s.ses or s.dead
        def keyms(s, q): return q.f['keys'].get('SENSOR_EXPOSURE_TIME', Box('Long', int(s.E * 1e6))).v / 1e6
        def iso(s, q): return q.f['keys'].get('SENSOR_SENSITIVITY', Box('Integer', 100)).v
        vfiso = 1609
        def tcr(s, ts, n, et, iso, k): return Obj(TCR, ts=ts, n=n, et=et, iso=iso, kind=k)
        def image12(s, ts): return Obj('Lprwstub;', ts=ts, w=4080, open=1)
        def onh(s, h, f): l, s.looper = s.looper, h.f['looper'] if h else 'x'; f(); s.looper = l
        def pump(s): s.at(s.rnd.uniform(.1, 3), lambda: s.call('Lpke;->run()V', s.pmg.f['n']))
        def session(s, name, o, v):
            """the platform's session"""
            if name == 'getDevice': return Obj('Landroid/hardware/camera2/CameraDevice;')
            if o.f['closed']: raise JThrow('Ljava/lang/IllegalStateException;', 'session closed')
            if s.failnext and name in ('captureBurst', 'capture') and s.kind(v[1].f['d'][0] if name == 'captureBurst' else v[1]) != 'S': s.failnext -= 1; raise JThrow('Landroid/hardware/camera2/CameraAccessException;', 'no')
            if name == 'captureBurst': s.submit(list(v[1].f['d']), v[2], v[3]); return 1
            if name == 'capture': s.submit([v[1]], v[2], v[3]); return 1
            if name == 'setRepeatingRequest': s.submit([v[1]], v[2], v[3], True); return 1
            if name == 'stopRepeating': s.rep = None; s.calls.append((round(s.t), 'stop', '')); return
            if name == 'abortCaptures': s.hq, s.rep = [], None; s.calls.append((round(s.t), 'abort', '')); return
            if name == 'close': o.f['closed'] = 1; return
            raise NotImplementedError('session ' + name)
        # ---- Android, Java and the parts of GCam that are only stubs here
        def invoke(s, kind, cls, sig, name, params, ret, v):
            o = v[0] if v and kind != 'static' else None
            if isinstance(o, Obj) and o.cls == SES and kind != 'direct': return s.session(name, o, v)
            if isinstance(o, Obj) and o.cls in ('Lstub;', 'Lowsstub;', 'Lexec;', 'Lhonstub;', 'Lpsbstub;', 'Lprwstub;', 'Lsparse;', 'Lppustub;', 'Lpnfstub;') and kind != 'direct': return s.stubcall(o, name, sig, v)
            if kind == 'static' and cls in ('Lqrg;', 'Lrrf;', 'La;'):
                if name in ('B', 'x', 'm', 'y', 'au') and v and v[0] == 0: raise JThrow('Ljava/lang/IllegalStateException;', cls + name + repr(v[1:]))
                if name in ('C', 'D', 'E') and v[0] == 0: raise JThrow('Ljava/lang/IllegalStateException;', jstr(v[1]))
                return None if ret == 'V' else '' if ret == 'Ljava/lang/String;' else 0 if ret in 'IZJ' else Obj('Lstub;')
            if name == '<init>' and cls in ('Lpuq;', 'Lows;', 'Lryw;', 'Lscd;') and not (cls + '->' + sig in s.m and cls == 'Lscd;'): return o.f.update(d=[]) if cls in ('Lryw;', 'Lows;') else None
            if isinstance(o, Obj) and o.cls in ('Lryw;', 'Lows;'):
                if name in ('d', 'h'): o.f['d'].append(v[1]); return o
                if name == 'j': o.f['d'] += v[1].f['d']; return o
                if name == 'g': return s.jset(o.f['d'])
                return
            if cls in ('Lryy;', 'Lryb;', 'Lryh;') and kind == 'static':
                if name == 'E' or name == 'j': return s.jset(v[0].f['d']) if isinstance(v[0], Obj) else s.jset([])
                if name == 'l': return s.jset([v[0]])
            if isinstance(o, Obj) and o.cls == 'Lset;' and name in ('em', 'iterator', 'listIterator'): return Obj('Ljava/util/Iterator;', it=list(o.f['d']), src=o)
            if name in ('hasNext', 'next') and o is not None and 'it' in o.f:
                if name == 'hasNext': return int(bool(o.f['it']))
                o.f['lastx'] = o.f['it'].pop(0); return o.f['lastx']
            if name == 'remove' and isinstance(o, Obj) and o.cls == 'Ljava/util/Iterator;' and 'src' in o.f: s.wipe(o.f['src'].f['d'], o.f['lastx']); return
            return super().invoke(kind, cls, sig, name, params, ret, v)
        @staticmethod
        def wipe(l, x):
            for i, y in enumerate(l):
                if y is x: del l[i]; return 1
            return 0
        def stubcall(s, o, name, sig, v):
            if o.cls == 'Lpnfstub;': v[1].f['open'] = 0; return
            if o.cls == 'Lexec;': s.at(s.rnd.uniform(.1, 2.5), lambda: s.invoke('interface', 'Ljava/lang/Runnable;', 'run()V', 'run', [], 'V', [v[1]])); return
            if o.cls == 'Lpsbstub;': return (s.gimg.pop(0) if s.gimg else None) if name == 'g' else 0
            if o.cls == 'Lprwstub;':
                if name == 'close': o.f['open'] = 0; return
                return {'d': o.f['ts'], 'c': o.f['w'], 'b': 3064, 'a': 32}.get(name)
            if o.cls == 'Lowsstub;':
                if name == 'd':
                    if o.f['d'] is None: s.invoke('interface', 'Lpci;', 'close()V', 'close', [], 'V', [v[1]])
                    else: o.f['d'].append(v[1])
                if name == 'close' and o.f['d'] is not None:
                    l, o.f['d'] = o.f['d'], None
                    for x in l: s.invoke('interface', 'Lpci;', 'close()V', 'close', [], 'V', [x])
                if name == 'b': return int(o.f['d'] is None)
                return
            if o.cls == 'Lhonstub;':
                if name == 'd': return Obj('Lstub;')
                if name == 'g': return v[2]                                    # a still: its own frame
                if name == 'f':
                    f, m = s.pir(); s.ring.append((f, m))
                    for x in s.ring[:-25]: s.invoke('interface', 'Lpci;', 'close()V', 'close', [], 'V', [x[0].f['keep']])
                    s.ring[:] = s.ring[-25:]; return s.jset([f])       # viewfinder: a new frame for the ring buffer
            if o.cls == 'Lsparse;':
                d = o.f['d']; ks = sorted(d)
                if name == 'put': d[v[1]] = v[2]; return
                if name == 'get': return d.get(v[1])
                if name == 'size': return len(d)
                if name == 'keyAt': return ks[v[1]]
                if name == 'valueAt': return d[ks[v[1]]]
                if name == 'remove': d.pop(v[1], None); return
            if name == 'R' and len(v) > 2: return
            r = split_proto('(' + sig.partition('(')[2])[1]
            return None if r == 'V' else '' if r == 'Ljava/lang/String;' else 0 if r in 'IJZBSCFD' else o if r == 'Lpcu;' else Obj('Lstub;')
        def sget(s, ref): return s.jset([]) if ref in ('Lsbh;->a:Lryb;', 'Lsbn;->a:Lsbn;') else ref.split('->')[1].split(':')[0] if ref.endswith(':Ljava/lang/String;') else super().sget(ref)
        def igetx(s, o, ref):
            t = ref.split(':')[1]
            if o.cls in ('Lstub;', 'Lpmkstub;', 'Lhonstub;'): return 0 if t in 'IJZBSCFD' else s.jset([]) if t in ('Ljava/util/Set;', 'Ljava/util/List;') else Obj('Lstub;')
            return super().igetx(o, ref)
        def api(s, cls, name, params, ret, v, sig):
            if cls.startswith('Lj$/'): cls = 'Ljava/' + cls[4:]                       # GCam's own copy of java.util
            o = v[0] if v else None; k = cls.strip('L;').split('/')[-1] + '.' + name
            if isinstance(o, Obj) and o.cls == 'Lset;' and isinstance(o.f['d'], list):
                d = o.f['d']; own = lambda x: any(x is y or (isinstance(x, (str, Box)) and x == y) for y in d)
                f = {'contains': lambda: int(own(v[1])), 'toArray': lambda: s.arr('Ljava/lang/Object;', d), 'addAll': lambda: (d.extend(v[1].f['d']), 1)[1], 'addLast': lambda: d.append(v[1]), 'remove': lambda: s.wipe(d, v[1]) if params and params[0] == 'Ljava/lang/Object;' else d.pop(v[1] if len(v) > 1 else 0)}.get(name)
                if f: return f()
            if isinstance(o, Obj) and isinstance(o.f.get('d'), dict) and name in ('keySet', 'values'): return s.jset(list(o.f['d'] if name == 'keySet' else o.f['d'].values()))
            if name == 'add' and isinstance(o, Obj) and o.cls == 'Ljava/util/HashSet;' and any(x is v[1] or isinstance(x, (str, Box)) and x == v[1] for x in o.f['d']): return 0
            if name in ('toArray',) and isinstance(o, Obj) and isinstance(o.f.get('d'), list): return s.arr('Ljava/lang/Object;', o.f['d'])
            if name == 'addAll' and isinstance(o, Obj): o.f['d'].extend(v[1].f['d']); return 1
            if name == 'remove' and isinstance(o, Obj) and isinstance(o.f.get('d'), list) and params == ['I']: return o.f['d'].pop(v[1])
            if name == '<init>' and cls in ('Ljava/util/HashMap;', 'Ljava/util/HashSet;', 'Ljava/util/ArrayList;', 'Ljava/util/ArrayDeque;'): o.f['d'] = {} if 'Map' in cls else list(v[1].f['d']) if len(v) > 1 and isinstance(v[1], Obj) else []; return
            if cls == 'Ljava/lang/StringBuilder;' and name == '<init>': o.f['d'] = v[1] if len(v) > 1 and isinstance(v[1], str) else ''; return
            return super().api(cls, name, params, ret, v, sig)
        def android(s, c, name, params, ret, v, sig):
            k = c.split('/')[-1] + '.' + name; o = v[0] if v else None
            if k in ('Handler.post', 'Handler.postDelayed'):
                if o.f.get('looper') == 'main' and k == 'Handler.post': return super().android(c, name, params, ret, v, sig)
                s.later(o, v[1], v[2] if len(v) > 2 else 0); return 1
            if k in ('Looper.getMainLooper',): return s.looper_obj('main')
            if k == 'Thread.currentThread': return s.looper_obj('thread ' + s.looper)
            if k == 'System.identityHashCode': return id(o) & 0x7fffffff
            if k == 'CaptureRequest.getTag': return o.f.get('tag')
            if k == 'CaptureRequest.get': return o.f['keys'].get(jstr(v[1]))
            if k in ('CaptureResult.getFrameNumber', 'TotalCaptureResult.getFrameNumber'): return o.f['n']
            if k.endswith('.getSequenceId'): return 1
            if k == 'CaptureFailure.getReason': return 0
            if k == 'CaptureFailure.getFrameNumber': return o.f['n']
            if k in ('CaptureResult.get', 'TotalCaptureResult.get'):
                n = v[1].f['msg']; x = o.f
                if n == 'SENSOR_DYNAMIC_BLACK_LEVEL': b = Arr('F', 4); b.a = ['black of ' + x['kind']] * 4; return b
                return Box('Long', x['ts']) if n == 'SENSOR_TIMESTAMP' else Box('Long', x['et']) if n == 'SENSOR_EXPOSURE_TIME' else Box('Integer', x['iso']) if n == 'SENSOR_SENSITIVITY' else (n + ' of ' + x['kind']) if n in ('COLOR_CORRECTION_GAINS', 'COLOR_CORRECTION_TRANSFORM', 'STATISTICS_LENS_SHADING_CORRECTION_MAP', 'SENSOR_NOISE_PROFILE', 'CONTROL_AF_STATE', 'STATISTICS_FACES', 'LENS_FOCUS_DISTANCE') else None
            if k == 'Field.set': v[1].f[o.f['n']] = v[2]; return
            if k == 'Field.get' and isinstance(v[1], Obj) and o.f.get('c', '').startswith('Lp'): return v[1].f[o.f['n']]
            if k == 'Class.getName': return o.name.strip('L;')
            if c == 'android/media/Image' and name in ('getFormat',): return 32
            if k == 'TimeUnit.toMillis': return v[1] // 1000000
            if k == 'AtomicLong.get': return o.v
            if k == 'AtomicLong.set': return
            if k == 'AtomicBoolean.<init>': o.f['v'] = v[1]; return
            if k == 'AtomicBoolean.getAndSet': x, o.f['v'] = o.f['v'], v[1]; return x
            if k in ('Math.abs',): return abs(v[0])
            if k in ('Math.log10', 'Math.pow', 'Math.exp', 'Math.log', 'Math.sqrt'): import math; x = [smalivm.b2d(y) for y in v]; return smalivm.d2b({'Math.log10': lambda: math.log10(x[0]) if x[0] > 0 else -math.inf, 'Math.pow': lambda: math.pow(*x), 'Math.exp': lambda: math.exp(x[0]), 'Math.log': lambda: math.log(x[0]), 'Math.sqrt': lambda: math.sqrt(x[0])}[k]())
            if k in ('Math.max', 'Math.min'): return (max if k == 'Math.max' else min)(v[0], v[1])
            if k in ('Long.compare', 'Integer.compare'): return (v[0] > v[1]) - (v[0] < v[1])
            if k == 'Objects.toString': return jstr(o)
            if k == 'Arrays.toString': return str(v[0].a)
            if k == 'Arrays.copyOf': x = Arr('F', v[1]); x.a[:len(v[0].a)] = v[0].a[:v[1]]; return x
            if k in ('Collections.emptyMap', 'Stream.collect'): return Obj('Ljava/util/HashMap;', d={})                # no physical camera results
            if k == 'ConcurrentSkipListSet.first': return min(o.f['d'], key=lambda x: x.v)
            if k == 'pic.j': s.crash.append((round(s.t), v[0].cls, v[0].f)); return            # GCam throws it on the main thread: the app is gone
            if k == 'Map$-E.getOrDefault': return v[2]
            return super().android(c, name, params, ret, v, sig)
        def later(s, h, r, ms):
            def f():
                l, s.looper = s.looper, h.f['looper']; s.invoke('interface', 'Ljava/lang/Runnable;', 'run()V', 'run', [], 'V', [r]); s.looper = l
            s.at(ms + s.rnd.uniform(.05, .6), f)
        def reflect(s, c, n, o, a):
            if n == 'postDelayed' and isinstance(o, Obj) and o.cls == HND: s.later(o, a[0], a[1].v); return Box('Boolean', 1)
            if n == 'abortCaptures': return s.session('abortCaptures', o, [o])
            return super().reflect(c, n, o, a)
    return C


KEY = 'Landroid/hardware/camera2/CaptureResult$Key;'
def phone(d, gcam):
    """the phone with GCam's side of a photo"""
    C = camera(d, gcam)

    class P(C):
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if kind == 'static' and cls == 'Lpuq;' and name == 'bq': return s.lst([x.f['a'] for x in v[0].f['d']])
            if kind == 'static' and cls == 'Lpuq;' and name == 'bp': return v[0].f['a']
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def android(s, c, name, params, ret, v, sig):
            if c == 'java/lang/Class' and name == 'newInstance': return s.new(v[0].name)
            return super().android(c, name, params, ret, v, sig)
        def rkey(s, k): return s.sget('Landroid/hardware/camera2/CaptureResult;->%s:%s' % (k, KEY))
        def rd(s, pro, k): return s.invoke('interface', 'Lpro;', 'a(%s)Ljava/lang/Object;' % KEY, 'a', [KEY], 'Ljava/lang/Object;', [pro, s.rkey(k)])
        def shut(s, o): s.invoke('interface', 'Lpci;', 'close()V', 'close', [], 'V', [o])
        def done(s, f): return s.j('pir', 'l()Z', f)
        def plan(s, l, vf):
            s.p.update({'X96PSZ': Box('Long', len(l)), 'X96PT': Box('Long', int(s.t)), 'X96PET': Box('Long', l[0][0]), 'X96PISO': Box('Integer', l[0][1]), 'X96VET': Box('Long', vf[0]), 'X96VISO': Box('Integer', vf[1])})
            o = [x for x in l if x != l[0]]; s.p.pop('X96P2', None)
            if o: s.p['X96P2'] = Obj('Landroid/util/Pair;', first=Box('Long', o[0][0]), second=Box('Integer', o[0][1]))
        def photo(s, he=0, plan=None, vf=(29999993, 997), zsl=15, prep=45, limit=2000, leave=None, extra=None, hang=20000, stills=True, quiet=3500, build=1, view=None):
            """one photo as GCam takes it; returns what the camera did and what GCam got"""
            s.he_, s.looper = he, 'gcam'; t0 = s.t; tr = len(s.trace); nl, nt, nc = len(s.lines), len(s.toasts), len(s.calls); s.nS = 0; s.arrived = []; s.live = []
            plan = plan or ([(15982296, 492)] + [(46975516, 392)] * 19 if he else [(36283348, 362)] * 2)
            s.call('Lacquire;->boundary150()V'); s.plan(plan, vf); st = []
            zs = [] if he else [x for x in s.ring if s.done(x[0]) and x[1].f['e']][-zsl:]
            fired = 0
            for i, (et, iso) in enumerate(plan if stills else []):
                f, m = s.pir(); q, t, l = s.request('G', [f], SENSOR_EXPOSURE_TIME=Box('Long', et), SENSOR_SENSITIVITY=Box('Integer', iso)); st.append((f, m, q, t, l))
                s.call('Lacquire;->fi(Ljava/lang/Object;Ljava/lang/Object;)V', Obj('Landroid/hardware/camera2/CameraDevice;'), Obj('Lreq;', b=Obj('Landroid/hardware/camera2/CaptureRequest$Builder;', keys={'CONTROL_CAPTURE_INTENT': Box('Integer', 2), 'CONTROL_AE_MODE': Box('Integer', 1)}, tg=[])))
                if i == 0: fired = s.t - t0
                s.advance(build)
            if extra: extra(s, st)
            if st:
                l, c = [s.mk('pnb', a=x[2]) for x in st], s.pll([(x[2], x[3], x[4]) for x in st])
                try: s.j('pmw', 'g(Ljava/util/List;Lpll;Landroid/os/Handler;)I', s.pmw, s.lst(l), c, s.gh)
                except (JThrow, Raise): [s.j('pll', 'b(Lprj;Lpna;)V', c, x, None) for x in l]            # (plm.m -> plm.p: every still is reported as failed)
            if he if view is None else view: s.viewfinder()                          # HDR+ Enhanced sends the viewfinder request again after its stills (pin.f), the normal mode does not
            got, late, none = [], 0, 0
            def give(pro, prw, i):
                nonlocal none
                if not prw: none += 1; return
                x = s.call("Lacquire;->next150(Lprw;)Lpng;", prw) or None; w = s.stub if x is None else x
                if x is None: none += 1; s.shut(prw); return
                s.shut(prw); s.advance(prep)
                p2 = s.call('Lacquire;->face469(Lpro;)Lpro;', s.call('Lacquire;->wrap153(Lpro;Lprw;)Lpro;', pro, x)); s.shut(x)
                g = s.call('Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.new('Lacquire;'), p2, s.arr('F', [smalivm.f2b(8.0), smalivm.f2b(1.0)]))
                got.append((p2, x.f['g'].f['ts'], prw, smalivm.b2f(g.a[0]) / 8))
            for f, m in zs: give(s.j('pir', 'd()Lpro;', f), s.j('pir', 'e(Lphh;)Lprw;', f, s.raw), -1)
            for i, (f, m, q, t, l) in enumerate(st):
                w = s.t
                if leave is not None and i == leave[0]: leave[1](s)
                while not s.done(f) and s.t - w < (hang if he else limit): s.advance(2)
                if not s.done(f): late += 1; s.j('pir', 'g()V', f); continue
                pro = s.j('pir', 'd()Lpro;', f)
                if not pro: none += 1; continue
                give(pro, s.j('pir', 'e(Lphh;)Lprw;', f, s.raw), i)
            end = s.t - t0; s.advance(quiet); T = s.trace[tr:]; S = [t for t, k in T if k == 'S']
            back = [t for t, k in T if k == 'P' and S and t > S[-1]]; o = ''.join(k for _, k in T); last = max((i for i, k in enumerate(o) if k in 'SG'), default=0)
            o = o[:last + 3].lstrip('P')
            return dict(order=o, first=S[0] - t0 if S else None, last=S[-1] - t0 if S else None, back=back[0] - t0 if back else None, end=round(end), frames=len(got), late=late, none=none, got=got, fired=round(fired), n=len(S),
                        toast=[round(t - t0) for t, x in s.toasts[nt:]], log=s.lines[nl:], calls=s.calls[nc:], open=sum(x.f['open'] for x in s.gimg))
    return P


def short(o):
    return re.sub(r'(.)\1{2,}', lambda m: '%s%d ' % (m[1], len(m[0])), o)
