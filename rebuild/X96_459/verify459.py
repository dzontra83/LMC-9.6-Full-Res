"""Host check for X96_459: interprets the built balET254 / balISO254, LX96V;->pv (600-880) and apply's tele black branch with
the ids the phone really has: the 200 mm is X96ID '5' (aliased by apply's session hook) and X96CAM '9' (real id).
Usage: python3 verify459.py classes5.dex"""
import re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
f32 = lambda i: struct.unpack('<f', struct.pack('<I', i & 0xffffffff))[0]
def code(prefix):
    (mi,) = [m for m in d.code if d.dis(m).startswith('# ' + prefix)]; prog = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
    o = sorted(prog); return prog, dict(zip(o, o[1:]))
def run(c, pc, r, props, flags=(), stop=None):
    prog, nxt = c; last = None; logs = []
    for _ in range(600):
        op, arg = prog[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; tgt = re.search(r'-> (\d+)', arg)
        if stop:
            s = stop(pc, op, arg, r)
            if s is not None: return s, logs
        if op.startswith('if-'):
            t = lambda v: 0 if v is None else (v if isinstance(v, (int, float)) else 1)
            a = t(r[g[0]]); b = t(r[g[1]]) if len(g) > 1 else 0
            y = {'eqz': a == 0, 'nez': a != 0, 'lez': a <= 0, 'ltz': a < 0, 'gez': a >= 0, 'gtz': a > 0, 'le': a <= b, 'lt': a < b,
                 'ge': a >= b, 'gt': a > b, 'eq': a == b, 'ne': a != b}[op.split('-')[1]]
            pc = int(tgt.group(1)) if y else nxt[pc]; continue
        if op.startswith('goto'): pc = int(tgt.group(1)); continue
        if op == 'const-string': r[g[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op == 'const/high16': r[g[0]] = f32(int(arg.split(',')[1].strip().rstrip('<'), 16) << 16)
        elif op == 'const': v = int(arg.split(',')[1]); r[g[0]] = f32(v) if abs(v) > 1 << 24 else v
        elif op.startswith('const'): r[g[0]] = int(arg.split(',')[1])
        elif op.startswith('invoke'):
            if 'getProperties' in arg: last = 'PROPS'
            elif 'Map;->get' in arg: last = props.get(r[g[1]])
            elif 'equals' in arg: last = int(r[g[0]] == r[g[1]])
            elif 'flag154' in arg: last = int(r[g[0]] in flags)
            elif 'setZSLFrames' in arg: last = 0
            elif 'intValue' in arg or 'longValue' in arg: last = r[g[0]]
            elif '->lg' in arg: logs.append(r[g[0]]); last = None
            elif 'StringBuilder' in arg: last = None
            else: raise Exception((pc, arg))
        elif op.startswith('move-result'): r[g[0]] = last
        elif op in ('move', 'move-wide', 'move-object'): r[g[0]] = r[g[1]]
        elif op == 'instance-of': r[g[0]] = int(r[g[1]] is not None)
        elif op in ('check-cast', 'new-instance', 'nop'): pass
        elif op == 'cmp-long' or op == 'cmpl-float': a, b = r[g[1]], r[g[2]]; r[g[0]] = (a > b) - (a < b)
        elif op in ('int-to-long', 'long-to-int'): r[g[0]] = r[g[1]]
        elif op == 'mul-long': r[g[0]] = r[g[1]] * r[g[2]]
        elif op == 'div-long': r[g[0]] = r[g[1]] // r[g[2]]
        elif op == 'div-int/lit8': r[g[0]] = int(r[g[1]] / int(arg.split(',')[2]))
        elif op == 'new-array': r[g[0]] = [0.0] * r[g[1]]
        elif op == 'aget': r[g[0]] = r[g[1]][r[g[2]]]
        elif op == 'aput': r[g[1]][r[g[2]]] = r[g[0]]
        elif op == 'sub-float': r[g[0]] = r[g[1]] - r[g[2]]
        elif op == 'add-int/lit8': r[g[0]] = r[g[1]] + int(arg.split(',')[2])
        elif op in ('return', 'return-wide', 'return-object'): return r[g[0]], logs
        else: raise Exception((pc, op, arg))
        pc = nxt[pc]
    raise Exception('no end')
CAM = {'14': ('4', '4'), '35': ('3', '3'), '85': ('5', '5'), '200': ('5', '9')}          # lens: X96ID, X96CAM
bad = 0
def check(name, got, exp):
    global bad; ok = got == exp; bad += not ok; print('%-46s %-26s %s' % (name, got, 'ok' if ok else 'EXPECTED %s' % (exp,)))
ET, IS = code('Lacquire;->balET254('), code('Lacquire;->balISO254(')
old = lambda pc, op, arg, r: '420' if 'balET212' in arg else None
for lens, vet, viso, fl, exp in (
        ('200', 79999940, 12800, (), (66666667, 3200)), ('200', 49999957, 3264, (), (50999956, 3200)),
        ('200', 79999940, 12800, ('x96_tc458_off.txt',), (125000000, 3200)), ('85', 79999940, 12800, (), (125000000, 3200)),
        ('85', 79999940, 12800, ('x96_tele452_off.txt',), (66666667, 3200)), ('35', 66666666, 4551, (), ('420', '420')),
        ('14', 66666666, 12800, (), ('420', '420'))):
    pr = {'X96ID': CAM[lens][0], 'X96CAM': CAM[lens][1], 'X96VET': vet, 'X96VISO': viso}; e0 = min(vet, 50000000)
    got = tuple(run(c, 0, {12: e0, 14: 3200, 15: 0}, pr, fl, old)[0] for c in (ET, IS))
    check('ZSL %s mm VF %.0f ms ISO %d %s' % (lens, vet / 1e6, viso, ','.join(fl)), got, exp)
PV = code('LX96V;->pv(')
start = next(pc for pc, (o, a) in PV[0].items() if "'9'" in a and pc >= 620)
def end(pc, op, arg, r):
    if op == 'invoke-static' and arg.startswith('{v10}, Ljava/lang/Integer;->valueOf'): return r[10]
    if 'x96_dcgstretch374_on.txt' in arg: return r[10]
    if 'SENSOR_EXPOSURE_TIME' in arg and pc > 770: return ('low', r[10])
for lens, plan, fl, exp in (('200', 3235, (), 3235), ('200', 400, (), 400), ('200', 25600, (), 6400), ('200', 6400, (), 6400),
                            ('200', 3235, ('x96_dcg200_422_off.txt',), 404), ('85', 3235, (), 404), ('85', 1279, (), 159),
                            ('85', 25600, (), 800), ('35', 5100, (), 400), ('35', 800, (), 100), ('14', 7344, (), 800)):
    pr = {'X96ID': CAM[lens][0], 'X96CAM': CAM[lens][1]}
    check('DCG still %s mm plan ISO %d %s' % (lens, plan, ','.join(fl)), run(PV, start, {1: 'PROPS', 8: pr['X96ID'], 9: plan}, pr, fl, end)[0], exp)
AP = code('Lacquire;->apply(')
b0 = next(pc for pc, (o, a) in AP[0].items() if "'X96ID'" in a and pc > 170)
for lens, drv, fl, exp in (('85', 1030.75, (), 1024.75), ('85', 1030.25, (), 1024.75), ('85', 1024.75, (), 1024.75), ('85', 1023.5, (), 1023.5),
                           ('200', 1025.75, (), 1024.75), ('200', 1030.5, (), 1024.75), ('85', 1030.75, ('x96_teleblack459_off.txt',), 1024.75),
                           ('85', 1024.75, ('x96_teleblack459_off.txt',), 1018.75), ('85', 1030.75, ('x96_teleblack454_off.txt',), 1030.75),
                           ('14', 1024.0, (), 1024.0)):
    pr = {'X96ID': CAM[lens][0], 'X96CAM': CAM[lens][1]}
    check('DCG black %s mm driver %.2f %s' % (lens, drv, ','.join(fl)), run(AP, b0, {6: 'PROPS', 13: [drv] * 4, 14: None}, pr, fl)[0], [exp] * 4)
check('DCG black 35 mm driver 1025.50', run(AP, b0, {6: 'PROPS', 13: [1025.5, 1025.5, 1025.75, 1025.5], 14: None}, {'X96ID': '3', 'X96CAM': '3'})[0], [1025.0, 1025.0, 1024.75, 1025.0])
assert not bad, bad
print('all cases passed')
