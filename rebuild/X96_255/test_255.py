#!/usr/bin/env python3
"""Host execution of X96_255 balISO254 / balET254 (main ZSL in every 50 MP mode: ISO > 50 -> longer ET <= 33.3 ms, same ET*ISO;
212 / 209 first). Reuses test_200.py's Dalvik interpreter. Usage: python3 test_255.py [classes5_255.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'int-to-long': R[r[0]] = R[r[1]]\n",
                  "        elif op in ('int-to-long', 'long-to-int'): R[r[0]] = R[r[1]]\n"
                  "        elif op == 'div-long/2addr': R[r[0]] = int(R[r[0]] / R[r[1]])\n"
                  "        elif op == 'or-int/2addr': R[r[0]] = R[r[0]] | R[r[1]]\n")
assert 'div-long/2addr' in src
g = {'__file__': str(here / 'test_200.py'), '__name__': 't254', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_255.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World = g['run'], g['World']
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)
def both(et, iso, cam='3', mode=0, qs=3, markers=(), props=None):
    p = {'X96ID': cam}; p.update(props or {})
    w = World(p, markers=set(markers)); w.mode = qs
    i = run(w, 'balISO254', [et, None, iso, mode]); e = run(w, 'balET254', [et, None, iso, mode]); return e, i, w.logs
e, i, logs = both(8_000_000, 144)
check('GR1 ZSL 1/125 s ISO 144 -> 23.04 ms ISO 50', (e, i) == (23_040_000, 50) and logs and 'X96_255 main ZSL longer shutter ET=8000000 ISO=144 -> ET=23040000 ISO=50' in logs[-1])
e, i, _ = both(11_501_962, 296); check('GR1 ZSL 1/87 s ISO 296 -> 33.3 ms cap, ISO 102', e == 33_333_333 and i == 102)
e, i, _ = both(20_000_000, 400); check('indoor 20 ms ISO 400 -> 33.3 ms ISO 240', e == 33_333_333 and i == 240)
e, i, logs = both(33_333_333, 800); check('already 33.3 ms: unchanged, no log', (e, i) == (33_333_333, 800) and not any('X96_255' in l for l in logs))
e, i, logs = both(50_000_000, 3200); check('night 50 ms ISO 3200: 209 only (100 ms ISO 1600), no 254', (e, i) == (100_000_000, 1600) and not any('X96_255' in l for l in logs))
e, i, _ = both(10_000_000, 50); check('ISO 50 already: unchanged', (e, i) == (10_000_000, 50))
e, i, _ = both(10_000_000, 60); check('ISO 60, 10 ms -> 12 ms ISO 50', (e, i) == (12_000_000, 50))
for qs, nm in ((0, 'ER'), (1, 'SR'), (2, 'GR3')):
    e, i, logs = both(8_000_000, 144, qs=qs); check(nm + ': same rule (23.04 ms ISO 50)', (e, i) == (23_040_000, 50) and any('X96_255' in l for l in logs))
e, i, logs = both(8_000_000, 144, cam='5'); check('tele: unchanged', (e, i, logs) == (8_000_000, 144, []))
e, i, logs = both(8_000_000, 144, mode=1); check('HDR+E: unchanged', (e, i, logs) == (8_000_000, 144, []))
e, i, logs = both(8_000_000, 144, props={'X96MANUALNS': 8_000_000}); check('manual shutter: unchanged', (e, i, logs) == (8_000_000, 144, []))
e, i, logs = both(8_000_000, 144, markers={'x96_zslslow254_off.txt'}); check('off marker: unchanged', (e, i, logs) == (8_000_000, 144, []))
e, i, _ = both(50_000_000, 3200, markers={'x96_zslslow254_off.txt'}); check('off marker: 209 still applies', (e, i) == (100_000_000, 1600))
print(n, 'X96_255 checks PASS')
