"""Host check for X96_464 (classes4): interprets setKeyStringSync, getCurrentProfileTag and onRestart. Usage: verify464.py classes4.dex [parent]"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1]); PARENT = len(sys.argv) > 2; PK = 'pref_lib_profile_selection_key'
def prog(sig):
    (mi,) = [m for m in d.code if d.mname(m).startswith(sig)]; P = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: P[int(m.group(1))] = (m.group(2), m.group(3))
    o = sorted(P); return P, dict(zip(o, o[1:]))
class Exit(Exception): pass
class App:
    def __init__(s, disk): s.disk = s.mem = dict(disk); s.f = {}; s.during = None
    def run(s, sig, **r):
        P, NX = prog(sig); r = {int(k[1:]): v for k, v in r.items()}; pc = 0; last = None; ed = {}
        while True:
            op, arg = P[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; t = re.search(r'-> (\d+)$', arg); nx = NX.get(pc)
            if op.startswith('if-'):
                a = r[g[0]]; a = 0 if a is None else (a if isinstance(a, int) else 1); b = r[g[1]] if len(g) > 1 else 0
                if {'eqz': a == 0, 'nez': a != 0, 'lez': a <= 0, 'le': a <= b}[op[3:]]: nx = int(t.group(1))
            elif op.startswith('goto'): nx = int(t.group(1))
            elif op == 'const-string': r[g[0]] = eval(arg.split(',', 1)[1].strip())
            elif op.startswith('const') and op != 'const-class': r[g[0]] = int(re.sub('<<$', '', arg.split(',')[1].strip()), 0)
            elif op == 'const-class' or op == 'new-instance': r[g[0]] = ['']
            elif op == 'sget': r[g[0]] = s.f.get(arg.split('>')[1], 0)
            elif op == 'sput': s.f[arg.split('>')[1]] = r[g[0]]
            elif op == 'add-int/lit8': r[g[0]] = r[g[1]] + int(arg.split(',')[2])
            elif op.startswith('move-result'): r[g[0]] = last
            elif op == 'return-void': return None
            elif op.startswith('return'): return r[g[0]]
            elif op.startswith('invoke'):
                v = [r.get(x) for x in g]; last = 'obj'
                if 'String;->equals' in arg: last = int(v[0] == v[1])
                elif 'MenuValue(' in arg: last = int(s.mem.get(v[0], '0'))
                elif 'putString' in arg: ed[v[1]] = v[2]
                elif '->commit()' in arg: s.mem.update(ed); s.during = s.run('Lmod/lens/LensValue;->getCurrentProfileTag()')      # a frame right after the change
                elif 'append(' in arg: v[0][0] += str(v[1]); last = v[0]
                elif 'toString' in arg: last = v[0][0]
                elif 'System;->exit' in arg: raise Exit
            elif op != 'nop': raise Exception((pc, op, arg))
            pc = nx
TAG, SET, RST = 'Lmod/lens/LensValue;->getCurrentProfileTag()', 'Lmod/Fix/Pref;->setKeyStringSync(', 'Lmod/add;->onRestart()'
bad = 0
def check(n, got, exp, old=None):
    global bad; e = old if PARENT and old is not None else exp; bad += got != e; print('%-70s %-14r %s' % (n, got, 'ok' if got == e else 'EXPECTED %r' % (e,)))
for a, b, ta, tb in (('0', '1', '', '_p2'), ('1', '0', '_p2', ''), ('1', '2', '_p2', '_p3'), ('0', '0', '', '')):
    x = App({PK: a}); check('profile %s running' % a, x.run(TAG), ta)
    x.run(SET, v1=PK, v2=b); check('  tap on %s: frames of the old app use' % b, (x.during, x.run(TAG)), (ta, ta), (tb, tb)); check('  stored for the new app', x.mem[PK], b)
    x.f['camera_fast_restart:I'] = 1
    try: x.run(RST); check('  restart', 'no', 'exit')
    except Exit: check('  restart', 'exit', 'exit')
    y = App(x.mem); check('  new app uses', y.run(TAG), tb)
x = App({PK: '1'}); x.run(SET, v1='pref_sensorid_key_p2', v2='4'); check('another setting: no pin', (x.f, x.run(TAG)), ({}, '_p2'))
x = App({PK: '1'}); x.f['hdr_processing:I'] = 1; x.run(SET, v1=PK, v2='0'); r = x.run(RST); check('settings screen, photo processing, restart refused: new profile', (r, x.run(TAG)), (1, ''))
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
