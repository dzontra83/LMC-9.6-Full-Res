"""Host check for X96_423: interprets Lacquire;->flag154 for every marker named in the cleanup and a few that must
still read the file (cache path). Usage: python3 verify423.py classes5.dex"""
import sys, re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
mi = [m for m in d.code if d.dis(m).startswith('# Lacquire;->flag154(')][0]
prog = {}
for l in d.dis(mi).splitlines()[1:]:
    m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
    if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
order = sorted(prog); nxt = dict(zip(order, order[1:]))
def run(name):
    r = {4: name}; pc = 0; last = None
    while True:
        op, arg = prog[pc]; regs = [int(x) for x in re.findall(r'v(\d+)', arg)]
        tgt = re.search(r'-> (\d+)', arg)
        if op == 'invoke-static' and 'getProperties' in arg: return 'file'      # falls through to the marker file
        if op.startswith('if-'):
            a = r[regs[0]]; c = {'eqz': not a, 'nez': bool(a)}[op.split('-')[1]]
            pc = int(tgt.group(1)) if c else nxt[pc]; continue
        if op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op.startswith('const'): r[regs[0]] = int(arg.split(',')[1])
        elif op.startswith('invoke'):
            if 'equals' in arg: last = r[regs[0]] == r[regs[1]]
            elif 'concat' in arg: last = r[regs[0]] + r[regs[1]]
            elif 'contains' in arg: last = r[regs[1]] in r[regs[0]]
            else: last = None
        elif op.startswith('move-result'): r[regs[0]] = last
        elif op == 'return': return bool(r[regs[0]])
        elif op == 'nop': pass
        else: raise Exception((pc, op, arg))
        pc = nxt[pc]
ON = ['x96_hlclip382_off.txt', 'x96_hlrgb382_off.txt', 'x96_smart400_off.txt', 'x96_teleiso367_off.txt', 'x96_telenoise367_off.txt']
OFF = ['x96_ray212_on.txt', 'x96_tele_gain_on206.txt', 'x96_hdrenoise243_on.txt', 'x96_noiseiso267_on.txt', 'x96_long314_on.txt',
       'x96_wd324_on.txt', 'x96_hlev332_on.txt', 'x96_lamp333_on.txt', 'x96_dcgstretch374_on.txt', 'x96_rawprobe390_on.txt']
FILE = ['x96_dec418_off.txt', 'x96_zslvf421_tele_off.txt', 'x96_dcg200_422_off.txt', 'x96_levels331_on.txt', 'x96_rawdump214_on.txt',
        'x96_iso_cap209_off.txt', 'x96_dcgtele379_off.txt', 'x96_hlclip382_off.txt.bak', 'x96_ray212_off.txt']
bad = 0
for n in ON: bad += run(n) is not True; print('%-30s %s' % (n, run(n)))
for n in OFF: bad += run(n) is not False; print('%-30s %s' % (n, run(n)))
for n in FILE: bad += run(n) != 'file'; print('%-30s %s' % (n, run(n)))
assert not bad, bad
print('all markers behave as intended')
