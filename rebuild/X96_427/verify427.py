"""Host check for X96_427: interprets pf() from pc 28 with a fake SharedPreferences (getString / edit / reflection
putString / commit) through profile switches. Usage: python3 verify427.py 427_classes5.dex"""
import sys, re
from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
(mi,) = [m for m in d.code if d.dis(m).startswith('# Lacquire;->pf()Z')]
prog = {}
for l in d.dis(mi).splitlines()[1:]:
    m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
    if m: prog[int(m.group(1))] = (m.group(2), m.group(3))
order = sorted(prog); nxt = dict(zip(order, order[1:]))


def pf(prefs, flags=()):
    r = {0: 'PREFS'}; pc = 28; last = None; commits = 0
    while True:
        op, arg = prog[pc]; regs = [int(x) for x in re.findall(r'v(\d+)', arg)]; tgt = re.search(r'-> (\d+)', arg)
        if op in ('if-eqz', 'if-nez'):
            z = r[regs[0]] == 0; pc = int(tgt.group(1)) if (z if op == 'if-eqz' else not z) else nxt[pc]; continue
        if op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
        elif op == 'const/4': r[regs[0]] = int(arg.split(',')[1])
        elif op == 'const-class': r[regs[0]] = 'String.class'
        elif op == 'new-array': r[regs[0]] = [None] * r[regs[1]]
        elif op == 'aput-object': r[regs[1]][r[regs[2]]] = r[regs[0]]
        elif 'getString' in arg: last = prefs.get(r[regs[1]], r[regs[2]])
        elif 'equals' in arg: last = int(r[regs[0]] == r[regs[1]])
        elif 'flag154' in arg: last = int(r[regs[0]] in flags)
        elif '->edit()' in arg: last = {'pending': {}}
        elif 'forName' in arg: assert r[regs[0]] == 'android.content.SharedPreferences$Editor'; last = 'EditorClass'
        elif 'getMethod' in arg: assert r[regs[1]] == 'putString' and r[regs[2]] == ['String.class'] * 2; last = 'putString'
        elif 'Method;->invoke' in arg: k, v = r[regs[2]]; r[regs[1]]['pending'][k] = v; last = r[regs[1]]
        elif 'commit' in arg: prefs.update(r[regs[0]]['pending']); commits += 1; last = 1
        elif op.startswith('move-result'): r[regs[0]] = last
        elif op == 'return': return bool(r[regs[0]]), commits
        else: raise Exception(op + ' ' + arg)
        pc = nxt[pc]


def settle(prefs, flags=()):        # pf, plus the re-entry each commit causes, until nothing is written
    res, c = pf(prefs, flags); n = c
    while c:
        res, c = pf(prefs, flags); n += c
        assert n < 5, 'loop'
    return res, n


S, C, K = 'pref_lib_profile_selection_key', 'pref_capture_resolution', 'x96_p1_capres426'
pr = {S: '0', C: '1'}; bad = 0


def step(name, exp50, expC, expK, flags=()):
    global bad
    got, n = settle(pr, flags); ok = got == exp50 and pr.get(C) == expC and pr.get(K, '0') == expK
    bad += not ok
    print('%-34s 50MP=%-5s button=%s saved=%s commits=%d %s' % (name, got, pr.get(C), pr.get(K, '-'), n, 'ok' if ok else 'BAD'))


step('P1, button 50 MP', True, '1', '0')
pr[S] = '1'; step('-> P2 (DCG)', False, '0', '1')
step('P2 again (no rewrite)', False, '0', '1')
pr[S] = '0'; step('-> P1 (restored)', True, '1', '0')
pr[C] = '0'; step('P1, button 12 MP', False, '0', '0')
pr[S] = '1'; step('-> P2 with button 12 MP', False, '0', '0')
pr[S] = '2'; step('-> P3 (button untouched)', False, '0', '0')
pr[C] = '1'; pr[S] = '1'; step('-> P2 from 50 MP', False, '0', '1')
step('P2, 426 switched off -> restored', True, '1', '0', ('x96_p2dcg426_off.txt',))
assert not bad, bad
print('all cases passed')
