"""Host check for X96_426: pf() runs the P2 check before the 50 MP pref (simulated over prefs / switch states) and the
Experimental menu has 7 items. Usage: python3 verify426.py 426_classes5.dex"""
import sys, re
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
(mi,) = [m for m in d.code if d.dis(m).startswith('# Lacquire;->pf()Z')]


def pf(prefs, flags=()):
    prog = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
    order = sorted(prog); nxt = dict(zip(order, order[1:])); r = {}; pc = 28; last = None
    r[0] = 'PREFS'
    while True:
        op, arg = prog[pc]; regs = [int(x) for x in re.findall(r'v(\d+)', arg)]; tgt = re.search(r'-> (\d+)', arg)
        if op == 'if-eqz': pc = int(tgt.group(1)) if r[regs[0]] == 0 else nxt[pc]; continue
        if op == 'if-nez': pc = int(tgt.group(1)) if r[regs[0]] != 0 else nxt[pc]; continue
        if op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op == 'const/4': r[regs[0]] = int(arg.split(',')[1])
        elif 'getString' in arg: last = prefs.get(r[regs[1]], r[regs[2]])
        elif 'equals' in arg: last = int(r[regs[0]] == r[regs[1]])
        elif 'flag154' in arg: last = int(r[regs[0]] in flags)
        elif op.startswith('move-result'): r[regs[0]] = last
        elif op == 'return': return bool(r[regs[0]])
        else: raise Exception(op + arg)
        pc = nxt[pc]


cases = [('P1, 50 MP on', {'pref_lib_profile_selection_key': '0', 'pref_capture_resolution': '1'}, (), True),
         ('P1, 50 MP off', {'pref_lib_profile_selection_key': '0', 'pref_capture_resolution': '0'}, (), False),
         ('P2, 50 MP on -> 12 MP', {'pref_lib_profile_selection_key': '1', 'pref_capture_resolution': '1'}, (), False),
         ('P2, 50 MP off', {'pref_lib_profile_selection_key': '1', 'pref_capture_resolution': '0'}, (), False),
         ('P3, 50 MP on', {'pref_lib_profile_selection_key': '2', 'pref_capture_resolution': '1'}, (), True),
         ('no profile key, 50 MP on', {'pref_capture_resolution': '1'}, (), True),
         ('P2, 50 MP on, 426 off', {'pref_lib_profile_selection_key': '1', 'pref_capture_resolution': '1'}, ('x96_p2dcg426_off.txt',), True)]
bad = 0
for n, pr, fl, exp in cases:
    got = pf(pr, fl); bad += got != exp; print('%-28s 50 MP=%-5s %s' % (n, got, 'ok' if got == exp else 'EXPECTED %s' % exp))
m1 = [m for m in d.code if d.dis(m).startswith('# LX96E;->onClick(Landroid/content/DialogInterface;I)V')][0]
m2 = [m for m in d.code if d.dis(m).startswith('# LX96E;->onClick(Landroid/content/DialogInterface;IZ)V')][0]
t1, t2 = d.dis(m1), d.dis(m2)
menu = 'const/16 v3, 7' in t1 and 'P2 (DCG) follows the 50 MP button (426 off)' in t1 and 'const/16 v0, 7' in t2 and 'x96_p2dcg426_off.txt' in t2 and 'x96_day425_off.txt' in t2
print('Experimental menu 7 items:', 'ok' if menu else 'FAIL'); bad += not menu
assert not bad, bad
print('all cases passed')
