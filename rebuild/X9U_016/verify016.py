"""Host check for X9U_016: whole photos through the built classes5 on the phone model of X96_472, once as the vivo X300 Ultra with X96_499 and once as the OPPO Find X9 Ultra with X9U_016.
The OPPO's camera here: numbers 2 to 5, it throws on every vivo key, a frame is only 50 MP when both mode keys are on the request and right for the lens, 32 pictures at most out of the reader.
python3 verify016.py SMALI5_499 SMALI5_016 GCAM_SMALI...      (java Asm d classes5.dex DIR; GCAM_SMALI = classes, classes2 ... as smali)"""
import sys
from pathlib import Path
P472 = Path(__file__).resolve().parent.parent / 'X96_472'; sys.path.insert(0, str(P472)); sys.dont_write_bytecode = True
from cam472 import *
import smalivm
_lit = smalivm.VM.lit
def lit(x):
    try: return _lit(x)
    except ValueError: return smalivm.d2b(float(x.split('#')[0].strip().rstrip('f')))
smalivm.VM.lit = staticmethod(lit)
_compile = smalivm.VM.compile
def compile_(s, k):
    """smali may call a parameter by its v number (v19 = p0)"""
    c = _compile(s, k)
    for _, r, _ in c[0]:
        for i, x in enumerate(r):
            if isinstance(x, str) and x[:1] == 'v' and x[1:].isdigit(): r[i] = int(x[1:])
    return c
smalivm.VM.compile = compile_
REAL = {'3': '2', '4': '3', '5': '4', '9': '5'}; MODES = {'2': 13, '3': 5, '4': 8, '5': 25}; SR = {'2': 5, '3': 0, '4': 8, '5': 0}
A, B = 'com.oplus.engineercamera.agingtest.mode.select', 'com.qti.sensorbps.mode_index'


def vivo(d, gcam):
    P = phone(d, gcam)

    class V(P):
        """what both phones need on top of the model: natives and classes that came after 472"""
        def __init__(s, *a, **k):
            s.faults = []; super().__init__(*a, **k)
            for c in [c for c in s.m if c.startswith('LX96') and '<clinit>' in c]:
                try: s.call(c)
                except NotImplementedError: pass                            # tables the photo path does not read
            s.viewfinder(); s.advance(900)                                  # GCam's requests go through our stand-in from the first one on
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Cfa187;': return -99 if name == 'd' else 0
            if cls == 'Lacquire;' and name in ('gpu235', 'sq217', 'dg', 'tg', 'sh219', 'sqlog217', 'startGyro205') or cls in ('LX96Timer475;', 'LX96Glow497;'): return None if ret == 'V' else 0
            if cls == 'LX96Lut492;' or cls == 'LX96View498;': return None if ret == 'V' else 0
            if cls == 'Lmod/Fix/Pref;' and name == 'MenuValue': x = str(s.pref.get(v[0], -1)); return int(x) if x.lstrip('-').isdigit() else -1
            if cls.startswith('Ljava/util/') and name == 'add' and list(params) == ['I', 'Ljava/lang/Object;']: v[0].f['d'].insert(v[1], v[2]); return
            if cls.startswith('Ljava/util/') and name == 'set' and list(params) == ['I', 'Ljava/lang/Object;']: d = v[0].f['d']; x, d[v[1]] = d[v[1]], v[2]; return x
            if cls == 'Ljava/util/ArrayList;' and name == 'contains': return int(any(x is v[1] for x in v[0].f['d']))
            if cls == 'Ljava/lang/Float;' and name in ('intBitsToFloat', 'floatToRawIntBits', 'floatToIntBits'): return v[0]
            if name in ('append', 'valueOf') and v and getattr(v[-1], 'cls', '') == 'Ljava/lang/StringBuilder;':
                if name == 'valueOf': return v[0].f['d']
                v[0].f['d'] += v[1].f['d']; return v[0]
            if cls == 'Ljava/lang/String;' and name == 'format': return v[-2] if isinstance(v[-2], str) else str(v)
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def isa(s, x, t, cast): return True if t == 'Ljava/util/Map;' and 'Map;' in getattr(x, 'cls', '') or t == 'Ljava/util/Map;' and getattr(x, 'cls', '') == 'Ljava/util/Properties;' else super().isa(x, t, cast)
        def android(s, c, name, params, ret, v, sig):
            if c == 'java/io/FileReader' and name == '<init>' and isinstance(v[1], Obj): o = v[0]; o.f['n'] = str(v[1].f.get('n')); return
            if c == 'android/hardware/camera2/CaptureRequest$Builder' and name == 'set': s.asked(jstr(v[1]), v[2])
            return super().android(c, name, params, ret, v, sig)
        def asked(s, k, x): pass
    return V


def oppo(d, gcam):
    V = vivo(d, gcam)

    class O(V):
        def __init__(s, lens='3', **k): s.real = REAL[lens]; super().__init__(lens=lens, key40=False, **k)
        def newsession(s):
            super().newsession(); s.call('LX96Phone;->put(Ljava/util/Map;Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;', s.props, 'X96CAM', s.real)
            s.p['X96ID'] = s.call('LX96Phone;->role(Ljava/lang/String;)Ljava/lang/String;', s.real); s.p['X96_388_device'] = s.real
        def asked(s, k, x):
            if 'vivo' in k: s.faults.append('vivo key ' + k); raise JThrow('Ljava/lang/IllegalArgumentException;', k)
        moves = ()                                                          # 50 MP frames of a photo taken with the lens on its way (1 = the first)
        def tcr(s, *a): o = super().tcr(*a); o.f['nS'] = s.nS; return o
        def android(s, c, name, params, ret, v, sig):
            if c == 'android/hardware/camera2/CameraDevice' and name == 'getId': return s.real
            if c in ('android/hardware/camera2/CaptureResult', 'android/hardware/camera2/TotalCaptureResult') and name == 'get' and v[0].f['kind'] == 'S':
                k = v[1].f['msg']; w = v[0].f['nS'] in s.moves
                if k == 'LENS_STATE': return Box('Integer', int(w))
                if k == 'LENS_FOCUS_DISTANCE': return Box('Float', smalivm.f2b(1.4 if w else 1.0))
            return super().android(c, name, params, ret, v, sig)
        def submit(s, reqs, cb, h, rep=False):
            for q in reqs:
                if s.kind(q) == 'S':
                    k = q.f['keys']; m = (SR if s.pref['quick_save'] == 1 else MODES)[s.real]; a, b = k.get(A), k.get(B)
                    if a is None or list(a.a) != [m] or b is None or b.v != m: s.faults.append('50 MP request with modes %s %s, wanted %d' % (a and a.a, b and b.v, m))
            super().submit(reqs, cb, h, rep)
    return O


def show(p, r, name, want=None):
    ets = {t: q for t, q in p.live}; e = sorted({(round(p.keyms(ets[t]), 1), p.iso(ets[t])) for _, t, *_ in r['got'] if t in ets}); bad = [x for x in r['log'] if ' EX ' in x or 'xception' in x or 'fail' in x.lower() and 'X96_166' not in x and not (p.dropS and 'CAPTURE_FAILED' in x)]
    f = list(p.faults) + ['library: ' + x for x in p.refusal] + ['crash %s' % (x,) for x in p.crash] + ['log: ' + x[:150] for x in bad]
    print('%-44s %-46s frames %2d late %d missing %d first %4s back %5s  %s  %s' % (name, short(r['order'])[:46], r['frames'], r['late'], r['none'], r['first'], r['back'], ' '.join('%gms/%d' % x for x in e[:4]), '; '.join(f) or 'ok')); return not f


def ask(name, got, want): ok = got == want; print('%-6s %s: %s%s' % ('ok' if ok else 'WRONG', name, got, '' if ok else ', wanted %s' % (want,))); return ok


def more(O, X):
    """what is new on this phone, one by one"""
    good = True; name = ('ER', 'SR', 'GR3', 'GR1')
    for lens in '3459':
        for m in 0, 1, 2:
            p = O(lens=lens); p.pref['quick_save'] = m; a = p.photo(he=1); good &= show(p, a, 'OPPO camera %s %s HDR+E' % (REAL[lens], name[m]))
    for lens in '35':
        p = O(lens=lens); p.moves = (1, 2, 6); a = p.photo(); good &= show(p, a, 'OPPO camera %s, 3 frames with the lens on its way' % REAL[lens]); good &= ask('asked for again', sum('lens on its way' in x for x in p.lines), 3)
        p.moves = range(1, 99); a = p.photo(); good &= show(p, a, 'OPPO camera %s, the lens never stands still' % REAL[lens]); good &= ask('asked for again', sum('lens on its way' in x for x in p.lines), 11)
    for lens in '34':
        p = O(lens=lens); p.photo(); p.dropS = {5}; a = p.photo(); good &= show(p, a, 'OPPO camera %s, frame 5 lost' % REAL[lens]); p.dropS = set(); a = p.photo(); good &= show(p, a, 'OPPO camera %s, the photo after it' % REAL[lens])
    for lens, et, iso, want in ('3', 333000000, 3000, (200.0, 4995)), ('3', 100000000, 9600, (100.0, 9600)), ('3', 500000000, 12800, (200.0, 12800)), ('9', 66000000, 6400, (66.0, 6400)):
        p = O(lens=lens); a = p.photo(he=1, plan=[(et, iso)] * 12, vf=(33000000, 6400)); e = {(round(p.keyms(q), 1), p.iso(q)) for t, q in p.live}; good &= show(p, a, 'OPPO camera %s, HDR+E plans %d ms ISO %d' % (REAL[lens], et // 10**6, iso)); good &= ask('frames', sorted(e), [want])
    return good


def small(O):
    """GCam's own small frames: the same picture as RAW16 and as RAW10 must give the same answers (X96Raw10)"""
    import random; W, H, RND = 1024, 960, random.Random(16); FR, PL, SB = 'Lsmallframe;', 'Lsmallplane;', 'Ljava/nio/ShortBuffer;'

    class S(O):
        def isa(s, x, t, cast):
            c = getattr(x, 'cls', '')
            if c == FR and t in ('Lprw;', 'Lprd;') or c == PL and t == 'Lprv;' or c == 'LX96Raw10;' and t in ('Lprw;', 'Lprd;', 'Lprv;'): return True
            return super().isa(x, t, cast)
        def sget(s, ref): return s.cls('D') if ref == 'Ljava/lang/Double;->TYPE:Ljava/lang/Class;' else super().sget(ref)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            o = v[0].f if v and isinstance(v[0], Obj) else {}; c = getattr(v[0], 'cls', '') if v else ''
            if c == FR and cls in ('Lprw;', 'Lprd;'): return {'a': o.get('fmt'), 'b': H, 'c': W, 'd': o.get('ts'), 'i': 0, 'e': None, 'j': None, 'g': s.lst([o.get('plane')]) if name == 'g' else None}[name]
            if c == PL and cls == 'Lprv;': return {'getBuffer': o['buf'], 'getPixelStride': o['px'], 'getRowStride': o['rs']}[name]
            if cls == 'LX96Raw10;' and name == 'lib': return 1
            if cls == 'LX96Raw10;' and name in ('unpack', 'quad') and params and params[0] == 'Ljava/nio/ByteBuffer;':
                s.calls.append((name, v[-3], v[-2], v[-1]))
                if name == 'unpack': v[1].f['px'][:] = v[0].f['px']           # native/raw10.c, tested on its own
                return 1
            if cls == 'LX96Cfa187;' and name == 'q': s.calls.append(('quad', v[1], v[2], v[3])); return 1
            if cls == 'Ljava/util/Collections;' and name == 'singletonList': return s.lst([v[0]])
            if cls == 'Ljava/util/HashSet;' and name == 'add' and any(x == v[1] for x in o['d']): return 0
            if name == 'allocateDirect': return Obj('Ljava/nio/ByteBuffer;', px=[0] * (v[0] // 2), n=v[0])
            if c == 'Ljava/nio/ByteBuffer;' and cls.startswith('Ljava/nio/'):
                if name in ('duplicate', 'order'): return v[0]
                if name in ('isDirect',): return 1
                if name in ('isReadOnly', 'position'): return 0
                if name in ('capacity', 'remaining', 'limit'): return o['n']
                if name == 'asShortBuffer': return Obj(SB, px=o['px'], at=0)
            if c == SB and cls.startswith('Ljava/nio/'):
                if name in ('capacity', 'limit', 'remaining'): return len(o['px'])
                if name == 'position': o['at'] = v[1]; return v[0]
                if name == 'get':
                    if len(v) == 2 and isinstance(v[1], int): return o['px'][v[1]]
                    a = v[1].a; i, n = (v[2], v[3]) if len(v) > 2 else (0, len(a)); a[i:i + n] = o['px'][o['at']:o['at'] + n]; o['at'] += n; return v[0]
            if cls == 'Ljava/lang/System;' and name == 'arraycopy': v[2].a[v[3]:v[3] + v[4]] = v[0].a[v[1]:v[1] + v[4]]; return
            if cls == 'Ljava/lang/reflect/Array;' and name == 'newInstance':
                k = v[0].name
                def many(n): a = Arr('[' * (len(n) - 1) + k, n[0]); a.a = [many(n[1:]) for _ in range(n[0])] if len(n) > 1 else a.a; return a
                return many(v[1].a if isinstance(v[1], Arr) else [v[1]])
            if cls == 'Ljava/util/Arrays;' and name == 'sort': v[0].a.sort(key=smalivm.b2f); return
            if cls == 'LBufferUtils;' or name == 'a' and cls.endswith('BufferUtils;'): return 4096
            return super().invoke(kind, cls, sig, name, params, ret, v)
    def picture(shift):
        px = [64] * (W * H)
        for y in range(0, H, 32):
            for x in range(0, W, 32):
                q = 90 + (x // 32 * 7 + y // 32 * 13 + shift) % 60 * 6; q = 1023 if (x // 32, y // 32) in ((3, 4), (4, 4), (20, 9)) else q
                for j in range(y, y + 32): px[j * W + x:j * W + x + 32] = [q] * 32
        return px
    good, seen = True, {}; pics = [picture(0), picture(0), picture(3)]
    for fmt in 32, 37:
        p = S(lens='3'); p.photo(); p.calls = []; p.p['X96VET'], p.p['X96VISO'] = Box('Long', 33000000), Box('Integer', 3200); p.static['LX96Dark483;->hook:I'] = 1; n = len(p.lines); got = []
        for i, px in enumerate(pics):
            ts = 10 ** 12 + i * 10 ** 8; rs = 2 * W if fmt == 32 else W // 4 * 5; f = Obj(FR, fmt=fmt, ts=ts, plane=Obj(PL, px=2 if fmt == 32 else 0, rs=rs, buf=Obj('Ljava/nio/ByteBuffer;', px=list(px), n=rs * H)))
            p.call('LX96Raw10;->look(Ljava/lang/Object;)V', f)
            m = p.static['LX96Move490;->seen:[[F']; got.append((p.static['LX96Dark483;->blown:I'], [[round(smalivm.b2f(y), 3) for y in x.a[1:]] for x in m.a]))
        look = list(p.calls); p.calls = []
        for _ in 0, 1: p.call('Lacquire;->meter187(Ljava/lang/Object;)V', f)
        seen[fmt] = got; bad = [x for x in p.lines[n:] if 'not read' in x or 'not compared' in x or 'exception' in x or 'skipped' in x]
        good &= ask('small frames, format %d: blown pixels, movement; nothing went wrong' % fmt, ([g[0] for g in got], len(got[-1][1]), bad), ([g[0] for g in seen[32]], len(seen[32][-1][1]), []))
        good &= ask('   made into RAW16 once per frame', look, [] if fmt == 32 else [('unpack', W, H, rs)] * 3); good &= ask('   the frame a photo is planned on: in quad order, once', p.calls, [('quad', W, H, rs)])
    good &= ask('RAW10 and RAW16 give the same', seen[37] == seen[32] and seen[32][0][0] > 0 and len(seen[32][-1][1]) > 0, True); return good


if __name__ == '__main__':
    old, new, gcam = sys.argv[1], sys.argv[2], sys.argv[3:]; X, O = vivo(old, gcam), oppo(new, gcam); good = True
    for lens in '3459':
        for he in 0, 1:
            for k, name in (X, 'X300 Ultra lens ' + lens), (O, 'OPPO camera ' + REAL[lens]):
                p = k(lens=lens); a = p.photo(he=he); b = p.photo(he=he); good &= show(p, a, name + (' HDR+E' if he else '') + ' first'); good &= show(p, b, name + (' HDR+E' if he else '') + ' second')
    good &= small(O); good &= more(O, X)
    print('ALL OK' if good else 'WRONG')
