"""Host check for X9U_025 on the phone model of ../X9U_024/verify024.py: which lens gets which kind of session, photos of all lenses in both modes frame for frame as 024 while the viewfinder is in 32943, the 10x's colours in the new kind,
no veil taken off there. The way back itself: test/kind025.sh.      python3 verify025.py SMALI5_024 SMALI5_025 GCAM_SMALI..."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018', 'X9U_019', 'X9U_020', 'X9U_021', 'X9U_024': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
from verify021 import *
import verify018 as V, verify024 as N
from verify018 import troubles
TY = 'LX96Phone;->type(I)I'; TE = 'LX96Phone;->tele()Ljava/lang/String;'; OFF25 = 'x9u_vfmode025_off.txt'; ORDER = ('order', 'frames', 'late', 'none', 'first', 'last', 'back')


def phone(d, gcam):
    class K(N.phone(d, gcam)):
        what = 1
        def __init__(s, *a, **k): super().__init__(*a, **k); s.store = {}; s.timer = []
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls == 'LX96Kind025;' and name == 'keep': return Obj('Lprefs;')
            if cls == 'LX96Kind025;' and name == 'later': s.timer.append(v[-1] if isinstance(v[-1], int) else 0); return
            if cls.startswith('Landroid/content/SharedPreferences'):
                if name in ('getInt', 'getLong', 'getString'): return s.store.get(v[1], v[2])
                if name.startswith('put'): s.store[v[1]] = v[2]
                if name == 'remove': s.store.pop(v[1], None)
                return v[0] if name != 'commit' else 1
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def isa(s, x, t, cast): return True if getattr(x, 'cls', '') == 'Lprefs;' else super().isa(x, t, cast)
        def opens(s, t=0):
            """GCam opens its session: the kind, and as if the camera had taken it"""
            s.static['Lmod/what_now;->GetMode:I'] = s.what; k = s.call(TY, t); s.static['LX96Kind025;->open:Ljava/lang/String;'] = s.static.get('LX96Kind025;->asked:Ljava/lang/String;') if k == 32943 else None; return k
    return K


if __name__ == '__main__':
    A, B = phone(sys.argv[1], sys.argv[3:]), phone(sys.argv[2], sys.argv[3:])
    for lens, cam in ('3', '2'), ('4', '3'), ('5', '4'), ('9', '5'):
        tele = cam in '45'; p = B(lens=lens); p.photo(he=0); k = p.opens(); ok('%s: viewfinder in kind %d' % (NAME[lens], k), k == (32943 if tele else 32777) == p.static['LX96Phone;->kind:I']); ok('   no veil taken off' + ('' if tele else ' (as before)'), not p.call(TE))
        q = B(lens=lens); q.files.add(OFF25); q.photo(he=0); k = q.opens(); ok('   off file: 32777, the veil as in 024', k == 32777 and (q.call(TE) or None) == (cam if tele else None)); z = B(lens=lens); z.files.add('x9u_ses019_off.txt'); z.photo(he=0); ok("   GCam's normal session by its own file, another kind GCam wants: as before", z.opens() == 0 and B(lens=lens).call(TY, 1) == 1)
        v = B(lens=lens); v.photo(he=0); v.what = 2; ok('   video: 32777', v.opens() == 32777); f = B(lens=lens); f.photo(he=0); f.store = {cam + 'h': -2}; k = f.opens(); ok('   32943 failed before: 32777, the veil as in 024', k == 32777 and (f.call(TE) or None) == (cam if tele else None))
        for he in 0, 1:
            r = []
            for K, w in (A, 0), (B, 1), (B, 2):
                p = K(lens=lens); w and p.opens(); (w == 2) and p.files.add(OFF25); p.photo(he=he); x = p.photo(he=he); r.append((p.seen(x), [x[k] for k in ORDER], troubles(p, x, 20 if he else 17), len(p.timer), p.store))
            ok('%s %s: photo as in 024, frame for frame, also with the off file' % (NAME[lens], 'HDR+E' if he else 'normal'), r[0][:2] == r[1][:2] == r[2][:2] and not r[1][2], r[1][2] or '%d frames' % r[1][1][1]); ok('   the first 50 MP frames are waited for and noted' if tele else '   nothing waited for', (r[1][3] > 0 and r[1][4].get(cam + 'hp') == 1) == tele, str(r[1][3:]))
    near = lambda a, b, e: max(abs(x - y) for x, y in zip(a, b)) <= e; show = lambda m: ' '.join('%.0f' % x for x in m); (d0, d1), (n0, n1) = PAIRS['5']
    p = B(lens='9'); p.photo(he=0); a = p.matrix('5', d0, 3.6e8, 32943); ok('10x in 32943, if the camera hands out the flat matrix there too: as in 32777', near(a, nums(d1), 2.2), show(a)); ok('   if it hands out the normal one: left alone', p.matrix('5', d1, 3.6e8, 32943) == nums(d1)); ok('   told in the log, once', sum('X9U_025 colour matrix of camera 5' in l for l in p.lines) == 1, [l for l in p.lines if 'X9U_025 colour' in l][:1])
    p = B(lens='5'); p.photo(he=0); m = PAIRS['4'][0][0]; ok('3x in 32943: left alone, told in the log', p.matrix('4', m, 3.6e8, 32943) == nums(m) and any('X9U_025 colour matrix of camera 4' in l for l in p.lines))
    for lens, cam in ('9', '5'), ('5', '4'): p, q = A(lens=lens), B(lens=lens); p.photo(he=0); q.photo(he=0); m = PAIRS[cam][0][0]; ok('%s in 32777: colours as in 024' % NAME[lens], p.matrix(cam, m, 3.6e8) == q.matrix(cam, m, 3.6e8))
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
