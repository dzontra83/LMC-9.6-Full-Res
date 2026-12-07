#!/usr/bin/env python3
"""Host execution of X96_258 dump258 / install258 / LX96Ueh258 (crash + freeze diagnostics) on the Dalvik interpreter
of test_200.py. Usage: python3 test_258.py [classes5_258.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'new-array': R[r[0]] = [None] * R[r[1]]\n"
    "        elif op == 'aput-object': R[r[1]][R[r[2]]] = R[r[0]]\n"
    "        elif op == 'iput-object': setattr(R[r[1]], a.split('->')[1].split(':')[0], R[r[0]])\n"
    "        elif op == 'move-exception': R[r[0]] = 'EXC'\n")
src = src.replace("'Landroid/hardware/camera2/CaptureRequest;': True}[t])", "'Landroid/hardware/camera2/CaptureRequest;': True, 'LX96Ueh258;': isinstance(o, Ueh)}[t])")
g = {'__file__': str(here / 'test_200.py'), '__name__': 't258', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_258.dex')]
class Ueh: pass
g['Ueh'] = Ueh
src = src.replace("R[r[0]] = [] if 'StringBuilder' in a else {} if 'ConcurrentHashMap' in a else object()",
                  "R[r[0]] = [] if 'StringBuilder' in a else {} if 'ConcurrentHashMap' in a else Ueh() if 'LX96Ueh258;' in a else object()")
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, base, METHODS = g['run'], g['World'], g['call'], g['METHODS']
class Proc:
    def __init__(s, lines): s.lines = list(lines); s.destroyed = False
class Prev:
    def __init__(s): s.got = []
def call(w, sig, v):
    if 'LX96Ueh258;-><init>' in sig: v[0].prev = v[1]; return None
    if 'Runtime;->getRuntime' in sig: return 'rt'
    if 'Runtime;->exec' in sig: w.cmd = list(v[1]); w.execs += 1; return Proc(w.lc)
    if 'Process;->getInputStream' in sig: return v[0]
    if 'InputStreamReader;-><init>' in sig or 'BufferedReader;-><init>' in sig: w.reader = w.reader or None; return None
    if 'BufferedReader;->readLine' in sig: p = w.proc_now; return p.lines.pop(0) if p.lines else None
    if 'BufferedReader;->close' in sig: return None
    if 'Process;->destroy' in sig: return None
    if 'currentTimeMillis' in sig: return w.now
    if 'Long;->valueOf' in sig: return g['Long'](v[0])
    if 'getDefaultUncaughtExceptionHandler' in sig: return w.ueh
    if 'setDefaultUncaughtExceptionHandler' in sig: w.ueh = v[0]; w.sets += 1; return None
    if 'Thread;->getName' in sig: return 'main'
    if 'getStackTraceString' in sig: return 'java.lang.IllegalStateException: boom\n\tat x.y(z)'
    if 'UncaughtExceptionHandler;->uncaughtException' in sig: v[0].got.append(v[2]); return None
    if 'Object;-><init>' in sig: return None
    if 'toString' in sig and 'StringBuilder' not in sig: return str(v[0])
    if 'String;->concat' in sig: return v[0] + v[1]
    if 'Lacquire;->lg(' in sig: w.logs.append(v[0].replace('\\n', '\n')); return None   # disassembly escapes newlines
    return base(w, sig, v)
g['call'] = call
# Proc returned by exec must be the one read: wire readLine to the last exec'd process
_orig = call
def call2(w, sig, v):
    r = _orig(w, sig, v)
    if 'Runtime;->exec' in sig: w.proc_now = r
    return r
g['call'] = call2
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
def world(markers=()):
    w = World({}, markers=set(markers)); w.execs = 0; w.lc = ['12-07 16:36 E CameraDevice: error 1', 'line two']; w.now = 100_000
    w.reader = None; w.ueh = Prev(); w.sets = 0; return w
w = world(); run(w, 'dump258', ['capture failed, reason 0 (ERROR)', 0])
check('dump: logcat -d -t 400 -v threadtime with the X96 tag silenced, lines into one x96.txt entry',
      w.execs == 1 and w.cmd == ['logcat', '-d', '-t', '400', '-v', 'threadtime', 'X96:S'] and len(w.logs) == 1
      and w.logs[0].startswith('X96_258 LOGCAT (capture failed, reason 0 (ERROR);') and 'CameraDevice: error 1\nline two\n' in w.logs[0])
w.now += 3000; run(w, 'dump258', ['no 50 MP frame in 3 s', 0]); check('second dump within 5 s skipped', w.execs == 1)
w.now += 3000; run(w, 'dump258', ['no 50 MP frame in 3 s', 0]); check('after 5 s dumped again', w.execs == 2)
w.now += 100; run(w, 'dump258', ['crash', 1]); check('forced (crash) dump ignores the 5 s limit', w.execs == 3)
w2 = world(markers={'x96_logcat258_off.txt'}); run(w2, 'dump258', ['crash', 1]); check('off marker: no logcat', w2.execs == 0 and w2.logs == [])
w3 = world(); prev = w3.ueh; run(w3, 'install258', []); h = w3.ueh
check('install: default handler wrapped, previous kept, logged', isinstance(h, Ueh) and h.prev is prev and w3.sets == 1 and any('X96_258 crash handler installed' in l for l in w3.logs))
run(w3, 'install258', []); check('install again: not wrapped twice', w3.sets == 1)
w3.logs.clear(); run(w3, 'LX96Ueh258;->uncaughtException(Ljava/lang/Thread;Ljava/lang/Throwable;)V', [h, 'thread', 'EXC'])
check('crash: thread + stack logged, logcat dumped, then the previous handler gets the same exception',
      any(l.startswith('X96_258 CRASH thread=main\njava.lang.IllegalStateException: boom') for l in w3.logs) and w3.execs == 1 and prev.got == ['EXC'])
print(n, 'X96_258 checks PASS')
