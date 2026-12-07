#!/usr/bin/env python3
"""X96_243 structural check of Lacquire;->apply (GCam's 'noise' metadata): after he() (HDR+e) the 243 branch reads
x96_hdrenoise243_off.txt, then X96RISO (Integer), compares with 200 (if-ge -> X96_131 x0.5 branch), builds the ZSL
values S x0.40 O x0.25 (same doubles as X96_137) and logs the X96_243 line; X96_131 x0.5 remains as the else branch.
Usage: python3 test_243.py classes5_243.dex"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
d = Dex(sys.argv[1])
mi = [m for m in d.code if d.mname(m).startswith('Lacquire;->apply(')][0]
t = d.dis(mi); L = t.splitlines()
def idx(pat, start=0):
    for i in range(start, len(L)):
        if re.search(pat, L[i]): return i
    raise AssertionError('missing ' + pat)
ok = 0
i0 = idx(r"x96_hdrenoise243_off\.txt"); ok += 1
i1 = idx(r"'X96RISO'", i0); assert i1 - i0 < 12; ok += 1
i2 = idx(r"const/16 v6, 200", i1); assert i2 - i1 < 12; ok += 1
assert re.search(r'if-ge v7, v6', L[i2 + 1]); ok += 1
i3 = idx(r"X96_243 HDR\+e daylight noise model S x0\.40 O x0\.25", i2); ok += 1
seg = '\n'.join(L[i2:i3])
assert 'const-wide' in seg and 'mul-double/2addr' in seg; ok += 1
i4 = idx(r"X96_131 HDR\+e noise model S x0\.5 O x0\.5", i3); ok += 1
tg = int(re.search(r'-> (\d+)', L[i2 + 1]).group(1))
lab = [l for l in L if re.match(r'\s*%d: ' % tg, l)]
assert lab and int(re.match(r'\s*(\d+)', lab[0]).group(1)) > int(re.match(r'\s*(\d+)', L[i3]).group(1)); ok += 1
print('\n'.join(L[i0:i0 + 3])); print('...'); print(L[i2]); print(L[i2 + 1])
print(ok, 'X96_243 checks PASS')
