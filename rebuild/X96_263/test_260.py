#!/usr/bin/env python3
"""Host execution of X96_260 memv260 / wait260 / cap260 (memory guard) on the Dalvik interpreter of test_200.py.
Usage: python3 test_260.py [classes5_260.dex]"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'div-int/lit16': R[r[0]] = int(R[r[1]] / int(a.split(', ')[2]))\n"
    "        elif op == 'mul-int/lit8': R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n")
g = {'__file__': str(here / 'test_200.py'), '__name__': 't260', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_260.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, base = g['run'], g['World'], g['call']
class Rd:
    def __init__(s, lines): s.lines = list(lines)
def call(w, sig, v):
    if 'FileReader;-><init>' in sig: return None
    if 'BufferedReader;-><init>' in sig:
        mb = w.seq.pop(0) if len(w.seq) > 1 else w.seq[0]
        w.rd = Rd(['MemTotal: 1 kB'] + ([] if mb is None else ['MemAvailable:  %d kB' % (mb * 1024)])); return None
    if 'BufferedReader;->readLine' in sig: return w.rd.lines.pop(0) if w.rd.lines else None
    if 'BufferedReader;->close' in sig: return None
    if 'String;->startsWith' in sig: return int(v[0].startswith(v[1]))
    if 'String;->replaceAll' in sig: return re.sub(v[1], v[2], v[0])
    if 'Integer;->parseInt' in sig: return int(v[0])
    if 'Thread;->sleep' in sig: w.sleeps += 1; return None
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'Lacquire;->lg(' in sig: w.logs.append(v[0]); return None
    return base(w, sig, v)
g['call'] = call
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
def W(seq, markers=()):
    w = World({}, markers=set(markers)); w.seq = list(seq); w.sleeps = 0; return w
w = W([4000]); check('memv: 4000 MB', run(w, 'memv260', []) == 4000)
w = W([None]); check('memv: no line -> -1', run(w, 'memv260', []) == -1)
for avail, n_in, n_out in ((4000, 20, 20), (2900, 20, 12), (1900, 20, 8), (1900, 6, 6), (2500, 10, 10)):
    w = W([avail]); r = run(w, 'cap260', [n_in])
    check(f'cap: avail {avail} MB, {n_in} frames -> {n_out}', r == n_out and (bool(w.logs) == (n_out != n_in)))
w = W([1900], markers={'x96_memguard260_off.txt'}); check('cap: off marker keeps 20', run(w, 'cap260', [20]) == 20)
w = W([None]); check('cap: unreadable memory keeps 20', run(w, 'cap260', [20]) == 20)
w = W([4000]); run(w, 'wait260', []); check('wait: enough memory, no wait, no log', w.sleeps == 0 and w.logs == [])
w = W([1000, 1100, 1300, 1600]); run(w, 'wait260', [])
check('wait: until >= 1500 MB (3 x 100 ms), logged', w.sleeps == 3 and w.logs == ['X96_260 MEM wait 300 ms for the previous shot: avail 1000 -> 1600 MB'])
w = W([800]); run(w, 'wait260', []); check('wait: at most 3 s', w.sleeps == 30 and '3000 ms' in w.logs[0])
w = W([800], markers={'x96_memguard260_off.txt'}); run(w, 'wait260', []); check('wait: off marker', w.sleeps == 0)
print(n, 'X96_260 checks PASS')
