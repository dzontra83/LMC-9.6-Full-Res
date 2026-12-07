#!/usr/bin/env python3
"""Host execution of X96_263 (harness of test_262.py): fi() no longer waits on GCam's shot thread, 260's HDR+e frame cut is
the default again (only below 3000 / 2000 MB free), prev262 only with its on marker. Usage: python3 test_263.py [classes5_263.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
dexp = sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_263.dex')
h = (here / 'test_262.py').read_text().split('\nn = 0\n')[0]
sys.argv = [sys.argv[0], dexp]; G = {'__file__': str(here / 'test_262.py'), '__name__': 't263'}
exec(compile(h, 'test_262_harness', 'exec'), G)
run, world, Image, AEI, METHODS = G['run'], G['world'], G['Image'], G['AEI'], G['METHODS']
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
code = {k: v[3] for k, v in METHODS.items()}
w = world(); w.props['X96HELD262'] = [Image(i) for i in range(23)]; run(w, 'fi', ['a', 'b'])
check('fi(): previous shot still holds 23 frames -> no wait at all, the locked fire150 runs at once',
      w.sleeps == 0 and w.order == [('fiL262', 0)] and w.logs == [])
check('fi() calls no wait262 (it blocked GCam\'s serial shot thread in z32)', not any('wait262' in a for op, a in code['fi'].values()))
check('fire150 itself has no wait either', not any('wait26' in a for op, a in code['fire150'].values()))
for mem, want in ((4000, 30), (3254, 30), (2900, 12), (1800, 8)):
    w = world(mem=mem); got = run(w, 'cap260', [30]); assert got == want, (mem, got)
check('frame cut default again: 4000 / 3254 MB free -> 30 frames kept; 2900 -> 12; 1800 -> 8', True)
w = world({'x96_framecut263_off.txt'}, mem=1800); check('x96_framecut263_off.txt: 30 kept even at 1800 MB', run(w, 'cap260', [30]) == 30)
w = world({'x96_framecut262_on.txt'}, mem=4000); check('old 262 marker does nothing (no cut at 4000 MB)', run(w, 'cap260', [30]) == 30)
w = world(); w.now = 10**12; w.lc_pending = ['x']; run(w, 'prev262', [AEI(1, w.now - 1000), 0]); check('prev262 off by default', w.logs == [])
w = world({'x96_prevlog262_on.txt'}); w.now = 10**12; w.lc_pending = ['x']; run(w, 'prev262', [AEI(5, w.now - 1000), 0])
check('prev262 with x96_prevlog262_on.txt: dump as in 262', len(w.logs) == 1 and 'reason 5' in w.logs[0])
w = world(); w.props['X96HELD262'] = [Image(0)]; run(w, 'wait262', []); check('wait262 itself unchanged (kept, not called)', w.sleeps == 150)
print(n, 'X96_263 checks PASS')
