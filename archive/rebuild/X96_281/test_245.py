#!/usr/bin/env python3
"""X96_245 structural check of the final-YUV method (X96_093 defringe / X96_119 stretch): with DFS 0 and no
x96_hlshoulder245_off.txt it calls LX96Cfa187;->x (same 12 args as N.x) and logs X96Cfa187.v(); otherwise N.x / N.h.
Usage: python3 test_245.py classes5_245.dex"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent; sys.path.insert(0, str(here))
from dex import Dex
d = Dex(sys.argv[1]); ok = 0
ms = [m for m in d.code if 'X96_093 defringe' in d.dis(m)]
assert len(ms) == 1; L = d.dis(ms[0]).splitlines(); t = '\n'.join(L)
i0 = [i for i, l in enumerate(L) if 'x96_hlshoulder245_off.txt' in l][0]; ok += 1
ours = [i for i, l in enumerate(L) if 'LX96Cfa187;->x(JIIIIJIIIIII)I' in l]; old = [i for i, l in enumerate(L) if 'LTemporalBinning$N;->x(JIIIIJIIIIII)I' in l]
assert len(ours) == 1 and len(old) == 1 and i0 < ours[0] < old[0]; ok += 1
assert 'invoke-static/range {v7 .. v20}' in L[ours[0]] and 'invoke-static/range {v7 .. v20}' in L[old[0]]; ok += 1
assert re.search(r'if-nez v20', '\n'.join(L[i0 - 4:i0])); ok += 1          # defringe on -> libtbin
assert 'LX96Cfa187;->v()I' in t and 'LTemporalBinning$N;->h()I' in t and 'X96_245 shoulder=' in t; ok += 1
print(L[ours[0]].strip()); print(L[old[0]].strip()); print(ok, 'X96_245 checks PASS')
