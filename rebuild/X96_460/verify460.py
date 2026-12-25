"""Host check for X96_460: interprets the built acquire.apply float[] prologue (pc 30 to its return) with driver / XML black values
from the owner's logs (X96_459, 2026-12-23). Lens: X96ID, X96CAM as the phone has them (200 mm = '5', '9').
Usage: python3 verify460.py classes5.dex"""
import re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
f32 = lambda i: struct.unpack('<f', struct.pack('<I', i & 0xffffffff))[0]
(mi,) = [m for m in d.code if d.dis(m).startswith('# Lacquire;->apply(')]
P = {}
for l in d.dis(mi).splitlines()[1:]:
    m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
    if m: P[int(m.group(1))] = (m.group(2), m.group(3))
o = sorted(P); NX = dict(zip(o, o[1:]))
def run(drv, lmc, ident, flags=(), on=0, last_log=None, now=10_000):
    r = {13: drv, 14: lmc}; props = {'X96ID': ident}; logs = []; last = None; pc = 30
    if last_log is not None: props['X96BL375'] = ('Long', last_log)
    for _ in range(900):
        op, arg = P[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; tgt = re.search(r'-> (\d+)', arg)
        if op.startswith('if-'):
            t = lambda v: 0 if v is None else (v if isinstance(v, (int, float)) else 1)
            a = t(r[g[0]]); b = t(r[g[1]]) if len(g) > 1 else 0
            y = {'eqz': a == 0, 'nez': a != 0, 'lez': a <= 0, 'ltz': a < 0, 'gez': a >= 0, 'gtz': a > 0, 'le': a <= b, 'lt': a < b,
                 'ge': a >= b, 'gt': a > b, 'eq': a == b, 'ne': a != b}[op.split('-')[1]]
            pc = int(tgt.group(1)) if y else NX[pc]; continue
        if op.startswith('goto'): pc = int(tgt.group(1)); continue
        if op == 'const-string': r[g[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op == 'const/high16': r[g[0]] = f32(int(arg.split(',')[1].strip().rstrip('<'), 16) << 16)
        elif op == 'const': v = int(arg.split(',')[1]); r[g[0]] = f32(v) if abs(v) > 1 << 24 else v
        elif op.startswith('const'): r[g[0]] = int(arg.split(',')[1])
        elif op.startswith('invoke'):
            if '->on()' in arg: last = on
            elif 'getProperties' in arg: last = 'PROPS'
            elif 'Map;->get' in arg: last = props.get(r[g[1]])
            elif 'Map;->put' in arg: props[r[g[1]]] = r[g[2]]; last = None
            elif 'equals' in arg: last = int(r[g[0]] == r[g[1]])
            elif 'flag154' in arg: last = int(r[g[0]] in flags)
            elif 'currentTimeMillis' in arg: last = now
            elif 'Long;->valueOf' in arg: last = ('Long', r[g[0]])
            elif 'longValue' in arg: last = r[g[0]][1]
            elif 'Arrays;->toString' in arg: last = str(r[g[0]])
            elif 'StringBuilder;-><init>' in arg: r[g[0]] = ['']; last = None
            elif 'StringBuilder;->append' in arg: r[g[0]][0] += str(r[g[1]]); last = r[g[0]]
            elif 'StringBuilder;->toString' in arg: last = r[g[0]][0]
            elif '->lg' in arg: logs.append(r[g[0]]); last = None
            else: raise Exception((pc, arg))
        elif op.startswith('move-result'): r[g[0]] = last
        elif op in ('move', 'move-wide', 'move-object'): r[g[0]] = r[g[1]]
        elif op == 'instance-of': v = r[g[1]]; r[g[0]] = int(isinstance(v, list) if '[F' in arg else isinstance(v, tuple))
        elif op == 'array-length': r[g[0]] = len(r[g[1]])
        elif op == 'check-cast': assert ('[F' not in arg) or isinstance(r[g[0]], list), pc
        elif op in ('new-instance', 'nop'): pass
        elif op in ('cmpl-float', 'cmpg-float', 'cmp-long'):
            a, b = r[g[1]], r[g[2]]; r[g[0]] = ({'cmpl-float': -1}.get(op, 1) if a != a or b != b else (a > b) - (a < b))
        elif op == 'sub-long': r[g[0]] = r[g[1]] - r[g[2]]
        elif op == 'new-array': r[g[0]] = [0.0] * r[g[1]]
        elif op == 'aget': r[g[0]] = r[g[1]][r[g[2]]]
        elif op == 'aput': r[g[1]][r[g[2]]] = r[g[0]]
        elif op == 'sub-float': r[g[0]] = r[g[1]] - r[g[2]]
        elif op == 'add-int/lit8': r[g[0]] = r[g[1]] + int(arg.split(',')[2])
        elif op == 'return-object': return r[g[0]], logs
        else: raise Exception((pc, op, arg))
        pc = NX[pc]
    raise Exception('no end')
M = [1022.0, 1022.0, 1022.25, 1022.0]; T = [1030.75] * 4; L = [1025.75] * 4; X = lambda v: [v] * 4
ON, OFF = 'x96_dcgblack375_on.txt', 'x96_dcgblack375_off.txt'; nan = float('nan'); bad = 0
m459 = [1021.5, 1021.5, 1021.25, 1021.5]
for name, a, exp in (
        ('35 mm, XML 1024.0', (M, X(1024.0), '3'), X(1024.0)), ('35 mm, XML 1024.25', (M, X(1024.25), '3'), X(1024.25)),
        ('85 mm, XML 1024.75', (T, X(1024.75), '5'), X(1024.75)), ('85 mm, XML 1024.0', (T, X(1024.0), '5'), X(1024.0)),
        ('200 mm, XML 1024.75', (L, X(1024.75), '5'), X(1024.75)), ('14 mm, XML 1024.0', (X(1025.0), X(1024.0), '4'), X(1024.0)),
        ('35 mm, XML per channel', (M, [1024.0, 1024.25, 1024.5, 1024.0], '3'), [1024.0, 1024.25, 1024.5, 1024.0]),
        ('35 mm, only one channel differs', (M, [1022.0, 1022.0, 1022.25, 1023.0], '3'), [1022.0, 1022.0, 1022.25, 1023.0]),
        ('35 mm, on file -> 459', (M, X(1024.0), '3', (ON,)), m459), ('85 mm, on file -> 459', (T, X(1024.0), '5', (ON,)), X(1024.75)),
        ('35 mm, off file -> XML', (M, X(1024.0), '3', (OFF,)), X(1024.0)), ('35 mm, on + off file -> XML', (M, X(1024.0), '3', (ON, OFF)), X(1024.0)),
        ('35 mm, XML black = driver mode', (M, list(M), '3'), m459), ('85 mm, XML black = driver mode', (T, list(T), '5'), X(1024.75)),
        ('35 mm, XML 10-bit black 64', (M, X(64.0), '3'), m459), ('35 mm, XML black 0', (M, X(0.0), '3'), m459),
        ('35 mm, XML NaN', (M, [1024.0, nan, 1024.0, 1024.0], '3'), m459), ('35 mm, XML 4096', (M, X(4096.0), '3'), m459),
        ('35 mm, XML null', (M, None, '3'), m459), ('35 mm, XML 1 value', (M, [1024.0], '3'), m459), ('35 mm, XML not float[]', (M, 'x', '3'), m459),
        ('14 mm, XML null', (X(1025.0), None, '4'), X(1025.0)),
        ('50 MP mode', (M, X(64.0), '3', (), 1), X(64.0)), ('10-bit driver black', (X(64.0), X(64.0), '3'), X(64.0)),
        ('log within 2 s', (M, X(1024.0), '3', (), 0, 9000), X(1024.0))):
    src = (list(a[0]), a[1]); got, logs = run(*a); ok = got == exp and (len(logs) == (0 if name in ('50 MP mode', '10-bit driver black', 'log within 2 s') or OFF in (a[3] if len(a) > 3 else ()) else 1))
    ok = ok and list(a[0]) == src[0]                       # the driver array itself is never written
    bad += not ok; print('%-34s %-44s log %d %s' % (name, got, len(logs), 'ok' if ok else 'EXPECTED %s' % (exp,)))
print(run(M, X(1024.0), '3')[1][0]); print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
