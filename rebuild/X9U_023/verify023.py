"""Host check for X9U_023: which lens gets its viewfinder without the veil (X96Phone.tele, iso, normal on the phone model of ../X9U_022/verify022.py). Photos: run verify022.py and ../X9U_021/verify021.py with this build's classes5.
The step itself: live/test/run023.sh, live/test/shader023.py.      python3 verify023.py SMALI5_022 SMALI5_023 GCAM_SMALI..."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent.parent
for d in 'X9U_016', 'X9U_018', 'X9U_019', 'X9U_020', 'X9U_021': sys.path.insert(0, str(R / d))
sys.dont_write_bytecode = True
from verify021 import *
import verify018 as V, verify021 as N
if __name__ == '__main__':
    B = N.phone(sys.argv[2], sys.argv[3:]); T = 'LX96Phone;->tele()Ljava/lang/String;'; TY = 'LX96Phone;->type(I)I'
    for lens, cam in ('3', '2'), ('4', '3'), ('5', '4'), ('9', '5'):
        p = B(lens=lens); p.photo(he=0); p.call(TY, 0); a = p.call(T); q = B(lens=lens); q.files.add('x9u_view023_off.txt'); q.photo(he=0); q.call(TY, 0); r = B(lens=lens); r.files.add('x9u_ses019_off.txt'); r.photo(he=0); r.call(TY, 0)
        ok('%s: %s' % (NAME[lens], 'without the veil' if lens in '59' else 'picture as it comes'), (a or None) == (cam if lens in '59' else None), a or 'none'); ok('   off file, normal session: as it comes', not q.call(T) and not r.call(T))
        p.p.update({'X96VET': Box('Long', 3600000), 'X96VISO': Box('Integer', 12750)}); m = [b2f(x) for x in p.call('LX96Phone;->normal(Ljava/lang/String;)[F', cam).a]; ok('   ISO and colours', p.call('LX96Phone;->iso()I') == 12750 and all(abs(sum(m[i:i + 3]) - 1) < 2e-3 for i in (0, 3, 6)), ' '.join('%.2f' % x for x in m))
    print('ALL OK' if not V.bad else 'WRONG: %d' % V.bad); sys.exit(V.bad != 0)
