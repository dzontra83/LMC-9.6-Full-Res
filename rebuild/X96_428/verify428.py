"""Host check for X96_428: interprets pf() from pc 28 with a fake SharedPreferences (getString / edit / reflection
putString / commit) through profile switches. Usage: python3 verify428.py 428_classes5.dex"""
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
            z = r[regs[0]] in (0, None); pc = int(tgt.group(1)) if (z if op == 'if-eqz' else not z) else nxt[pc]; continue
        if op.startswith('goto'): pc = int(tgt.group(1)); continue
        if op == 'move-object': r[regs[0]] = r[regs[1]]
        elif op == 'const-string': r[regs[0]] = re.search(r"'(.*)'", arg).group(1)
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


S, C, K, H, HS = 'pref_lib_profile_selection_key', 'pref_capture_resolution', 'x96_p1_capres426', 'pref_camera_hdr_plus_key', 'x96_p1_hdrplus428'
pr = {S: '0', C: '1', H: 'auto'}; bad = 0


def step(name, exp50, expC, expK, expH, expHS, flags=()):
    global bad
    got, n = settle(pr, flags)
    ok = got == exp50 and pr.get(C) == expC and pr.get(K, '0') == expK and pr.get(H, 'auto') == expH and pr.get(HS, '') == expHS
    bad += not ok
    print('%-40s 50MP=%-5s button=%s hdr=%-4s saved=%s/%-4s commits=%d %s' % (name, got, pr.get(C), pr.get(H), pr.get(K, '-'), pr.get(HS, '-'), n, 'ok' if ok else 'BAD'))


O26, O28 = 'x96_p2dcg426_off.txt', 'x96_p2hdre428_off.txt'
step('P1, 50 MP, HDR+ auto', True, '1', '0', 'auto', '')
pr[S] = '1'; step('-> P2 (DCG)', False, '0', '1', 'on', 'auto')
step('P2 again (no rewrite)', False, '0', '1', 'on', 'auto')
pr[S] = '0'; step('-> P1 (both restored)', True, '1', '0', 'auto', '')
pr[H] = 'off'; pr[S] = '1'; step('P1 HDR+ off -> P2', False, '0', '1', 'on', 'off')
pr[S] = '0'; step('-> P1 (off restored)', True, '1', '0', 'off', '')
pr[H] = 'on'; pr[S] = '1'; step('P1 already Enhanced -> P2 (nothing saved)', False, '0', '1', 'on', '')
pr[S] = '0'; step('-> P1 (stays Enhanced)', True, '1', '0', 'on', '')
pr[H] = 'auto'; pr[S] = '1'; step('-> P2 again', False, '0', '1', 'on', 'auto')
step('P2, 428 switched off -> HDR+ restored', False, '0', '1', 'auto', '', (O28,))
step('P2, 428 off, again (no rewrite)', False, '0', '1', 'auto', '', (O28,))
step('P2, 428 back on', False, '0', '1', 'on', 'auto')
step('P2, 426 off -> both restored', True, '1', '0', 'auto', '', (O26,))
pr[S] = '2'; step('-> P3 (untouched)', True, '1', '0', 'auto', '')
assert not bad, bad
print('all cases passed')
