#!/usr/bin/env python3
"""X96_264 tests: spare264, frame cut, obsolete code removed.
(harness from X96_262) Host execution of X96_262 on the Dalvik interpreter of test_200.py: frames-held tracking (hold262 / live262),
wait262 (wait for the previous shot instead of cutting frames), fi -> wait262 -> fiL262 order, the frame cut now opt-in
(cap260), prev262 / dump262 (logcat of a run that ended by itself).  Usage: python3 test_262.py [classes5_262.dex]"""
import sys
from pathlib import Path
here = Path(__file__).resolve().parent
src = (here / 'test_200.py').read_text().split('# ---------------- X96_199')[0]
src = src.replace("steps < 10000", "steps < 100000")
src = src.replace("        elif op == 'check-cast': pass\n", "        elif op == 'check-cast': pass\n        elif op == 'long-to-int': R[r[0]] = int(R[r[1]])\n", 1)
src = src.replace("        elif op == 'check-cast': pass\n",
    "        elif op == 'check-cast': pass\n"
    "        elif op == 'move-exception': R[r[0]] = 'EXC'\n"
    "        elif op == 'new-array': R[r[0]] = [None] * R[r[1]]\n"
    "        elif op == 'aput-object': R[r[1]][R[r[2]]] = R[r[0]]\n"
    "        elif op == 'div-long': R[r[0]] = R[r[1]] // R[r[2]]\n"
    "        elif op == 'mul-int/lit8': R[r[0]] = R[r[1]] * int(a.split(', ')[2])\n")
src = src.replace("else {} if 'ConcurrentHashMap' in a else object()", "else {} if 'ConcurrentHashMap' in a else [] if 'ConcurrentLinkedQueue' in a else object()")
g = {'__file__': str(here / 'test_200.py'), '__name__': 't262', 'Prw': type('Prw', (), {})}
sys.argv = [sys.argv[0], sys.argv[1] if len(sys.argv) > 1 else str(here / 'classes5_264.dex')]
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

class Png:
    def __init__(s, ts): s.ts, s.closed = ts, False
_c262 = call
def call(w, sig, v):
    if 'Lpng;->close' in sig: v[0].closed = True; w.closed.append(v[0]); return None
    if 'Image;->close' in sig: v[0].closed = True; w.closed.append(v[0]); return None
    if 'Integer;->valueOf' in sig: return G_Integer(v[0])
    if 'Lacquire;->he()' in sig: return int(w.he)
    return _c262(w, sig, v)
G_Integer = g['Integer']; G_Long = g['Long']
g['call'] = call

n = 0
def check(d, c):
    global n; assert c, d; n += 1; print('PASS', d)
code = {k: v[3] for k, v in METHODS.items()}
def wsp(he=True, plan=20, q=3, pend=1, markers=()):
    w = world(markers); w.he = he; w.closed = []; gen = object()
    w.props.update({'X96GEN150': gen, 'X96PSZ': G_Long(plan), 'X96Q': [Png(i) for i in range(q)], 'X96PENDING150': [Image(100 + i) for i in range(pend)], 'X96N': G_Integer(5)})
    return w, gen
w, gen = wsp()
for k in range(19): run(w, 'spare264', [gen])
check('HDR+e: frames 1..19 of a 20-frame plan taken -> nothing released yet', w.closed == [] and int(w.props['X96TAKEN264']) == 19 and int(w.props['X96N']) == 5)
run(w, 'spare264', [gen])
check('20th frame taken -> 3 queued spares + 1 unmatched frame closed, paced captures stopped, one log line',
      len(w.closed) == 4 and w.props['X96Q'] == [] and w.props['X96PENDING150'] == [] and int(w.props['X96N']) == 0
      and w.logs == ['X96_264 SPARE GCam took all 20 planned frames: 4 unused 50 MP frame(s) released now, paced captures stopped'])
w.props['X96Q'].append(Png(9)); run(w, 'spare264', [gen]); check('a later take (count 21) does not release again', w.closed.__len__() == 4 and len(w.logs) == 1)
w, gen = wsp(he=False)
for k in range(25): run(w, 'spare264', [gen])
check('ZSL: never released by plan count (GCam ZSL count differs from the plan)', w.closed == [] and w.logs == [])
w, gen = wsp()
for k in range(20): run(w, 'spare264', [object()])
check('frames from another (older) burst generation are not counted', w.closed == [] and 'X96TAKEN264' not in w.props)
w, gen = wsp(markers={'x96_spare264_off.txt'})
for k in range(20): run(w, 'spare264', [gen])
check('x96_spare264_off.txt: off', w.closed == [])
w, gen = wsp(); w.props.pop('X96PSZ')
for k in range(20): run(w, 'spare264', [gen])
check('no plan size known: nothing released', w.closed == [])
check('next150 calls spare264 only on frames from the current burst (take150 path)',
      [a.split('->')[1].split('(')[0] for op, a in code['next150'].values() if op.startswith('invoke') and ('spare264' in a or 'take150' in a or 'prevTake223' in a)] == ['prevTake223', 'take150', 'spare264'])
check('clear150 resets the take count (X96TAKEN264) at every burst reset', any("'X96TAKEN264'" in a for op, a in code['clear150'].values()))
for mem, want in ((4000, 30), (3254, 30), (2900, 12), (1800, 8)):
    w = world(mem=mem); assert run(w, 'cap260', [30]) == want, mem
check('HDR+e frame cut unchanged from 263 (4000 / 3254 MB: 30, 2900: 12, 1800: 8)', True)
w = world({'x96_framecut263_off.txt'}, mem=1800); check('x96_framecut263_off.txt: 30 kept', run(w, 'cap260', [30]) == 30)
gone = ('warm257', 'wait260', 'wait262', 'hold262', 'live262', 'alive262', 'dump262', 'prev262', 'fiL262')
check('obsolete methods are gone from the DEX: ' + ', '.join(gone), not any(k in METHODS for k in gone))
check('fi() is the locked fire150 again (no wait, no wrapper)', not any('wait26' in a or 'fiL262' in a for op, a in code['fi'].values()))
check('drain150 / exit259 no longer call removed methods', not any('hold262' in a for op, a in code['drain150'].values()) and not any('prev262' in a for op, a in code['exit259'].values()))
import re
dexb = open(sys.argv[1], 'rb').read()
retired = ['x96_sabreforcequad217_on', 'x96_bento_ersr201_on', 'x96_tcr_legacy182', 'x96_pace199_off', 'x96_pace154', 'x96_pace16.', 'x96_hdrpace155',
           'x96_ersrpace156', 'x96_telepace157', 'x96_trim156', 'x96_bracket156', 'x96_telebracket158', 'x96_telexp157', 'x96_exp153', 'x96_tone153',
           'x96_noise153', 'x96_zslplan186_off', 'x96_grmeter187_off', 'x96_still_af156', 'x96_tele_af159', 'x96_ersr_ev_on215', 'x96_gr_exp173',
           'x96_exif162', 'x96_portrait163', 'x96_clamp_probe', 'x96_meta_hdr', 'x96_meta_legacy', 'x96_warm257', 'x96_wait262', 'x96_prevlog262', 'x96_memguard260']
left = [m for m in retired if m.encode() in dexb]
check('no retired marker name is left in the DEX (%d checked)' % len(retired), left == [])
print(n, 'X96_264 checks PASS')
