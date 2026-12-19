"""Host check for X96_425: interprets ev230(J)F (425 and, optionally, 424 side by side) over the viewfinder ET*ISO range
and checks the 6-item Experimental menu. Usage: python3 verify425.py 425_classes5.dex [424_classes5.dex]"""
import sys, re, math, struct
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex


def ev(d, tet, flags=()):
    (mi,) = [m for m in d.code if d.dis(m).startswith('# Lacquire;->ev230')]
    prog = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
    order = sorted(prog); nxt = dict(zip(order, order[1:])); r = {6: tet}; pc = 0; last = None
    while True:
        op, arg = prog[pc]; regs = [int(x) for x in re.findall(r'v(\d+)', arg)]; tgt = re.search(r'-> (\d+)', arg)
        if op.startswith('if-'):
            a = r[regs[0]]; c = {'eqz': a == 0, 'nez': a != 0, 'gtz': a > 0, 'gez': a >= 0}[op.split('-')[1]]
            pc = int(tgt.group(1)) if c else nxt[pc]; continue
        if op == 'long-to-double': r[regs[0]] = float(r[regs[1]])
        elif op == 'invoke-static' and 'log10' in arg: last = math.log10(r[regs[0]])
        elif op == 'invoke-static' and 'flag154' in arg: last = int(r[regs[0]] in flags)
        elif op.startswith('move-result'): r[regs[0]] = last
        elif op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op == 'const-wide': r[regs[0]] = struct.unpack('<d', struct.pack('<q', int(arg.split(',')[1])))[0]
        elif op in ('const', 'const/4'):
            v = int(arg.split(',')[1]); r[regs[0]] = struct.unpack('<f', struct.pack('<i', v))[0] if op == 'const' else float(v)
        elif op == 'cmpg-double': a, b = r[regs[1]], r[regs[2]]; r[regs[0]] = (a > b) - (a < b)
        elif op == 'mul-double': r[regs[0]] = r[regs[1]] * r[regs[2]]
        elif op == 'add-double': r[regs[0]] = r[regs[1]] + r[regs[2]]
        elif op == 'double-to-float': r[regs[0]] = struct.unpack('<f', struct.pack('<f', r[regs[1]]))[0]
        elif op == 'return': return round(r[regs[0]], 3)
        else: raise Exception(op + ' ' + arg)
        pc = nxt[pc]


d5 = Dex(sys.argv[1]); d4 = Dex(sys.argv[2]) if len(sys.argv) > 2 else None
bad = 0
pts = [6.2e7, 1.23e8, 5e8, 1e9, 1.5e9, 2e9, 2.5e9, 4.16e9, 1.42e10, 1e11, 2e11, 3.5e11, 1e12]
print('%12s %8s %8s %8s' % ('VF ET*ISO', '425', '425 off', '424'))
for t in pts:
    a, b = ev(d5, t), ev(d5, t, ('x96_day425_off.txt',)); c = ev(d4, t) if d4 else None
    exp = 0.0 if t <= 1e9 else None
    ok = (b == c if d4 else True) and (exp is None or a == exp) and (t <= 2.5e9 or a == b) and (t > 2.5e9 or -0.3 <= a <= 0)
    bad += not ok
    print('%12.3g %8s %8s %8s %s' % (t, a, b, c, '' if ok else 'BAD'))
m1 = [m for m in d5.code if d5.dis(m).startswith('# LX96E;->onClick(Landroid/content/DialogInterface;I)V')][0]
m2 = [m for m in d5.code if d5.dis(m).startswith('# LX96E;->onClick(Landroid/content/DialogInterface;IZ)V')][0]
t1, t2 = d5.dis(m1), d5.dis(m2)
menu = 'const/16 v3, 6' in t1 and 'Daylight ZSL -0.2 EV back (425 off)' in t1 and 'const/16 v0, 6' in t2 and t2.count('x96_day425_off.txt') == 1 and 'x96_main424_off.txt' in t2
print('Experimental menu 6 items:', 'ok' if menu else 'FAIL'); bad += not menu
assert not bad, bad
print('all cases passed')
