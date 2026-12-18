#!/usr/bin/env python3
"""X96_239 host check: gpu235() passes w(mode) with bit 0 = LOW priority (x96_gpulow235_off.txt clears it) and bit 1 =
draw splitting (x96_gpusplit239_off.txt clears it), logs the rc. Usage: python3 test_239.py classes5_239.dex"""
import sys
src = open(__file__.replace('test_239.py', 't223_base.py')).read()
exec(src)
_c = call
def call(w, sig, v):
    if 'X96Cfa187;->w(' in sig: w.modes.append(v[0]); return 1
    if 'X96Cfa187;->u(' in sig: return w.prev
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    return _c(w, sig, v)
ok = 0
for markers, mode in (((), 3), (('x96_gpulow235_off.txt',), 2), (('x96_gpusplit239_off.txt',), 1),
                      (('x96_gpulow235_off.txt', 'x96_gpusplit239_off.txt'), 0)):
    w = World({}, markers=markers); w.modes = []; w.prev = 0
    run(w, 'gpu235', [])
    assert w.modes == [mode], (markers, w.modes)
    assert len(w.logs) == 1 and 'rc=1 mode=%d' % mode in w.logs[0], w.logs
    w = World({}, markers=markers); w.modes = []; w.prev = 1
    run(w, 'gpu235', []); assert w.modes == [mode] and not w.logs, w.logs
    print('PASS markers', markers or '(none)', '-> mode', mode); ok += 1
print(ok, 'X96_239 checks PASS')
