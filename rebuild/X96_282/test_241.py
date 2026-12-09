#!/usr/bin/env python3
"""X96_241 host checks (GCam guide default, bit 16 unless x96_gr1guide241_on.txt); gpu235 passes the capture bit (w mode bit 2, off with x96_sabrecap240_off.txt) next to the 235 /
239 bits; sq217 composes s(mode) bits 4-9 from the six GR1 markers; sqlog217 logs the native capture text read through
u(999) / u(1000 + i). Usage: python3 test_241.py classes5_241.dex"""
import sys
src = open(__file__.replace('test_241.py', 't223_base.py')).read()
src = src.replace("        elif op == 'check-cast': pass\n", """        elif op == 'check-cast': pass
        elif op in ('or-int/lit8', 'or-int/lit16'): R[r[0]] = R[r[1]] | int(a.split(',')[-1].strip().lstrip('#+'))
        elif op == 'add-int': R[r[0]] = R[r[1]] + R[r[2]]
        elif op == 'int-to-char': R[r[0]] = chr(R[r[1]]) if isinstance(R[r[1]], int) else R[r[1]]
""")
exec(src)
_c = call
TXT = 'flags=0 | EXT src n=1 draws=3 crop_offset=0,0 | GUIDE draws=4 | MERGE draws=12'
def call(w, sig, v):
    if 'X96Cfa187;->w(' in sig: w.wmodes.append(v[0]); return 1
    if 'X96Cfa187;->s(' in sig: w.smodes.append(v[0]); return w.prev
    if 'X96Cfa187;->t(' in sig: return 0
    if 'X96Cfa187;->u(' in sig:
        i = v[0]
        if i == 999: return len(TXT)
        if i >= 1000: return ord(TXT[i - 1000]) if i - 1000 < len(TXT) else 0
        return w.prev if i in (0, 21) else 0
    if 'Pref;->MenuValue(' in sig: return w.mode
    if 'Lacquire;->on()' in sig: return 1
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if "Lacquire;->gpu235" in sig: return run(w, 'gpu235', [])
    return _c(w, sig, v)
ok = 0
for markers, mode in (((), 7), (('x96_sabrecap240_off.txt',), 3), (('x96_gpusplit239_off.txt',), 5), (('x96_gpulow235_off.txt', 'x96_gpusplit239_off.txt'), 4)):
    w = World({}, markers=markers); w.wmodes = []; w.smodes = []; w.prev = 0; w.mode = 0
    run(w, 'gpu235', []); assert w.wmodes == [mode], (markers, w.wmodes); ok += 1
    print('PASS gpu235 markers', markers or '(none)', '-> w mode', mode)
for markers, bits in (((), 16), (('x96_gr1guide241_on.txt',), 0), (('x96_gr1merge240_off.txt',), 16 | 32), (('x96_gr1stretch240_off.txt',), 16 | 64),
                      (('x96_gr1fit240_off.txt',), 16 | 128), (('x96_sabredump240_on.txt',), 16 | 256), (('x96_gr1r1240_on.txt',), 16 | 512),
                      (('x96_gr1stretch240_off.txt', 'x96_gr1fit240_off.txt', 'x96_gr1r1240_on.txt'), 16 | 64 | 128 | 512),
                      (('x96_gr1halfcell236_off.txt', 'x96_gr1guide241_on.txt'), 8)):
    w = World({}, markers=markers); w.wmodes = []; w.smodes = []; w.prev = 0; w.mode = 3
    run(w, 'sq217', []); assert w.smodes == [1 | bits], (markers, w.smodes); ok += 1
    print('PASS sq217 markers', markers or '(none)', '-> s mode', 1 | bits)
w = World({}, markers=()); w.wmodes = []; w.smodes = []; w.prev = 1; w.mode = 3
run(w, 'sqlog217', [])
cap = [l for l in w.logs if l.startswith('X96_240 SABRE_CAPTURE ')]
assert len(cap) == 1 and cap[0] == 'X96_240 SABRE_CAPTURE ' + TXT, w.logs; ok += 1
print('PASS sqlog217 capture line:', cap[0])
w = World({}, markers=()); w.wmodes = []; w.smodes = []; w.prev = 1; w.mode = 0
run(w, 'sqlog217', []); assert not w.logs, w.logs; ok += 1
print('PASS sqlog217 not GR1: nothing logged')
print(ok, 'X96_240 checks PASS')
