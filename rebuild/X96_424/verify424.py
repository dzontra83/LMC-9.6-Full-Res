"""Host check for X96_424: runs balET254 / balISO254 (from pc 0, with balET212 / balISO212 returning the given ZSL
ET / ISO) in a tiny interpreter, and checks the Experimental menu now has 5 items with x96_main424_off.txt.
Usage: python3 verify424.py classes5.dex [423_classes5.dex] - with the 423 dex every case without a 424 log must give
exactly the 423 result."""
import sys, re
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])


def run(mi, ET, ISO, props, flags=(), zslframes=0, hdre=0):
    prog = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
    order = sorted(prog); nxt = dict(zip(order, order[1:]))
    r = {12: ET, 14: ISO, 15: hdre}; pc = 0; last = None; logs = []
    while True:
        op, arg = prog[pc]
        regs = [int(x) for x in re.findall(r'v(\d+)', arg)]
        tgt = re.search(r'-> (\d+)', arg)
        if op.startswith('if-'):
            a = r[regs[0]]; b = r[regs[1]] if len(regs) > 1 else 0
            if op in ('if-eqz', 'if-nez') and not isinstance(a, (int, bool)): a = 0 if a is None else 1
            c = {'eqz': a == 0, 'nez': a != 0, 'lez': a <= 0, 'gez': a >= 0, 'gtz': a > 0, 'ltz': a < 0,
                 'le': a <= b, 'gt': a > b, 'ne': a != b, 'eq': a == b, 'ge': a >= b, 'lt': a < b}[op.split('-')[1]]
            pc = int(tgt.group(1)) if c else nxt[pc]; continue
        if op.startswith('goto'): pc = int(tgt.group(1)); continue
        if op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op.startswith('const'): r[regs[0]] = int(arg.split(',')[1])
        elif op.startswith('invoke'):
            if 'getProperties' in arg: last = 'PROPS'
            elif 'balET212' in arg: last = ET
            elif 'balISO212' in arg: last = ISO
            elif 'Map;->get' in arg: last = props.get(r[regs[1]])
            elif 'equals' in arg: last = int(r[regs[0]] == r[regs[1]])
            elif 'flag154' in arg: last = int(r[regs[0]] in flags)
            elif 'setZSLFrames' in arg: last = zslframes
            elif 'intValue' in arg or 'longValue' in arg: last = r[regs[0]]
            elif '->lg' in arg: logs.append(r[regs[0]]); last = None
            elif 'StringBuilder' in arg: last = None
            else: raise Exception(arg)
        elif op.startswith('move-result'): r[regs[0]] = last
        elif op in ('check-cast', 'new-instance'): pass
        elif op == 'instance-of': r[regs[0]] = int(r[regs[1]] is not None)
        elif op == 'cmp-long': a, b = r[regs[1]], r[regs[2]]; r[regs[0]] = (a > b) - (a < b)
        elif op in ('move-wide', 'move', 'int-to-long', 'long-to-int'): r[regs[0]] = r[regs[1]]
        elif op == 'mul-long': r[regs[0]] = r[regs[1]] * r[regs[2]]
        elif op == 'div-long': r[regs[0]] = r[regs[1]] // r[regs[2]]
        elif op == 'mul-long/2addr': r[regs[0]] = r[regs[0]] * r[regs[1]]
        elif op == 'div-long/2addr': r[regs[0]] = r[regs[0]] // r[regs[1]]
        elif op == 'return-wide': return r[regs[0]], logs
        elif op == 'return': return r[regs[0]], logs
        else: raise Exception(op)
        pc = nxt[pc]


ETM = [m for m in d.code if d.dis(m).startswith('# Lacquire;->balET254')][0]
ISM = [m for m in d.code if d.dis(m).startswith('# Lacquire;->balISO254')][0]
P = lambda i, **x: dict({'X96ID': i, 'X96VET': 33333333, 'X96VISO': 400}, **x)
cases = [
    # name, ZSL ET / ISO from 212 (= GCam plan), props, kw, expected (ET, ISO), 424 log expected
    ('main dawn 08:27 (26.6 ms ISO 738)', 26642674, 738, P('3'), {}, (49155733, 400), True),
    ('main dawn VF (30 ms ISO 472)',      29999993, 472, P('3'), {}, (35399991, 400), True),
    ('main darker (30 ms ISO 1500)',      30000000, 1500, P('3'), {}, (66666667, 674), True),
    ('main very dark (30 ms ISO 3000)',   30000000, 3000, P('3'), {}, (66666667, 1349), True),
    ('main ISO 380 at 1/30 (no change)',  20000000, 633, P('3'), {}, (33333333, 379), False),
    ('main daylight',                     1364739, 50, P('3'), {}, (1364739, 50), False),
    ('main 209 already long (100 ms)',    100000000, 1600, P('3'), {}, (100000000, 1600), True),  # cap raised, 283 keeps 100 ms
    ('main off marker',                   26642674, 738, P('3'), {'flags': ('x96_main424_off.txt',)}, (33333333, 589), False),
    ('main manual',                       26642674, 738, P('3', X96MANUALNS=1), {}, (26642674, 738), False),
    ('UW dawn (unchanged 283)',           26642674, 738, P('4'), {}, (33333333, 589), False),
    ('tele dawn, 1st shot 368 (unchanged)', 26642674, 738, P('5'), {}, (26642674, 738), False),
    ('main HDR+e (unchanged)',            26642674, 738, P('3'), {'hdre': 1}, (26642674, 738), False),
]
bad = 0
for name, ET, ISO, pr, kw, exp, logexp in cases:
    (e, le), (i, _) = run(ETM, ET, ISO, pr, **kw), run(ISM, ET, ISO, pr, **kw)
    got = (e, i); has = any(isinstance(x, str) and x.startswith('X96_424') for x in le)
    ok = got == exp and has == logexp and abs(e * i - ET * ISO) <= max(e, ET)
    bad += not ok
    print('%-36s -> ET %9d ISO %4d  log424=%-5s %s' % (name, e, i, has, 'ok' if ok else 'EXPECTED %s log=%s' % (exp, logexp)))
# Experimental menu
m1 = [m for m in d.code if d.dis(m).startswith('# LX96E;->onClick(Landroid/content/DialogInterface;I)V')][0]
m2 = [m for m in d.code if d.dis(m).startswith('# LX96E;->onClick(Landroid/content/DialogInterface;IZ)V')][0]
t1, t2 = d.dis(m1), d.dis(m2)
menu = ('const/16 v3, 5' in t1 and "Main 50 MP dusk: no long shutter (424 off)" in t1 and t1.count('x96_main424_off.txt') == 1
        and 'const/16 v0, 5' in t2.splitlines()[1] and t2.count('x96_main424_off.txt') == 1)
print('Experimental menu 5 items + 424 switch:', 'ok' if menu else 'FAIL'); bad += not menu
if len(sys.argv) > 2:
    d = Dex(sys.argv[2])
    E3 = [m for m in d.code if d.dis(m).startswith('# Lacquire;->balET254')][0]
    I3 = [m for m in d.code if d.dis(m).startswith('# Lacquire;->balISO254')][0]
    for name, ET, ISO, pr, kw, exp, logexp in cases:
        old = (run(E3, ET, ISO, pr, **kw)[0], run(I3, ET, ISO, pr, **kw)[0])
        same = old == exp
        if not logexp and not same: bad += 1
        print('423: %-36s %-22s %s' % (name, old, 'same' if same else ('changed by 424' if logexp else 'DIFFERS')))
assert not bad, bad
print('all cases passed')
