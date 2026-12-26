"""Host check for X96_494. python3 verify494.py OLD NEW SETTINGS.xml        (OLD, NEW: folders with the smali of classes2 -> s2, classes4 -> s4, classes5 -> s5)
LMC's own code (LensValue, utils, update_data, pnt.l, the constructor and x of tbt) runs in smalivm.py with the owner's settings: 85 mm, profile 2 (DCG). While one thread makes the data sheets and converters of all cameras,
front one last, a second thread reads the lens settings at every single step. The body of the data sheet is replaced by its steps that matter: suffix (448d), UpdateGawbData, l, work, l."""
import re, shutil, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / 'X96_467')); sys.dont_write_bytecode = True
import smalivm
from smalivm import Obj, Box, JThrow
OLD, NEW = Path(sys.argv[1]), Path(sys.argv[2]); PREFS = dict(re.findall(r'<string name="([^"]+)">([^<]*)</string>', Path(sys.argv[3]).read_text())); bad = 0; PREFS['pref_lib_profile_selection_key'] = '1'; PREFS['pref_aux_key'] = '2'          # DCG, 85 mm
KEY = 'pref_c2a_custom_key_value'; SUF = {'3': '', '4': '_2', '5': '_3', '9': '_4'}


def ok(what, good):
    global bad; bad += not good; print('%-6s %s' % ('ok' if good else 'WRONG', what))


def meth(t, head): i = t.index(head); return t[i:t.index('.end method', i) + 12]


def flat(t):                                     # packed-switch -> a chain of comparisons (smalivm has no packed-switch)
    def one(m):
        b = m[0]; D = dict(re.findall(r'(:pswitch_data_\w+)\n\s+\.packed-switch (.*?)\.end packed-switch', b, re.S)); L = re.search(r'\.locals (\d+)', b)
        if not D: return b
        n = int(L[1]); b = b.replace(L[0], '.locals %d' % (n + 1), 1); b = re.sub(r'\n\s+:pswitch_data_\w+\n\s+\.packed-switch .*?\.end packed-switch', '', b, flags=re.S)
        def sw(q): d = D[q[2]].split(); return '\n\n'.join('    const/16 v%d, %s\n\n    if-eq %s, v%d, %s' % (n, hex(int(d[0], 16) + i), q[1], n, l) for i, l in enumerate(d[1:]))
        return re.sub(r'    packed-switch (\w+), (:\w+)', sw, b)
    return re.sub(r'^\.method .*?^\.end method', one, t, flags=re.S | re.M)


def folder(d, new):
    o = Path(tempfile.mkdtemp()); t = (d / 's2/tbt.smali').read_text(); p = (d / 's2/pnt.smali').read_text(); M = 'Lcom/google/googlex/gcam/StaticMetadata;'
    body = '    .locals 1\n\n    invoke-static {p0}, Ltest;->suffix(Lpnu;)V\n\n    invoke-static {p0}, Lmod/update_data;->UpdateGawbData(Lpnu;)V\n\n    invoke-interface {p0}, Lpnu;->l()Lpog;\n\n    invoke-static {p0}, Ltest;->work(Lpnu;)V\n\n    invoke-interface {p0}, Lpnu;->l()Lpog;\n\n    invoke-static {p0}, Ltest;->back(Lpnu;)V\n\n    const/4 v0, 0x0\n\n    return-object v0\n.end method\n\n'
    x = meth(t, '.method public static x(Lpnu;)') + '\n.method public static x494(Lpnu;)%s\n%s' % (M, body) if new else '.method public static x(Lpnu;)%s\n%s' % (M, body)
    (o / 'tbt.smali').write_text('.class public Ltbt;\n.super Ljava/lang/Object;\n\n.field public final a:Lpnv;\n.field private final e:Lpnu;\n\n' + meth(t, '.method public constructor <init>(Lpnu;Lpnv;)V') + '\n' + x)
    (o / 'pnt.smali').write_text('.class public final Lpnt;\n.super Ljava/lang/Object;\n.field public final a:Lpnx;\n\n' + meth(p, '.method public final l()Lpog;')); (o / 'pnx.smali').write_text('.class public final Lpnx;\n.super Ljava/lang/Object;\n.field public final a:Ljava/lang/String;\n')
    for f in ('mod/lens/LensValue', 'mod/lens/utils', 'mod/update_data'): (o / (f.replace('/', '_') + '.smali')).write_text(flat((d / 's4' / (f + '.smali')).read_text()))
    if new:
        for f in (d / 's5').glob('X96Side494*.smali'): shutil.copy(f, o / f.name)
    return o


class VM(smalivm.VM):
    def __init__(s, f, new, off=False):
        super().__init__(f); s.new_, s.off, s.t, s.tl, s.log, s.probe, s.steps_, s.patch, s.during = new, off, 'main', {}, [], None, 0, [], None; s.static['Lmod/Fix/base;->sCam:I'] = 0; s.static['Lmod/add;->camera_restart:I'] = 0; s.on('main', s.utils)
    def utils(s): s.invoke('direct', 'Lmod/lens/utils;', '<init>()V', '<init>', [], 'V', [s.new('Lmod/lens/utils;')])
    def on(s, t, f, *a):
        o, s.t = s.t, t
        try: return f(*a)
        finally: s.t = o
    def lens(s): return s.call('Lmod/lens/LensValue;->GetCurrentLens()Ljava/lang/String;')
    def key(s): return PREFS.get(s.call('Lmod/lens/LensValue;->SetLensKeyValue(Ljava/lang/String;)Ljava/lang/String;', KEY))
    def invoke(s, kind, cls, sig, name, params, ret, v):
        if s.probe and s.t != 'other': s.steps_ += 1; p, s.probe = s.probe, None; s.on('other', p); s.probe = p
        if name in ('getSafeSharedPreferences', 'setBlackLevelKey', 'getSharedPreferences'): return Obj('Lprefs;') if name.startswith('get') else None
        return super().invoke(kind, cls, sig, name, params, ret, v)
    def api(s, cls, name, params, ret, v, sig):
        super_ = super().api(cls, name, params, ret, v, sig)
        if name == '<init>' and cls.endswith('/StringBuilder;') and len(v) > 1 and isinstance(v[1], str): v[0].f['d'] = v[1]
        return super_
    def sget(s, ref): return Obj('Lstatic;', msg=ref.split('->')[1].split(':')[0]) if ref not in s._cls else s._cls[ref]
    def android(s, c, name, params, ret, v, sig):
        n = c.split('/')[-1]
        if n == 'ThreadLocal':
            k = (id(v[0]), s.t)
            if name == 'get': return s.tl.get(k)
            if name == 'set': s.tl[k] = v[1]; return
            if name == 'remove': s.tl.pop(k, None); return
            if name == '<init>': return
        if n == 'acquire': return int(s.off) if name == 'flag154' else s.log.append(v[0])
        if n == 'SharedPreferences': return int(v[1] in PREFS) if name == 'contains' else PREFS.get(v[1], v[2])
        if n == 'TextUtils': return int(not v[0])
        if n == 'Pref' and name == 'MenuValueLens': return 0
        if n == 'Pref' and name == 'MenuValue': return 0
        if name in ('o', 'm', 'n') and isinstance(v[0], Obj) and v[0].cls == 'Lpnt;': return Box('Integer', v[0].f['facing']) if v[1].f['msg'] == 'LENS_FACING' else smalivm.Arr('F', 0) if 'APERT' in v[1].f['msg'] else Box('Integer', 1023)
        if name == '<init>' and c == 'com/RamPatcher': s.patch.append(s.lens()); s.during and s.during(); s.patch.append(s.lens()); return
        if c == 'test':
            i = v[0].f['a'].f['a']
            if name == 'suffix' and i in SUF:
                if s.new_: s.call('LX96Side494;->suffix(Ljava/lang/String;)V', SUF[i])
                else: s.keep = s.static['Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;']; s.static['Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;'] = SUF[i]
            if name == 'back' and i in SUF and (not s.new_ or s.off): s.static['Lmod/lens/LensValue;->suffix_back:Ljava/lang/String;'] = '_3'
            if name == 'work': s.seen[i] = s.lens()
            return
        if n in ('Lpra', 'pra', 'rrf', 'lpu', 'NoiseMODELer', 'ColorTransformKeys', 'DecimalFormat', 'pog') or name in ('setBlackLevelKey', 'UpdateScreenData', 'NoiseModelPref'): return '1.68' if name == 'format' else None
        if c == 'java/lang/System' and name == 'getProperties': return s.__dict__.setdefault('props', Obj('Ljava/util/Properties;', d={}))
        if c.startswith(('mod/', 'com/')) and name != 'UpdateData': return {'V': None, 'I': 0, 'Z': 0}[ret]
        if c == 'java/lang/String': return {'lastIndexOf': lambda: v[0].rfind(v[1] if isinstance(v[1], str) else chr(v[1]), 0, *([v[2] + 1] if len(v) > 2 else [])), 'charAt': lambda: ord(v[0][v[1]]), 'equalsIgnoreCase': lambda: int(v[0].lower() == (v[1] or '').lower())}[name]()
        if c == 'java/lang/Character': return int(chr(v[0]).isdigit())
        raise NotImplementedError(c + '.' + name + sig)
    def cam(s, i): return Obj('Lpnt;', a=Obj('Lpnx;', a=i), facing=0 if i == '1' else 1)
    def sheets(s, ids='53491'): s.seen = {}; [s.call('Ltbt;->x(Lpnu;)Lcom/google/googlex/gcam/StaticMetadata;', s.cam(i)) for i in ids]
    def converter(s, i, listed):
        c = s.cam(i)
        if listed and s.new_: s.call('LX96Side494;->list(Ljava/lang/Object;)V', c)
        s.call('Ltbt;-><init>(Lpnu;Lpnv;)V', s.new('Ltbt;'), c, None)
    def side(s): return s.static['Lmod/Fix/base;->sCam:I']


def vm(new, off=False):
    v = VM(DIR[new], new, off)
    if new: v.static['LX96Side494;->off:Ljava/lang/Boolean;'] = None; '<clinit>()V' in ' '.join(v.m) and v.call('LX96Side494;-><clinit>()V')
    return v


DIR = {0: folder(OLD, 0), 1: folder(NEW, 1)}; WANT = ('_p2_3', '19')
for new in (0, 1):
    name = ('493', '494')[new]; say = (lambda what, good: ok(name + ': ' + what, good)) if new else (lambda what, good: print('       %s: %s' % (name, what)))
    v = vm(new); got = []; v.probe = lambda: got.append((v.lens(), v.key())); v.on('sheets', v.sheets); v.probe = None; w = [g for g in got if g != WANT]
    say('data sheets of all cameras, second thread reads at %d steps: %d wrong %s' % (len(got), len(w), sorted(set(w), key=str)), not w); say('afterwards: lens %s, sensor mode %s, switch %d' % (v.lens(), v.key(), v.side()), (v.lens(), v.key()) == WANT)
    say('each data sheet itself is made with its own lens: %s' % v.seen, v.seen == {'5': '_p2_3', '3': '_p2', '4': '_p2_2', '9': '_p2_4', '1': '_p2'})
    v = vm(new); v.during = lambda: v.on('sheets', v.sheets); v.on('app', v.converter, '5', False); say("LMC's patcher for the 85 mm while the data sheets are made: lens at its start and end %s" % v.patch, v.patch == ['_p2_3'] * 2)
    for ids in ('53491', '51349'): v = vm(new); [v.on('list', v.converter, i, True) for i in ids]; say('list of all converters, order %s: patcher runs for %s, last one %s, switch %d' % (' '.join(ids), v.patch[::2], v.patch[-1], v.side()), set(v.patch) == {'_p2_3'} and v.side() == 0)
v = vm(1); v.sheets('5'); v.static['Lmod/Fix/base;->sCam:I'] = 1; v.call('LX96Side494;->open(Ljava/lang/Object;)V', '5'); ok('494: switch on the wrong side when the 85 mm opens: %s, log "%s"' % (v.lens(), v.log[-1]), (v.lens(), v.key()) == WANT); v.static['Lmod/Fix/base;->sCam:I'] = 1; v.call('LX96Side494;->again()V'); ok('494: and before the camera keys are read: sensor mode ' + v.key(), v.key() == '19')
v = vm(1); v.sheets('1'); ok('494: front data sheet leaves the switch alone', v.side() == 0); v.converter('1', False); ok('494: change to the front camera (its converter): switch %d, patcher for %s' % (v.side(), v.patch), v.side() == 1); v.call('LX96Side494;->open(Ljava/lang/Object;)V', '1'); v.call('LX96Side494;->again()V'); v.patch = []; [v.converter(i, True) for i in '53491']; v.sheets(); ok('494: front camera in use, all lists again: switch stays %d, patcher only for the front side (%d run)' % (v.side(), len(v.patch) // 2), v.side() == 1 and len(v.patch) == 2)
v.sheets('5'); v.converter('5', False); v.call('LX96Side494;->open(Ljava/lang/Object;)V', '5'); ok('494: back to the 85 mm: %s, sensor mode %s' % (v.lens(), v.key()), (v.lens(), v.key()) == WANT)
v = vm(1); c = v.cam('5'); v.call('Lpnt;->l()Lpog;', c); a = v.side(); v.call('Lpnt;->l()Lpog;', v.cam('1')); ok('494: GCam asks a camera for its side, no data sheet: as before (%d, %d)' % (a, v.side()), (a, v.side()) == (0, 1))
v, o = vm(1, True), vm(0); r = []
for z in (v, o): g = []; z.probe = lambda: g.append((z.lens(), z.key())); z.on('sheets', z.sheets); z.probe = None; r.append((sorted(set(g), key=str), z.side(), z.lens())); 
ok('off file: as in 493 %s' % (r[0],), r[0] == r[1])
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
