"""Host check for X96_489: the numbers GCam gets, with LMC's own code (lens settings, getFrameCount) as smali. Start of the app on any lens, fast lens switches in any order, any settings.
python3 counts489.py SMALI489 LMC_SMALI [settings.xml]      (classes5 and classes4 as smali)"""
import random, re, shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(HERE.parent / 'X96_467'))
from smalivm import VM, Obj, Box, Arr
W, L = Path(sys.argv[1]), Path(sys.argv[2]); T = Path(tempfile.mkdtemp()); shutil.copy(W / 'X96Mem489.smali', T)
for f in ('mod/add', 'mod/Fix/var', 'mod/Fix/base', 'mod/lens/LensValue', 'mod/lens/utils', 'mod/lens/var'):
    x = (L / (f + '.smali')).read_text(); (T / (f.replace('/', '_') + '.smali')).write_text(re.sub(r'^(\.field [^\n]*:[FD]) = .*$', r'\1', x, flags=re.M))
_f = T / 'mod_lens_LensValue.smali'; _t = _f.read_text(); _h = '.method public static getLensSpecificKey(Ljava/lang/String;)'; _i = _t.index(_h); _a, _m = _t[:_i], _t[_i:]; _sw = 'packed-switch v2, :pswitch_data_0\n'   # the interpreter has no switch: v1 is free there
assert _m.index(_sw) < _m.index('.end method'); _f.write_text(_a + _m.replace(_sw, ''.join('const/4 v1, 0x%d\n    if-eq v2, v1, :pswitch_%d\n    ' % (k, k) for k in range(5)) + 'nop\n', 1))
NAMES = {'Lhmu;->e': 'burst', 'Lhmu;->q': 'sabre', 'Lhmu;->d': 'ring', 'Lhne;->c': 'hdr', 'Lhne;->d': 'reader', 'Lhne;->b': 'hdrreader'}


class App(VM):
    def __init__(s, prefs, off=0):
        super().__init__(T); s.prefs, s.off, s.gcam, s.log = prefs, int(off), {}, []; s.static['Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;'] = ''; s.static['Lmod/Fix/base;->object:Lhoh;'] = s.static['Lmod/lens/var;->object:Lhoh;'] = Obj('Lhoh;')
    def num(s, k):
        try: return int(s.prefs.get(k, 0))
        except ValueError: return 0
    def sget(s, ref): return ref.split(':')[0]
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if cls == 'Lhoh;':
            if name == 'c': s.gcam[NAMES.get(v[1], v[1])] = v[2].v; return
            if name == 'a': return Obj('Lopt;', v=Box('Integer', s.gcam[NAMES.get(v[1], v[1])]))
            return
        if cls == 'Lj$/util/Optional;': return v[0].f['v']
        if name == 'MenuValue': return s.num(v[0])
        if name in ('SetDefaultMenuValue', 'getBackFrontSeparator'): return 0
        if name == 'getSafeSharedPreferences': return Obj('Lprefs;')
        if name == 'getAll': return Obj('Ljava/util/HashMap;', d=dict(s.prefs))
        if cls == 'Lacquire;': s.log += [v[0]] if name == 'lg' else []; return s.off if name == 'flag154' else None
        if cls == 'Ljava/lang/StringBuilder;' and name == '<init>': v[0].f['d'] = v[1] if len(v) > 1 and isinstance(v[1], str) else ''; return
        if name == 'lastIndexOf': return v[0].rfind(v[1] if isinstance(v[1], str) else chr(v[1]))
        if name == 'isDigit': return int(chr(v[0]).isdigit())
        if name == 'charAt': return ord(v[0][v[1]])
        if cls == 'Ljava/lang/Math;': return {'min': min, 'max': max}[name](*v)
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def start(s, lens): s.prefs['pref_aux_key'] = str(lens); s.gcam = {}; s.call('Lmod/Fix/var;->getFrameCount()V'); s.call('LX96Mem489;->start()V'); return dict(s.gcam)
    def switch(s, lens): s.prefs['pref_aux_key'] = str(lens); s.call('LX96Mem489;->lens()V'); return dict(s.gcam)


def lenskey(tag, lens, k): return k + tag + ('_%d' % (lens + 1) if lens else '')


def want(p, tag, lens): n = int(p.get(lenskey(tag, lens, 'pref_zsl_frames_key'), 0) or 0) or 7; return min(n, 26)


def check(p, tag, order, off=0):
    a, bad = App(dict(p), off), []; ring = None
    for i, l in enumerate(order):
        g = (a.switch if i else a.start)(l); n = want(p, tag, l); raw = int(p.get(lenskey(tag, l, 'pref_zsl_frames_key'), 0) or 0) or 7
        if off:
            first = first if i else raw
            if g['burst'] != first or a.call('LX96Mem489;->frames()I') != raw: bad.append('off: %s' % g)
            continue
        fresh = App(dict(p)).start(l); ring = ring or g['ring']
        if (g['burst'], g['sabre']) != (n, n): bad.append('lens %d: GCam %s, setting %d' % (l, g, raw))
        if a.call('LX96Mem489;->frames()I') != g['burst']: bad.append('lens %d: ours %d, GCam %d' % (l, a.call('LX96Mem489;->frames()I'), g['burst']))
        if g['burst'] > ring: bad.append('lens %d: %d frames, room for %d' % (l, g['burst'], ring))
        if g != fresh: bad.append('lens %d: %s, fresh start %s' % (l, g, fresh))
    return bad, a


if __name__ == '__main__':
    bad = 0; R = random.Random(489); K = ('pref_zsl_frames_key', 'pref_frames_hdr_key')
    for name, order in (("the tester's: 30 on 85 mm, 25 on 35 mm", (2, 0, 2, 0)),):
        b, a = check({'pref_zsl_frames_key': '25', 'pref_zsl_frames_key_2': '25', 'pref_zsl_frames_key_3': '30'}, '', order); bad += len(b); print(name, b or 'ok', *a.log, sep='\n   ')
    if len(sys.argv) > 3:
        x = dict(re.findall(r'name="([^"]+)">([^<]*)<', Path(sys.argv[3]).read_text()))
        for prof, tag in ((0, ''), (1, '_p2')): x['pref_lib_profile_selection_key'] = str(prof); b, a = check({k: v for k, v in x.items()}, tag, (0, 1, 2, 0)); bad += len(b); print('settings file, profile', prof + 1, b or 'ok', *a.log, sep='\n   ')
    N = 1500; sw = 0
    for i in range(N):
        prof = R.choice((0, 0, 1, 2)); tag = '_p%d' % (prof + 1) if prof else ''; p = {'pref_lib_profile_selection_key': str(prof)}
        for t in ('', '_p2', '_p3'):
            for l in range(5):
                for k in K:
                    if R.random() < .8: p[lenskey(t, l, k)] = str(R.choice((0, 1, 5, 7, 10, 15, 20, 25, 26, 27, 30, 50)))
        o = [R.randrange(5) for _ in range(R.randrange(2, 7))]; b, a = check(p, tag, o, off=i % 10 == 0); sw += len(o) - 1; bad += len(b)
        if b: print('WRONG', p, o, b[:2], a.log[:2])
        if bad > 5: break
    print('%d random settings, %d lens switches: %d wrong' % (N, sw, bad)); shutil.rmtree(T); sys.exit(bool(bad))
