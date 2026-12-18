"""Host check for X96_422: interprets LX96V;->pv from the 200 mm / top insert (pc 624) to the request set (880),
the low-ISO branch (814) or the 374 stretch check. Usage: python3 verify422.py classes5.dex"""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
mi = [m for m in d.code if d.dis(m).startswith('# LX96V;->pv(')][0]
prog = {}
for l in d.dis(mi).splitlines()[1:]:
    m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
    if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
order = sorted(prog); nxt = dict(zip(order, order[1:]))
def run(cam, plan, flags=()):
    r = {8: cam, 9: plan}; pc = 624; last = None
    for _ in range(200):
        op, arg = prog[pc]; regs = [int(x) for x in re.findall(r'v(\d+)', arg)]
        tgt = re.search(r'-> (\d+)', arg)
        if op == 'invoke-static' and arg.startswith('{v10}, Ljava/lang/Integer;->valueOf'): return ('request', r[10])
        if 'x96_dcgstretch374_on.txt' in arg: return ('top', r[10])
        if 'SENSOR_EXPOSURE_TIME' in arg and pc > 760: return ('low', r[10])
        if op.startswith('if-'):
            a = r[regs[0]]; b = r[regs[1]] if len(regs) > 1 else 0
            c = {'eqz': a == 0, 'nez': a != 0, 'lez': a <= 0, 'ltz': a < 0, 'gez': a >= 0, 'gtz': a > 0, 'le': a <= b,
                 'lt': a < b, 'ge': a >= b, 'gt': a > b, 'eq': a == b, 'ne': a != b}[op.split('-')[1]]
            pc = int(tgt.group(1)) if c else nxt[pc]; continue
        if op.startswith('goto'): pc = int(tgt.group(1)); continue
        if op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op.startswith('const'): r[regs[0]] = int(arg.split(',')[1])
        elif op == 'move': r[regs[0]] = r[regs[1]]
        elif op == 'div-int/lit8': r[regs[0]] = int(r[regs[1]] / int(arg.split(',')[2]))
        elif op.startswith('invoke'):
            if 'equals' in arg: last = int(r[regs[0]] == r[regs[1]])
            elif 'flag154' in arg: last = int(r[regs[0]] in flags)
            else: last = None
        elif op.startswith('move-result'): r[regs[0]] = last
        elif op == 'nop': pass
        else: raise Exception((pc, op, arg))
        pc = nxt[pc]
cases = [  # camera, plan ISO, flags, expected (path, request)
    ('3', 800, (), ('request', 100)), ('3', 5100, (), ('top', 400)), ('3', 2000, (), ('request', 250)),
    ('5', 5100, (), ('request', 637)), ('5', 7344, (), ('top', 800)), ('5', 3200, (), ('request', 400)),
    ('4', 7344, (), ('top', 800)), ('4', 360, (), ('low', 50)),
    ('5', 7344, ('x96_dcgtop422_off.txt',), ('top', 400)),
    ('9', 400, (), ('request', 400)), ('9', 5100, (), ('request', 5100)),
    ('9', 400, ('x96_dcg200_422_off.txt',), ('request', 50)),
]
bad = 0
for cam, plan, fl, exp in cases:
    got = run(cam, plan, fl); ok = got == exp; bad += not ok
    print('cam %s plan %5d %-26s -> %-16s %s' % (cam, plan, ','.join(fl) or '-', got, 'ok' if ok else 'EXPECTED %s' % (exp,)))
assert not bad, bad
print('all cases passed (driver ISO = request x 8 on 3/4/5, x 1 on 9)')
