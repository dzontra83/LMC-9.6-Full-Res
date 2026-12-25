"""Host check for X96_463: interprets install258 and the first instructions of run(). Usage: python3 verify463.py classes5.dex"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1])
def prog(name):
    (mi,) = [m for m in d.code if d.dis(m).startswith('# Lacquire;->%s(' % name)]; P = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: P[int(m.group(1))] = (m.group(2), m.group(3))
    o = sorted(P); return P, dict(zip(o, o[1:]))
class Ob:
    def __init__(s, k): s.k = k; s.a = None
class Dead(Exception): pass
class Phone:
    def __init__(s, files=()): s.props, s.files, s.hooks, s.log, s.handler, s.cur = {}, set(files), [], [], Ob('LMC handler'), Ob('main')
    def exec(s, name, this=None):
        P, NX = prog(name); r = {15: this}; pc = 0; last = None
        while True:
            op, arg = P[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; tgt = re.search(r'-> (\d+)$', arg); nx = NX.get(pc)
            if op == 'iget-object': return 'old run code'
            if op == 'return-void': return 'return'
            if op == 'if-nez': nx = int(tgt.group(1)) if r[g[0]] else nx
            elif op == 'if-ne': nx = int(tgt.group(1)) if r[g[0]] is not r[g[1]] else nx
            elif op == 'const-string': r[g[0]] = eval(arg.split(',', 1)[1].strip())
            elif op == 'const/4': r[g[0]] = int(arg.split(',')[1])
            elif op in ('const-class', 'new-instance'): r[g[0]] = Ob(arg.split(', ')[1])
            elif op == 'new-array': r[g[0]] = [None] * r[g[1]]
            elif op == 'aput-object': r[g[1]][r[g[2]]] = r[g[0]]
            elif op == 'instance-of': r[g[0]] = int(r[g[1]].k == arg.split(', ')[-1])
            elif op.startswith('move-result'): r[g[0]] = last
            elif op.startswith('invoke'):
                v = [r[x] for x in g]; last = None
                if 'getDefaultUncaught' in arg: last = s.handler
                elif 'setDefaultUncaught' in arg: s.handler = v[0]
                elif '->flag154' in arg: last = int(v[0] in s.files)
                elif '<init>' in arg: v[0].a = v[1] if len(v) > 1 else None
                elif 'getProperties' in arg: last = s.props
                elif 'Map;->put' in arg: v[0][v[1]] = v[2]
                elif 'Map;->get' in arg: last = v[0].get(v[1])
                elif 'getMethod' in arg: assert v[0].k == 'Ljava/lang/Runtime;' and v[1] == 'addShutdownHook' and v[2][0].k == 'Ljava/lang/Thread;'; last = Ob('addShutdownHook')
                elif 'getRuntime' in arg: last = Ob('runtime')
                elif 'Method;->invoke' in arg: assert v[0].k == 'addShutdownHook' and v[1].k == 'runtime'; s.hooks.append(v[2][0])
                elif 'currentThread' in arg: last = s.cur
                elif 'myPid' in arg: last = 4711
                elif 'killProcess' in arg: assert v[0] == 4711; raise Dead
                elif '->lg(' in arg: s.log.append(v[0])
                else: raise Exception((pc, arg))
            else: raise Exception((pc, op, arg))
            pc = nx
    def system_exit(s):                                   # libcore Runtime.exit: start every hook, join, nativeExit
        for h in s.hooks:
            s.cur = h
            try: s.exec('run', h.a)
            except Dead: return 'killed at once (9)'
        return 'native exit (0, or 11 when it crashes)'
bad = 0
def check(n, got, exp):
    global bad; bad += got != exp; print('%-58s %s %s' % (n, got, 'ok' if got == exp else 'EXPECTED %s' % (exp,)))
p = Phone(); check('exit before the first camera session', p.system_exit(), 'native exit (0, or 11 when it crashes)')
p = Phone(); p.exec('install258'); p.exec('install258'); p.exec('install258'); check('three sessions: one hook', len(p.hooks), 1); check('258 handler still installed', p.handler.k, 'LX96Ueh258;')
p.cur = Ob('main'); check('normal run() on the main thread', p.exec('run', Ob('acquire')), 'old run code'); p.cur = Ob('worker'); check('normal run() on another thread', p.exec('run', Ob('acquire')), 'old run code')
check('System.exit', p.system_exit(), 'killed at once (9)'); print('  log:', *p.log, sep='\n    ')
p = Phone(['x96_exit463_off.txt']); p.exec('install258'); check('off file: no hook, 258 installed', (len(p.hooks), p.handler.k), (0, 'LX96Ueh258;')); check('  System.exit', p.system_exit(), 'native exit (0, or 11 when it crashes)')
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
