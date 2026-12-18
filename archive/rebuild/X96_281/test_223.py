#!/usr/bin/env python3
"""Host execution of the X96_223 bytecode (keep223 / clear150 / begin150 / cls223 / prevTake223 / next150).
Uses the small Dalvik interpreter of test_pace199 (t223_base.py). Usage: python3 test_223.py classes5_223.dex"""
import sys
exec(open(__file__.replace('test_223.py', 't223_base.py')).read())

class Png:
    def __init__(s, ts): s.ts, s.closed = ts, False
    def __repr__(s): return 'Png(%d)' % s.ts
class Prw:
    def __init__(s, ts): s.ts = ts
NOW_NS = [0]
_base = call
def call(w, sig, v):
    if 'elapsedRealtimeNanos' in sig: return NOW_NS[0]
    if 'Lpng;->close' in sig: v[0].closed = True; w.closed.append(v[0]); return None
    if 'Lpng;->d()' in sig: return v[0].ts
    if 'Lprw;->d()' in sig: return v[0].ts
    if 'ConcurrentLinkedQueue;-><init>' in sig: return None
    if 'ConcurrentLinkedQueue;->offer' in sig: v[0].append(v[1]); return 1
    if 'ConcurrentLinkedQueue;->size' in sig: return len(v[0])
    if 'ConcurrentLinkedQueue;->poll' in sig: return v[0].pop(0) if v[0] else None
    if 'Object;-><init>' in sig: return None
    if 'Boolean;->valueOf' in sig: return bool(v[0])
    if 'Ljava/lang/Long;->valueOf' in sig: return Long(v[0])
    return _base(w, sig, v)

def W(props, markers=()):
    w = World(props, markers=set(markers)); w.closed, w.mapped, w.mode, w.on50 = [], [], 3, True; return w
n = 0
def check(desc, c):
    global n; assert c, desc; n += 1; print('PASS', desc)

# --- keep223: ultra + 2 oldest regular kept, rest closed; KEEP flag; keys moved
u, r1, r2, r3 = Png(100), Png(200), Png(300), Png(400)
w = W({'X96Q': [u, r1, r2, r3], 'X96USET189': {100: 1}, 'X96BT223': Long(1000), 'X96FIRETS189': Long(150)})
run(w, 'keep223', [])
check('keep223 keeps ultra + 2 regular in order', w.props.get('X96PQ223') == [u, r1, r2])
check('keep223 closes the 3rd regular', w.closed == [r3] and r3.closed and not u.closed)
check('keep223 moves start / fire / ultra set, sets KEEP', int(w.props['X96PBT223']) == 1000 and int(w.props['X96PF223']) == 150 and w.props['X96PU223'] == {100: 1} and 'X96KEEP223' in w.props)
check('keep223 logs', any('X96_223 KEEP 3 unused' in l for l in w.logs))
# clear150 right after: KEEP consumed, previous store survives, current keys gone
run(w, 'clear150', [])
check('clear150 after keep: previous store kept, flag + start time removed', w.props.get('X96PQ223') == [u, r1, r2] and 'X96KEEP223' not in w.props and 'X96BT223' not in w.props and 'X96Q' not in w.props)
# a plain reset (no KEEP): previous store closed
run(w, 'clear150', [])
check('reset closes the previous store', 'X96PQ223' not in w.props and u.closed and r1.closed and r2.closed and 'X96PBT223' not in w.props and 'X96PU223' not in w.props)

# --- keep223 variants
a, b = Png(1), Png(2)
w = W({'X96Q': [a, b], 'X96USET189': {1: 1}, 'X96UGIVEN189': Long(1), 'X96BT223': Long(5)})
run(w, 'keep223', [])
check('ultra already given: all regular, 2 kept, given flag moved', w.props['X96PQ223'] == [a, b] and int(w.props['X96PUG223']) == 1)
w = W({'X96Q': [Png(1)], 'X96BT223': Long(5)}, markers={'x96_keep223_off.txt'})
run(w, 'keep223', []); check('off marker: nothing kept', 'X96PQ223' not in w.props and 'X96KEEP223' not in w.props)
w = W({'X96Q': [], 'X96BT223': Long(5)})
run(w, 'keep223', []); check('empty queue: nothing kept, no flag', 'X96PQ223' not in w.props and 'X96KEEP223' not in w.props)
w = W({'X96Q': [Png(1)]})
run(w, 'keep223', []); check('generation without start time (pre-223 / reset): nothing kept', 'X96PQ223' not in w.props)
old = Png(9)
w = W({'X96PQ223': [old], 'X96PBT223': Long(1), 'X96Q': [], 'X96BT223': Long(5)})
run(w, 'keep223', []); check('older previous store closed first', old.closed and 'X96PQ223' not in w.props)

# --- begin150: keep, clear, new generation, start time
u, r1 = Png(100), Png(200)
w = W({'X96Q': [u, r1], 'X96USET189': {100: 1}, 'X96BT223': Long(1000), 'X96FIRETS189': Long(150), 'X96GEN150': object()})
NOW_NS[0] = 7000
run(w, 'begin150', [])
check('begin150: previous store from the ending shot', w.props.get('X96PQ223') == [u, r1] and int(w.props['X96PBT223']) == 1000)
check('begin150: new empty queue, new start time', w.props.get('X96Q') == [] and int(w.props['X96BT223']) == 7000 and 'X96KEEP223' not in w.props)

# --- cls223
def cls(props, ts):
    return run(W(props), 'cls223', [Prw(ts)])
P = {'X96PQ223': [Png(1)], 'X96PBT223': Long(10_000_000_000), 'X96BT223': Long(18_000_000_000)}
check('cls: older than new start - 3.5 s -> previous', cls(P, 14_400_000_000) == 1)
check('cls: older than midpoint -> previous', cls(dict(P, X96BT223=Long(13_000_000_000)), 11_400_000_000) == 1)
check('cls: new ring frame 1 s before new start -> current', cls(P, 17_000_000_000) == 0)
check('cls: 3 s before new start, after midpoint -> current', cls(P, 15_000_000_000) == 0)
check('cls: post-shutter of new shot -> current', cls(P, 18_500_000_000) == 0)
check('cls: no previous store -> current', cls({'X96PBT223': Long(1), 'X96BT223': Long(2)}, 0) == 0)
check('cls: previous store but no new start (after reset) -> current', cls({'X96PQ223': [Png(1)], 'X96PBT223': Long(1)}, 0) == 0)
# log 4567e270 shot 3 -> 4: starts ~79887.20 s / ~79894.95 s
L = {'X96PQ223': [Png(1)], 'X96PBT223': Long(79887_200_000_000), 'X96BT223': Long(79894_950_000_000)}
check('log: shot 3 ring frame 79886.778 -> previous', cls(L, 79886_778_087_594) == 1)
check('log: shot 3 post-shutter 79890.787 / 79890.840 -> previous', cls(L, 79890_787_225_305) == 1 and cls(L, 79890_840_593_225) == 1)
check('log: shot 4 ring 79894.909 .. 79894.442 -> current', all(cls(L, t) == 0 for t in (79894_909_032_802, 79894_442_409_885)))
check('log: shot 4 post-shutter 79895.075 -> current', cls(L, 79895_075_683_844) == 0)

# --- prevTake223 / next150 on the previous store
u, r1, r2 = Png(79887_709_550_624), Png(79887_762_906_169), Png(79887_796_236_169)
cur = [Png(79895_442_051_924), Png(79895_475_381_924)]
props = dict(L, X96PQ223=[u, r1, r2], X96PU223={u.ts: 1}, X96PF223=Long(79887_700_000_000), X96Q=list(cur))
w = W(props)
g1 = run(w, 'next150', [Prw(79886_778_087_594)])
check('late ring request of shot 3 -> its own oldest regular frame', g1 is r1 and w.mapped[-1][1] is r1)
g2 = run(w, 'next150', [Prw(79890_787_225_305)])
check('late post-shutter request -> its Bento ultrashort frame', g2 is u and 'X96PUG223' in w.props)
g3 = run(w, 'next150', [Prw(79890_840_593_225)])
check('next post-shutter request (ultra given) -> regular frame', g3 is r2)
g4 = run(w, 'next150', [Prw(79886_700_000_000)])
check('previous store empty -> None at once, no wait', not g4 and w.sleeps == 0 and any('none of its frames left' in l for l in w.logs))
check('new shot queue untouched', w.props['X96Q'] == cur and not any(c.closed for c in cur))
check('no NO_MATCH for previous-shot requests', not any('NO_MATCH' in l for l in w.logs))
# current request with a previous store present goes to the normal path (here: no generation -> NO_MATCH, no wait)
w = W(dict(props, X96PQ223=[Png(5)]))
check('current-shot request skips the previous store', run(w, 'next150', [Prw(79894_909_032_802)]) in (None, 0) and w.props['X96PQ223'][0].ts == 5 and any('NO_MATCH' in l for l in w.logs))
print(n, 'X96_223 checks PASS')
