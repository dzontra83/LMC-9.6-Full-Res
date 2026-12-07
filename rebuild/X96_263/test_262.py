#!/usr/bin/env python3
"""Host execution of X96_262 on the Dalvik interpreter of test_200.py: frames-held tracking (hold262 / live262),
wait262 (wait for the previous shot instead of cutting frames), fi -> wait262 -> fiL262 order, the frame cut now opt-in
(cap260), prev262 / dump262 (logcat of a run that ended by itself).  Usage: python3 test_262.py [classes5_262.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("steps < 10000", "steps < 100000")
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'move-exception': R[r[0]] = 'EXC'\n"
    "        elif op == 'new-array': R[r[0]] = [None] * R[r[1]]\n"
    "        elif op == 'aput-object': R[r[1]][R[r[2]]] = R[r[0]]\n"
    "        elif op == 'div-long': R[r[0]] = R[r[1]] // R[r[2]]\n"
    "        elif op == 'mul-int/lit8': R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n")
src = src.replace("else {} if 'ConcurrentHashMap' in a else object()", "else {} if 'ConcurrentHashMap' in a else [] if 'ConcurrentLinkedQueue' in a else object()")
g = {'__file__': str(here / 'test_200.py'), '__name__': 't262', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_262.dex')]
exec(compile(src, 'test_200_core', 'exec'), g)
run, World, base, METHODS = g['run'], g['World'], g['call'], g['METHODS']
class Image:
    def __init__(s, ts): s.ts, s.closed = ts, False
class It:
    def __init__(s, q): s.q, s.items, s.i, s.cur = q, list(q), 0, None
class AEI:
    def __init__(s, reason, ts): s.reason, s.ts = reason, ts
class Proc: pass
def call(w, sig, v):
    if 'Lacquire;->alive262(' in sig and w.real_alive is False: return int(not v[0].closed)
    if 'Image;->getTimestamp' in sig: return v[0].ts
    if 'Lacquire;->memv260(' in sig: w.memq.append(None); return w.mem(w) if callable(w.mem) else w.mem
    if 'Lacquire;->fiL262(' in sig: w.order.append(('fiL262', w.sleeps)); return None
    if 'Lacquire;->on()' in sig: return int(w.on50)
    if 'Looper;->myLooper' in sig: return 'main' if w.main else 'bg'
    if 'Looper;->getMainLooper' in sig: return 'main'
    if 'Thread;->sleep' in sig:
        w.sleeps += 1
        for f in w.on_sleep: f(w)
        return None
    if 'ConcurrentLinkedQueue;-><init>' in sig: return None
    if 'ConcurrentLinkedQueue;->offer' in sig: v[0].append(v[1]); return 1
    if 'ConcurrentLinkedQueue;->iterator' in sig: return It(v[0])
    if 'Iterator;->hasNext' in sig and isinstance(v[0], It): return int(v[0].i < len(v[0].items))
    if 'Iterator;->next' in sig and isinstance(v[0], It): x = v[0].items[v[0].i]; v[0].i += 1; v[0].cur = x; return x
    if 'Iterator;->remove' in sig: v[0].q.remove(v[0].cur); return None
    if 'getReason' in sig: return v[0].reason
    if 'ApplicationExitInfo;->getTimestamp' in sig: return v[0].ts
    if 'Runtime;->getRuntime' in sig: return 'rt'
    if 'Runtime;->exec' in sig: w.exec_args = list(v[1]); p = Proc(); p.lines = list(w.lc_lines); return p
    if 'Process;->getInputStream' in sig: return v[0]
    if 'InputStreamReader;-><init>' in sig: return None
    if 'BufferedReader;-><init>' in sig: w.rd = w.exec_proc_lines = None; w._br = v[1]; return None
    if 'BufferedReader;->readLine' in sig: return w.lc_pending.pop(0) if w.lc_pending else None
    if 'BufferedReader;->close' in sig or 'Process;->destroy' in sig: return None
    if 'StringBuilder;->append' in sig: v[0].append(str(v[1])); return v[0]
    if 'String;->concat' in sig: return v[0] + v[1]
    return base(w, sig, v)
g['call'] = call
def world(markers=(), main=False, on=True, mem=1000):
    w = World({'X96S': object()}, markers=set(markers)); w.on50, w.main, w.mem, w.memq, w.order, w.on_sleep = on, main, mem, [], [], []
    w.real_alive = False; w.lc_lines = []; w.lc_pending = []; return w
n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
# hold / live
w = world(); imgs = [Image(i) for i in range(5)]
for im in imgs: run(w, 'hold262', [im])
check('hold262: frames remembered across calls', w.props['X96HELD262'] == imgs)
imgs[1].closed = imgs[3].closed = True
check('live262: closed frames counted out and forgotten', run(w, 'live262', []) == 3 and w.props['X96HELD262'] == [imgs[0], imgs[2], imgs[4]])
check('live262: nothing held yet -> 0', run(world(), 'live262', []) == 0)
# alive262 on a real (open) Image: getTimestamp works -> true (a closed one throws into the catch-all -> false)
w2 = world(); w2.real_alive = True; check('alive262: open Image -> true', run(w2, 'alive262', [Image(7)]) == 1)
# wait262
def shot(w, held):
    w.props['X96HELD262'] = [Image(i) for i in range(held)]
def release(after, k):
    def f(w):
        if w.sleeps == after:
            for im in w.props['X96HELD262'][:k]: im.closed = True
    return f
w = world(); shot(w, 20); w.on_sleep.append(release(37, 20)); run(w, 'wait262', [])
check('previous shot holds 20 frames, 1000 MB free: waits until it gives them back (3.7 s), then goes on',
      w.sleeps == 37 and w.logs == ['X96_262 waited 3700 ms for the previous shot: frames held 20 -> 0, avail 1000 -> 1000 MB (all planned frames kept)'])
w = world(); shot(w, 20); w.mem = lambda w: 1000 if w.sleeps < 12 else 3600; run(w, 'wait262', [])
check('frames still held but memory back above 3500 MB: stops waiting', w.sleeps == 12 and 'frames held 20 -> 20, avail 1000 -> 3600 MB' in w.logs[0])
w = world(); shot(w, 20); run(w, 'wait262', [])
check('frames never come back: gives up after 15 s and shoots with every planned frame', w.sleeps == 150 and w.logs[0].startswith('X96_262 waited 15000 ms'))
w = world(main=True); shot(w, 20); run(w, 'wait262', [])
check('on the main thread: at most 2 s (no ANR)', w.sleeps == 20 and w.logs[0].endswith(' main thread, max 2 s'))
w = world(); run(w, 'wait262', []); check('nothing held: no wait, no log', w.sleeps == 0 and w.logs == [])
w = world(mem=4000); shot(w, 20); run(w, 'wait262', []); check('enough free memory (4000 MB): no wait', w.sleeps == 0 and w.logs == [])
w = world(on=False); shot(w, 20); run(w, 'wait262', []); check('12 MP mode: no wait', w.sleeps == 0)
w = world(); shot(w, 20); w.props.pop('X96S'); run(w, 'wait262', []); check('no rear 50 MP session: no wait', w.sleeps == 0)
w = world({'x96_wait262_off.txt'}); shot(w, 20); run(w, 'wait262', []); check('x96_wait262_off.txt: no wait', w.sleeps == 0)
# fi: wait first, outside the lock, then the locked fire
w = world(); shot(w, 3); w.on_sleep.append(release(5, 3)); run(w, 'fi', ['a', 'b'])
check('fi(): waits for the previous shot, then calls the locked fire150 (fiL262)', w.order == [('fiL262', 5)])
import re
code = {k: v[3] for k, v in METHODS.items()}
check('fire150 itself no longer waits (no wait260 / wait262 inside the lock)', not any('wait26' in a for op, a in code['fire150'].values()))
# cap260: frame cut opt-in
w = world(mem=900); check('cap260: low memory, no marker: HDR+e frame count untouched (30 -> 30)', run(w, 'cap260', [30]) == 30 and w.logs == [])
w = world({'x96_framecut262_on.txt'}, mem=900); check('cap260 with x96_framecut262_on.txt: old cut (30 -> 8)', run(w, 'cap260', [30]) == 8)
# prev262 / dump262
w = world(); w.now = 1_000_000_000_000; w.lc_pending = ['l1', 'l2']
run(w, 'prev262', [AEI(1, w.now - 60_000), 0])
check('newest record EXIT_SELF a minute ago: logcat of this app from 8 s before that exit, X96 tag left out',
      w.exec_args == ['logcat', '-d', '-v', 'threadtime', '-t', '%d.000' % ((w.now - 68_000) // 1000), 'X96:S']
      and [l.replace('\\n', '\n') for l in w.logs] == ['X96_262 LOGCAT (previous run ended by itself or crashed, reason 1; this app from 8 s before, X96 tag left out):\nl1\nl2\n'])
for rs in (4, 5, 6):
    w = world(); w.now = 10**12; run(w, 'prev262', [AEI(rs, w.now - 1000), 0]); assert w.logs and 'reason %d' % rs in w.logs[0]
check('Java crash / native crash / ANR also dumped', True)
w = world(); w.now = 10**12; run(w, 'prev262', [AEI(3, w.now - 1000), 0]); check('low-memory kill: no dump (logcat says nothing about it)', w.logs == [])
w = world(); w.now = 10**12; run(w, 'prev262', [AEI(1, w.now - 200_000), 0]); check('older than 3 min: no dump', w.logs == [])
w = world(); w.now = 10**12; run(w, 'prev262', [AEI(5, w.now - 1000), 1]); check('not the newest record: no dump', w.logs == [])
w = world({'x96_logcat258_off.txt'}); w.now = 10**12; run(w, 'prev262', [AEI(5, w.now - 1000), 0]); check('x96_logcat258_off.txt: no dump', w.logs == [])
w = world(); w.now = 10**12; w.lc_pending = ['x'] * 2000; run(w, 'prev262', [AEI(1, w.now - 1000), 0]); check('at most 1500 lines', w.logs[0].replace('\\n', '\n').count('\nx') == 1500)
check('exit259 calls prev262 with the record and its index', any('prev262' in a for op, a in code['exit259'].values()))
check('drain150 remembers each accepted frame (hold262 before accept150)',
      [a.split('->')[1].split('(')[0] for op, a in code['drain150'].values() if op.startswith('invoke') and ('hold262' in a or 'accept150' in a)] == ['hold262', 'accept150'])
print(n, 'X96_262 checks PASS')
