"""Host check for X96_477: the EV offset of our bytecode, 476 against 477, all lenses and modes.   python3 verify477.py smali_477 smali_476 smali_468 smali_467       (phone model of X96_469)"""
import math, sys
from pathlib import Path
P469 = Path(__file__).resolve().parent.parent / 'X96_469'; sys.dont_write_bytecode = True; NEW, OLD, D468, D467 = sys.argv[1:5]; bad = 0
CUT = (P469 / 'verify469.py').read_text().split('\n# ----')[0]
def load(d):
    g = {'__file__': str(P469 / 'verify469.py'), '__name__': 'v'}; a, sys.argv = sys.argv, ['', d, D468, D467]
    try: exec(compile(CUT, 'verify469.py', 'exec'), g)
    finally: sys.argv = a
    return g['N']
N, O = load(NEW), load(OLD); OFF = 'x96_teledark477_off.txt'
VF = [(1000000, 50), (9999992, 247), (30000000, 1358), (30000000, 2284), (50000000, 1999), (50000000, 2100), (50000000, 3000), (50000000, 3942), (50000000, 4339), (50000000, 4584), (80000000, 4551), (100000000, 6400), (100000000, 8000)]
n = k = 0
for cam in '3', '4', '5', '9':
    for he in 0, 1:
        for res in 50, 12:
            i = '5' if cam == '9' else cam; ps = [P(i, he=he, res=res, files=f) for P, f in ((O, []), (N, []), (N, [OFF]))]
            for p in ps: p.p['X96CAM'] = cam
            for v in VF:
                for s in -1.0, -.3, 0.0, .5, 1.0:
                    a, b, c = (p.offset(*v, slider=s) - s for p in ps); n += 1; x = min(1, (math.log10(v[0] * v[1]) - .30103 * s - 11) / .30103); w = a
                    if i == '5' and res == 50 and x > 0 and (a or not he): w = min(a, -.3 - .4 * x)
                    if abs(b - w) > 2e-4 or abs(c - a) > 1e-6: bad += 1; print('WRONG', cam, he, res, v, s, a, b, c, w)
                    k += b != a
                    if cam == '5' and res == 50 and s == 0 and b != a: print('  85 mm %s, viewfinder %3.0f ms ISO %d: %.2f -> %.2f' % ('HDR+E ' if he else 'normal', v[0] / 1e6, v[1], a, b))
for q in ({'manual': 100}, {'files': ['x96_teleev231_off.txt']}):
    a, b = ([P('5', **q).offset(*v) for v in VF] for P in (O, N)); 
    if a != b: bad += 1; print('WRONG', q, a, b)
print(n, 'cases,', k, 'changed;', 'WRONG' if bad else 'ALL OK'); sys.exit(bad != 0)
