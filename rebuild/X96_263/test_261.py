#!/usr/bin/env python3
"""Host execution of X96_261 on the Dalvik interpreter of test_200.py: warm257 opt-in (test_257 cases with the on marker),
crash261 (crash report copied once to Download/x96_crash_<pid>.pb) and exit259 calling crash261 per record.
Usage: python3 test_261.py [classes5_261.dex]"""
import re, sys
from pathlib import Path
here = Path(__file__).resolve().parent
dexp = sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_261.dex')
# part 1: the 257 cases, now with Download/x96_warm257_on.txt present; without it nothing is sent
t = (here / 'test_257.py').read_text()
t = t.replace("markers=set(markers)", "markers=set(markers) | ({'x96_warm257_on.txt'} - set(NOON))", 1)
t = t.replace("def world(cam='3', on=True, markers=(), extra=None):", "NOON = set()\ndef world(cam='3', on=True, markers=(), extra=None):", 1)
t = t.replace("w3, _ = world(markers={'x96_warm257_off.txt'})", "NOON = {'x96_warm257_on.txt'}; w3, _ = world(); NOON = set()", 1)
t = t.replace("check('off marker: nothing sent'", "check('X96_261: no x96_warm257_on.txt (default): nothing sent'", 1)
t = t.replace("print(n, 'X96_257 checks PASS')", "print(n, 'X96_257 checks PASS (261 opt-in)')")
assert t.count('NOON') == 4, t.count('NOON')
sys.argv = [sys.argv[0], dexp]
exec(compile(t, 'test_257_on', 'exec'), {'__file__': str(here / 'test_257.py'), '__name__': 't257'})
# part 2: crash261 / exit259
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'move-exception': R[r[0]] = 'EXC'\n"
    "        elif op == 'new-array': R[r[0]] = bytearray(R[r[1]])\n"
    "        elif op == 'add-int/2addr': R[r[0]] = R[r[0]] + R[r[1]]\n")
src = src.replace("else {} if 'ConcurrentHashMap' in a else object()", "else {} if ('ConcurrentHashMap' in a or 'Ljava/io/File' in a) else object()")
g = {'__file__': str(here / 'test_200.py'), '__name__': 't261', 'Prw': type('Prw', (), {})}
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, base = g['run'], g['World'], g['call']
class Info:
    def __init__(s, reason, pid, data): s.reason, s.pid, s.data = reason, pid, data
    def __str__(s): return 'ApplicationExitInfo(pid=%d reason=%d)' % (s.pid, s.reason)
class Ins:
    def __init__(s, data, chunk=7): s.d, s.c, s.closed = bytes(data), chunk, False
class Fos:
    def __init__(s, path): s.path, s.buf, s.closed = path, bytearray(), False
def call(w, sig, v):
    if 'Environment;->getExternalStoragePublicDirectory' in sig: return '/sdcard/' + v[0]
    if 'File;-><init>' in sig: v[0]['path'] = v[1] + '/' + v[2]; return None
    if 'File;->exists' in sig: return int(v[0]['path'] in w.files)
    if 'getReason' in sig: return v[0].reason
    if 'ApplicationExitInfo;->getTimestamp' in sig: return -10**9   # X96_262 prev262: old record, no logcat dump
    if 'getPid' in sig: return v[0].pid
    if 'getTraceInputStream' in sig:
        w.asked.append(v[0].pid); return Ins(v[0].data) if v[0].data is not None else None
    if 'FileOutputStream;-><init>' in sig: f = Fos(v[1]['path']); w.fos.append(f); v[0]['fos'] = f; return None
    if 'InputStream;->read' in sig:
        s = v[0]; k = min(s.c, len(v[1]), len(s.d))
        if k == 0: return -1
        v[1][:k] = s.d[:k]; s.d = s.d[k:]; return k
    if 'FileOutputStream;->write' in sig:
        f = v[0]['fos']
        if w.wfail: raise IOError('disk full')
        f.buf += bytes(v[1][v[2]:v[2] + v[3]]); return None
    if 'InputStream;->close' in sig: v[0].closed = True; return None
    if 'FileOutputStream;->close' in sig: v[0]['fos'].closed = True; w.files[v[0]['fos'].path] = bytes(v[0]['fos'].buf); return None
    if 'ActivityThread;->currentApplication' in sig: return w.app
    if 'getSystemService' in sig: return 'am'
    if 'getPackageName' in sig: return 'com.lmc'
    if 'getHistoricalProcessExitReasons' in sig: return w.exits
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'toString' in sig and 'StringBuilder' not in sig: return str(v[0])
    if 'String;->concat' in sig: return v[0] + v[1]
    if 'Lacquire;->lg(' in sig: w.logs.append(v[0]); return None
    return base(w, sig, v)
g['call'] = call
_ni = g.get('new_instance')
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
def world(markers=()):
    w = World({}, markers=set(markers)); w.files, w.asked, w.fos, w.wfail, w.app = {}, [], [], False, 'app'; return w
TOMB = bytes(range(256)) * 3 + b'tail'
w = world(); run(w, 'crash261', [Info(5, 18759, TOMB)])
check('native crash: report copied whole to Download/x96_crash_18759.pb, both streams closed, logged with size',
      w.files.get('/sdcard/Download/x96_crash_18759.pb') == TOMB and w.fos[0].closed
      and w.logs == ['X96_261 saved crash report Download/x96_crash_18759.pb (%d bytes, reason 5)' % len(TOMB)])
run(w, 'crash261', [Info(5, 18759, TOMB)]); check('same record again (next app start): file exists, not copied again', len(w.fos) == 1 and w.asked == [18759])
w = world(); run(w, 'crash261', [Info(6, 77, b'anr text')]); check('ANR (6) saved too', w.files.get('/sdcard/Download/x96_crash_77.pb') == b'anr text')
w = world(); run(w, 'crash261', [Info(4, 78, b'java')]); check('Java crash (4) saved too', w.files.get('/sdcard/Download/x96_crash_78.pb') == b'java')
w = world()
for r in (1, 3, 10, 13): run(w, 'crash261', [Info(r, 90 + r, b'x')])
check('exit self / low memory / user / other: nothing asked, nothing written, nothing logged', w.asked == [] and w.files == {} and w.logs == [])
w = world(); run(w, 'crash261', [Info(5, 79, None)]); check('no report kept by Android: one log line, no file', w.files == {} and w.logs == ['X96_261 no crash report kept by Android for this record'])
w = world({'x96_logcat258_off.txt'}); run(w, 'crash261', [Info(5, 80, b'x')]); check('x96_logcat258_off.txt: off', w.asked == [] and w.files == {})
# a thrown write error goes to the catch-all handler (the interpreter does not model throws; tyck checks the try range)
w = world(); w.exits = [Info(5, 18759, b'T1'), Info(1, 13377, None), Info(3, 19268, None)]; run(w, 'exit259', [])
check('exit259: each record logged, crash record saved, others left alone',
      [l[:20] for l in w.logs[:1]] == ['X96_259 LAST EXIT #0'] and w.files == {'/sdcard/Download/x96_crash_18759.pb': b'T1'}
      and w.asked == [18759] and sum(l.startswith('X96_259 LAST EXIT #') for l in w.logs) == 3)
print(n, 'X96_261 crash261 checks PASS')
