"""Host check for X96_475: our bytecode of 473 and 475 on the phone model of X96_469, photo by photo.
Usage: python3 verify475.py smali_475 smali_473 smali_468 smali_467        (java Asm d classes5.dex dir, see X96_467)
All logged photos (../X96_469, ../X96_470, shots.txt here = 25 Dec) and random ones on every lens."""
import random, sys
from collections import Counter
from pathlib import Path
HERE = Path(__file__).resolve().parent; P469 = HERE.parent / 'X96_469'; sys.dont_write_bytecode = True; NEW, OLD, D468, D467 = sys.argv[1:5]; bad = 0; OFF = 'x96_teleplan475_off.txt'
CUT = (P469 / 'verify469.py').read_text().split('\n# ----')[0]
def load(d):
    g = {'__file__': str(P469 / 'verify469.py'), '__name__': 'v'}; a, sys.argv = sys.argv, ['', d, D468, D467]
    try: exec(compile(CUT, 'verify469.py', 'exec'), g)
    finally: sys.argv = a
    return g
G, H = load(NEW), load(OLD); N, O = G['N'], H['N']
def shot(g, P, r, files=()): return g['one'](P, r[0], r[1], r[2], r[3], r[4], r[5], files=[*files, 'x96_timer475_off.txt'])      # the timer thread has its own test (java/test/Run475.java)
key = lambda x: (x['req'], x['order'], x['frames'], x['late'])
most = lambda x: Counter(x['req']).most_common(1)[0][0]; tet = lambda p: p[0] * p[1]
rows = []
for f in P469 / 'shots.txt', HERE.parent / 'X96_470' / 'shots.txt', HERE / 'shots.txt':
    for l in f.read_text().split('\n'):
        if l and l[0] != '#': x = l.split(); y = [int(z) for z in x[2:]]; rows.append((int(x[0]), x[1], (y[0], y[1]), list(zip(y[4::2], y[5::2])), y[2], y[3]))
R = random.Random(475); RND = int(sys.argv[5]) if len(sys.argv) > 5 else 400
for _ in range(RND):
    cam = R.choice('34555'); vf = (int(R.choice((3e7, 5e7, 6.67e7, 1e7)) * R.uniform(.5, 1)), int(R.choice((R.uniform(50, 1000), R.uniform(3000, 4700))))); T = tet(vf) * R.choice((1, .3, .55, .8, 1.2)) * R.uniform(.7, 1); e = R.uniform(1e7, 9.9e7); p = [(int(e), max(50, int(T / e)))]
    if R.random() < .4: p.insert(0, (int(e / 3), max(50, p[0][1] // 3)))
    rows.append((int(R.random() < .3), cam, vf, p, R.choice((1, 2)), 0))
same = kept = other = 0; shown = 0
for i, r in enumerate(rows):
    a, b, c = shot(H, O, r), shot(G, N, r), shot(G, N, r, [OFF]); he, cam, vf, plan, psz, man = r
    if key(c) != key(a): bad += 1; print('WRONG off file', r)
    if key(a) == key(b): same += 1; continue
    fa, fb = most(a), most(b); big = max(plan, key=tet); s = tet(fb) / tet(big); want = he == 0 and cam in '59' and not man and vf[1] > 3200 and big[0] <= 100e6
    ok = want and (.97 <= s <= 1.03 or len(plan) > 1 and s < 1 or tet(big) > 3200 * 125e6 and s < 1) and tet(fa) > tet(big) * 1.0 and tet(fb) < tet(fa) and fb[1] <= 3200; kept += ok; other += not ok; bad += not ok
    if not ok or i < len(rows) - RND: print('ok   ' if ok else 'WRONG', 'cam', cam, 'viewfinder %.0f ms/%d' % (vf[0] / 1e6, vf[1]), 'plan', ' '.join('%.1f/%d' % (p[0] / 1e6, p[1]) for p in plan), '| 473: %.1f/%d = x%.2f | 475: %.1f/%d = x%.2f' % (fa[0] / 1e6, fa[1], tet(fa) / tet(big), fb[0] / 1e6, fb[1], s))
print('%d photos: %d as in 473, %d now with the light of the plan, %d wrong' % (len(rows), same, kept, bad)); print('ALL OK' if not bad else 'WRONG'); sys.exit(bad != 0)
