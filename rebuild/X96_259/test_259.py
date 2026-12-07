#!/usr/bin/env python3
"""Host execution of X96_259 mem259 / exit259 on the Dalvik interpreter of test_200.py.
Usage: python3 test_259.py [classes5_259.dex]"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'div-int/lit16': R[r[0]] = int(R[r[1]] / int(a.split(', ')[2]))\n"
    "        elif op == 'move-exception': R[r[0]] = 'EXC'\n")
g = {'__file__': str(here / 'test_200.py'), '__name__': 't259', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_259.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, base = g['run'], g['World'], g['call']
MEMINFO = ['MemTotal:       11800000 kB', 'MemFree:          400000 kB', 'MemAvailable:    3145728 kB', 'Buffers: 1 kB']
class Rd:
    def __init__(s, lines): s.lines = list(lines)
def call(w, sig, v):
    if 'FileReader;-><init>' in sig: w.opened = v[1]; return None
    if 'BufferedReader;-><init>' in sig: w.rd = Rd(w.mem); return None
    if 'BufferedReader;->readLine' in sig: return w.rd.lines.pop(0) if w.rd.lines else None
    if 'BufferedReader;->close' in sig: return None
    if 'String;->startsWith' in sig: return int(v[0].startswith(v[1]))
    if 'String;->replaceAll' in sig: return re.sub(v[1], v[2], v[0])
    if 'Integer;->parseInt' in sig: return int(v[0])
    if 'ActivityThread;->currentApplication' in sig: return w.app
    if 'getSystemService' in sig: return 'am'
    if 'getPackageName' in sig: return 'com.lmc'
    if 'getHistoricalProcessExitReasons' in sig: w.q = (v[1], v[2], v[3]); return w.exits
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'toString' in sig and 'StringBuilder' not in sig: return str(v[0])
    if 'String;->concat' in sig: return v[0] + v[1]
    if 'Lacquire;->lg(' in sig: w.logs.append(v[0]); return None
    return base(w, sig, v)
g['call'] = call
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
w = World({}); w.mem = MEMINFO; run(w, 'mem259', ['shot'])
check('mem: MemAvailable 3145728 kB -> 3072 MB', w.opened == '/proc/meminfo' and w.logs == ['X96_259 MEM at shot: avail=3072 MB'])
w = World({}); w.mem = ['MemTotal: 1 kB']; run(w, 'mem259', ['shot']); check('no MemAvailable line: 0 MB logged, no error', w.logs == ['X96_259 MEM at shot: avail=0 MB'])
w = World({}); w.app = 'app'; w.exits = ['ApplicationExitInfo(reason=3 (LOW_MEMORY) ...)', 'ApplicationExitInfo(reason=5 (CRASH_NATIVE) ...)']
run(w, 'exit259', []); run(w, 'exit259', [])
check('exit reasons: last 3 asked for this package, each logged, once per app start',
      w.q == ('com.lmc', 0, 3) and w.logs == ['X96_259 LAST EXIT #0 ApplicationExitInfo(reason=3 (LOW_MEMORY) ...)', 'X96_259 LAST EXIT #1 ApplicationExitInfo(reason=5 (CRASH_NATIVE) ...)'])
w = World({}); w.app = None; w.exits = []; run(w, 'exit259', []); check('no application context: nothing, no error', w.logs == [])
print(n, 'X96_259 checks PASS')
