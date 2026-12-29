"""Host check for X96_505 on the phone model of ../X96_500/verify500.py: whole photos through the compiled classes of the finished APK and GCam's own frame code. Outdoors by day with a burnt sky (the plans of the photos of 28 Dec):
all four lenses, normal and HDR+ Enhanced; everything else frame for frame as in 504.
python3 verify505.py SMALI5_504 SMALI5_505 GCAM_SMALI...        (java Asm d classes5.dex DIR; GCAM_SMALI: classes2, classes, classes3 as smali)"""
import random, sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in ('X9U_016', 'X96_500'): sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
import verify500 as V
from verify500 import *
OFF = 'x96_sky505_off.txt'; FACTOR = {'3': 1, '4': 1.6, '5': 2.4, '9': 2.4}


def day(d, gcam):
    Q = V.tap(d, gcam)

    class K(Q):
        rb, awb, size = 1.24, 1, .025                    # red / blue of the viewfinder, its mode (1 automatic), share of the picture that is burnt in the regular frames
        def isa(s, x, t, cast): return True if getattr(x, 'cls', '') == t else super().isa(x, t, cast)
        def invoke(s, kind, cls, sig, name, params, ret, v):
            if cls.endswith('RggbChannelVector;') and name in ('getRed', 'getBlue'): return f2i(1.7 * s.rb if name == 'getRed' else 1.7)
            if cls == 'LX96Dark483;' and name == 'measure': a = super().invoke(kind, cls, sig, name, params, ret, v); a.a = a.a[:6] + [D(s.size) if B2D(x) > 0 else x for x in a.a[6:]]; return a
            return super().invoke(kind, cls, sig, name, params, ret, v)
        def frame(s, vf): o = super().frame(vf); o.f['keys'].update({'CONTROL_AWB_MODE': Box('Integer', s.awb), 'COLOR_CORRECTION_GAINS': Obj('Landroid/hardware/camera2/params/RggbChannelVector;')}); return o
        def view(s, vf):
            super().view(vf); s.p['X96CAM'] = s.lens; m = [k for k in s.m if k.startswith('LX96Sky505;->seen(')]
            if m: s.call(m[0], s.frame(vf))
    return K


if __name__ == '__main__':
    gcam = sys.argv[3:]; A, B = day(sys.argv[1], gcam), day(sys.argv[2], gcam); near = lambda x, y, d=.01: abs(x / y - 1) < d
    #         viewfinder, regular frames, plan: white, ground
    SUN = {'3': ((3243403, 50), (640969, 50), .64, 6.28), '4': ((1200000, 50), (420000, 72), .42, 3.27), '5': ((21200000, 50), (6038000, 50), 6.04, 42.5), '9': ((21200000, 50), (6038000, 50), 6.04, 42.5)}
    def photo(K, lens, he, set_=None, sc=None): p = K(lens=lens); p.blown = 90000; p.lamp = 6; set_ and set_(p); vf, pl, w, r = sc or SUN[lens]; x = p.press(he, [pl] * (20 if he else 2), vf, w, r, ev=0); return p, x, [round(t, 5) for t in p.tet]
    for lens in '3459':
        for he in 0, 1:
            for size, part in (.025, 1.75), (.05, 3), (.005, 1):
                (p, x, s), (q, y, t) = photo(A, lens, he), photo(B, lens, he, lambda p: setattr(p, 'size', size)); full = max(t); n = 20 if he else 17; tr = troubles(q, y, n); lim = [i2f(z) for z in q.st[:3]] + [i2f(q.st[28])]
                good = not tr and near(max(s), full) and sorted(round(full / z, 2) for z in t)[-2:] == [1.75, 3] and len([z for z in t if z < .9 * full]) == 2 and near(full / t[1], part)
                good &= (lim[0] < t[1] / 1.2265 < lim[1] and near(lim[2], SUN[lens][3] * .5) and lim[3] == 12) if part > 1 else lim[1] == 0
                ok('%s%s, %.1f %% burnt: reference 1/%.2f of the light, %d frames' % (NAME[lens], ', HDR+E' if he else '', size * 100, full / t[1], y['frames']), good, '; '.join(tr) or ('' if good else (t, lim)))
        l = [l for l in q.lines if 'X96_505' in l and 'exact 308' not in l]; ok('   log', len(l) == 1 and 'outdoors by day' in l[0], l[0][:170] if l else 'none')
    # ---- everything else: as 504
    def as504(what, set_, lens='3', sc=None):
        g = []
        for he in 0, 1: (p, x, s), (q, y, t) = photo(A, lens, he, set_, sc), photo(B, lens, he, set_, sc); g.append(same(x, y) and s == t and p.st[:5] == q.st[:5] and q.st[28] in (0,) and p.reference(3.) == q.reference(3.))
        ok('%s: frame for frame as 504' % what, all(g), '' if all(g) else g)
    as504('off file', lambda p: p.files.add(OFF)); as504('tapped', lambda p: setattr(p, 'tapped', True)); as504('a face', lambda p: setattr(p, 'nface', 1)); as504('a bright lamp (warm light)', lambda p: setattr(p, 'rb', .6)); as504('white balance by hand', lambda p: setattr(p, 'awb', 5))
    as504('daylight, hardly anything burnt', lambda p: setattr(p, 'blown', 1000)); as504('shutter set by hand', lambda p: p.p.update({'X96MANUALNS': Box('Long', 640969)})); as504('portrait mode', lambda p: setattr(p, 'mode_', 5)); as504('room by day', None, sc=((25999993, 50), (22400000, 50), 22.4, 24.)); as504("GCam's library is another one", lambda p: setattr(p, 'there', -1))
    rnd = random.Random(505)
    for lens in '3459':
        g = []
        for i in range(8):
            iso = int(math.exp(rnd.uniform(math.log(UNIT[lens]), math.log(6400)))); et = rnd.choice((16666667, 19999998, 29999993, 33333333, 40000000, 50000000)); et = max(et, int(1.55e9 / iso)); tet = et / 1e6 * iso / UNIT[lens]; w, r = tet * 2 ** rnd.uniform(-3, .3), tet * 2 ** rnd.uniform(-1.5, 2); pe = rnd.choice((8000000, 16666667, 30000000, 47000000)); pl = (pe, max(50, int(w * UNIT[lens] * 1e6 / pe))); bl, rb, tp, fc = rnd.choice((0, 100, 3000, 90000)), rnd.choice((.5, .7, 1.3)), rnd.random() < .3, rnd.choice((0, 0, 2))
            def s_(p): p.blown, p.rb, p.tapped, p.nface, p.size = bl, rb, tp, fc, .003
            (p, x, s), (q, y, t) = photo(A, lens, i % 2, s_, ((et, iso), pl, w, r)), photo(B, lens, i % 2, s_, ((et, iso), pl, w, r)); g.append(same(x, y) and s == t and p.st[:5] == q.st[:5] and q.st[28] == 0 and p.reference(r / 3) == q.reference(r / 3))
        ok('%s, 8 evenings by chance (lamps, taps, faces, both modes): frame for frame as 504' % NAME[lens], all(g), '' if all(g) else g)
    # ---- one after the other
    p, x, t = photo(B, '3', 0); p.size = .003; p.rb = .55; y = p.press(0, [(66666667, 905)] * 2, (29999993, 4000), 1206., 3000.); ok('outdoors, then a lamp: the limit for the ground is gone', not troubles(p, y, 17) and p.st[28] == 0 and near(max(p.tet) / p.tet[1], 8, .02), (p.st[28], round(max(p.tet) / p.tet[1], 2)))
    p, x, t = photo(B, '3', 0); y = p.press(0, [SUN['3'][1]] * 2, SUN['3'][0], .64, 6.28, ev=0); ok('two outdoors quickly one after the other', not troubles(p, y, 17) and i2f(p.st[28]) == 12 and near(max(p.tet) / p.tet[1], 1.75))
    for lost in 0, 1, 2, 3: p, x, t = photo(B, '3', 0, lambda p: setattr(p, 'dropS', {lost})); ok('frame %d lost: the photo is complete' % (lost + 1), x['frames'] == 17 and not p.crash, '%d frames, reference 1/%.2f' % (x['frames'], max(t) / t[1]))
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
