"""Host check for X96_516 on the phone model of ../X96_505/verify505.py: the compiled classes. SR, GR3, GR1 on every lens call for call as in 515; whoever still has ER (or nothing) gets GR1; menu, tile, file name; the switch and the log of the blurred frames.
python3 verify516.py SMALI5_515 SMALI5_516 GCAM_SMALI...        (python3 ../../tools/dex/pysmali.py dir classes5.dex DIR; GCAM_SMALI: classes2 of 516, classes, classes3, classes4)"""
import struct, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; sys.path.insert(0, str(R / 'X96_505'))
from verify505 import *
import verify500 as V5
ok = V5.ok; PREF = 'Lmod/Fix/Pref;'


def phone(d, gcam):
    class K(day(d, gcam)):
        noprefs, set_, st = False, None, None
        def __init__(s, lens='3', mode='3', files=(), **k):
            s.wrote, s.ui = [], {}; super().__init__(lens=lens, files=files, **k); s.wrote.clear()
            if mode is None: s.pref.pop('quick_save', None)
            else: s.pref['quick_save'] = mode
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == PREF and name == 'MenuValue': x = '' if s.noprefs else str(s.pref.get(v[0], '')); return int(x) if x.lstrip('-').isdigit() else 0          # as LMC's own: 0 when there is nothing
            if cls == PREF and name == 'getSafeSharedPreferences': return None if s.noprefs else Obj('Lprefs;')
            if cls == PREF and name == 'setKeyStringSync': s.pref[v[0]] = v[1]; s.wrote.append(tuple(v)); return None
            if cls.startswith('Landroid/content/SharedPreferences'):
                if name == 'getString' and v[1] == 'quick_save': return s.pref.get(v[1], v[2])
                if name == 'edit': return Obj('Ledit;')
                if name == 'putString': s.pref[v[1]] = v[2]; s.wrote.append((v[1], v[2])); return v[0]
                if name == 'apply': return None
            if cls == 'Landroid/app/AlertDialog$Builder;':
                if name == 'setSingleChoiceItems': s.ui['list'], s.ui['on'] = list(v[1].a), v[2]
                if name == '<init>': return None
                return v[0] if ret != 'V' else None
            if cls == 'Lmod/add;' and name == 'onRestart': s.ui['restart'] = s.ui.get('restart', 0) + 1; return 0
            if cls == 'Landroid/content/DialogInterface;': return None
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def go(s, k, *a): m = [x for x in s.m if x.startswith(k + '(')]; assert len(m) == 1, (k, m); return s.call(m[0], *a)
        tile = lambda s: s.go('Lacquire;->toString', s.new('Lacquire;'))
    return K


if __name__ == '__main__':
    A, B = (phone(d, sys.argv[3:]) for d in sys.argv[1:3])
    def shot(K, lens, he, mode): p = K(lens=lens, mode=mode); r = p.photo(he=he); return p, r, [round(p.keyms(q), 3) for _, q in p.live], p.faults + p.crash
    for m, name in ('1', 'SR'), ('2', 'GR3'), ('3', 'GR1'):
        for lens in '3459':
            g = []
            for he in 0, 1: (_, x, a, e), (_, y, b, f) = shot(A, lens, he, m), shot(B, lens, he, m); g.append(same(x, y) and a == b and e == f and x['frames'] == y['frames'] > 0)
            ok('%s %s, normal and HDR+E: as in 515, %d frames' % (name, NAME[lens], y['frames']), all(g), g)
    n = lambda m: sum('X96_107 SR' in x for x in shot(B, '3', 0, m)[0].lines); ok('   and the modes are not the same thing: only SR leaves the sensor mode to vivo', (n('1') > 0, n('2'), n('3')) == (True, 0, 0), (n('1'), n('2'), n('3')))
    for old in '0', None, '7', '':
        g = []
        for lens in '35': (p, x, a, e), (_, y, b, f) = shot(B, lens, 0, old), shot(B, lens, 0, '3'); g.append(same(x, y) and a == b and e == f and p.pref['quick_save'] == '3' and p.wrote == [('quick_save', '3')])
        ok('the setting says %r (ER was 0): GR1, written down once' % (old,), all(g), (g, p.wrote))
    p = B(mode='1'); p.noprefs = True; ok('settings not there yet: GR1 for now, SR stays written', p.go('LX96Mode516;->get', 'quick_save') == 3 and p.pref['quick_save'] == '1' and not p.wrote); p.noprefs = False; ok('   and SR as soon as they are', p.go('LX96Mode516;->get', 'quick_save') == 1)
    ok('the tile', [B(mode=m).tile() for m in ('1', '2', '3', '0', None)] == ['SR', 'GR3', 'GR1', 'GR1', 'GR1'])
    for m, at in ('1', 0), ('2', 1), ('3', 2), ('0', 2):
        p = B(mode=m); p.go('Lacquire;->mode217', Obj('Landroid/app/Activity;')); ok('the menu with mode %s: three entries, number %d is on' % (m, at + 1), [x.split()[0] for x in p.ui['list']] == ['SR', 'GR3', 'GR1'] and p.ui['on'] == at, p.ui)
    g = []
    for i in range(3): p = B(mode='3'); p.go('Lacquire;->onClick', p.new('Lacquire;'), Obj('Ldialog;'), i); g.append((p.pref['quick_save'], p.tile(), p.ui.get('restart')))
    ok('a tap on each: SR, GR3, GR1, the camera starts anew', g == [('1', 'SR', 1), ('2', 'GR3', 1), ('3', 'GR1', 1)], g); p = B(mode='2'); p.go('Lacquire;->onClick', p.new('Lacquire;'), Obj('Ldialog;'), 3); ok('no fourth one', p.pref['quick_save'] == '2' and not p.ui)
    left = [k for k in B().m if any(x in k for x in ('Big508', 'Big511', 'Cell513', 'Raw51'))]; ok('no class of the 200 MP mode is left', not left, left[:3])
    # ---- blurred frames
    f2i = lambda f: struct.unpack('<i', struct.pack('<f', f))[0]
    def sharp(files=(), hook=1, **st):
        class S(B):
            def invoke(s, kind, cls, sig, name, params, ret, v):
                if cls == 'LX96Cfa187;' and name == 'd' and len(v) >= 3 and v[0] in (0x490, 0x491, 0x492):
                    if v[0] == 0x490: return hook
                    if v[0] == 0x492 and s.set_ is not None: s.set_.append((v[1], v[-1])); return v[-1]
                    if s.st is not None: return s.st.get(v[1], 0)
                return super().invoke(kind, cls, sig, name, params, ret, v)
        p = S(files=files); p.set_, p.st = [], {}; p.lines.clear(); p.static['LX96Sharp490;->hook:I'] = 1; p.st = {int(k[1:]): v for k, v in st.items()}; return p
    SHOT = Obj('Lcom/google/googlex/gcam/ShotParams;', a=7)
    p = sharp(); p.go('LX96Sharp490;->shot', SHOT); ok('at the press: frames are looked at, also in little light', p.set_ == [(0, 1), (24, 1)], p.set_)
    p = sharp(files=('x96_dimblur516_off.txt',)); p.go('LX96Sharp490;->shot', SHOT); ok('   off: only as before', p.set_ == [(0, 1), (24, 0)], p.set_); p = sharp(files=('x96_blur490_off.txt',)); p.go('LX96Sharp490;->shot', SHOT); ok('   490 off: nothing', p.set_[:1] == [(0, 0)], p.set_)
    def line(**st): p = sharp(**st); p.go('LX96Sharp490;->tell'); n = len(p.lines); p.go('LX96Sharp490;->tell'); assert len(p.lines) == n == 1, p.lines; return p.lines[0]
    say = lambda *a: line(_2=1, _3=17, _4=a[0], _5=17 - a[1], _6=f2i(a[2]), _7=f2i(a[3]), _25=a[4], _26=a[5], **{'_%d' % (8 + i): f2i(x) for i, x in enumerate(a[6:])})
    for want, a in (('X96_490 3 of 17 frames were blurred and stay out, detail against the reference frame: 0.31 0.44 0.58; its detail is 5.1 x the noise (little light: X96_516 looked at the frames themselves, 142 ms)', (3, 3, 5.1, 1., 1, 142600, .31, .44, .58)),
                    ('X96_490 all 17 frames are sharp enough; its detail is 5.1 x the noise (little light: X96_516 looked at the frames themselves, 142 ms)', (0, 0, 5.1, 1., 1, 142600)), ('X96_490 too little detail in the scene to compare 17 frames; its detail is 0.0 x the noise (little light: X96_516 looked at the frames themselves, 90 ms)', (0, 0, 0., 1., 2, 90000)),
                    ('X96_490 too little detail in the scene to compare 17 frames; its detail is -0.6 x the noise (X96_516 did not look at the frames: -1)', (0, 0, -.6, 1., -1, 3)), ('X96_490 all 17 frames are sharp enough; its detail is 7.0 x the noise', (0, 0, 7., 1., 0, 0))): got = say(*a); ok('the log: ' + want, got == want, got)
    print('ALL OK' if not V5.bad else 'WRONG: %d' % V5.bad); sys.exit(V5.bad != 0)
