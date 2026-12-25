"""Host check for X96_465: interprets the built apply() at the AeShotParams.g(F) site with the real ev230, for every lens and mode.
Usage: python3 verify465.py classes5.dex [parent_classes5.dex]   (parent: every case without the 14 mm must be identical)"""
import math, re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
f32 = lambda i: struct.unpack('<f', struct.pack('<I', i & 0xffffffff))[0]
f64 = lambda i: struct.unpack('<d', struct.pack('<q', i))[0]
r32 = lambda x: struct.unpack('<f', struct.pack('<f', x))[0]
class Fl(float): pass                                     # java.lang.Float
class Lo(int): pass
class In(int): pass
class App:
    def __init__(s, path):
        s.d = Dex(path); s.c = {}
    def prog(s, name):
        if name not in s.c:
            (mi,) = [m for m in s.d.code if s.d.dis(m).startswith('# Lacquire;->%s(' % name)]; P = {}
            for l in s.d.dis(mi).splitlines()[1:]:
                m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
                if m: P[int(m.group(1))] = (m.group(2), m.group(3))
            o = sorted(P); s.c[name] = P, dict(zip(o, o[1:]))
        return s.c[name]
    def exec(s, name, r, pc, props, files, on, he, logs, end=None):
        P, NX = s.prog(name); last = None
        for _ in range(3000):
            if pc == end: return r[14]
            op, arg = P[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; tgt = re.search(r'-> (\d+)$', arg)
            if op.startswith('if-'):
                a = r.get(g[0]); y = op[3:]; b = r.get(g[1]) if len(g) > 1 else 0; z = 0 if a is None else (a if isinstance(a, (int, float)) and not isinstance(a, (Fl, Lo, In)) else 1)
                c = {'eqz': z == 0, 'nez': z != 0, 'lez': z <= 0, 'gtz': z > 0, 'gez': z >= 0, 'ltz': z < 0}[y] if y.endswith('z') else {'eq': a is b, 'ne': a is not b}[y]
                pc = int(tgt.group(1)) if c else NX[pc]; continue
            if op.startswith('goto'): pc = int(tgt.group(1)); continue
            if op == 'const-string': r[g[0]] = eval(arg.split(',', 1)[1].strip())
            elif op == 'const/high16': r[g[0]] = f32(int(arg.split(',')[1].strip().rstrip('<'), 16) << 16)
            elif op == 'const-wide': v = int(arg.split(',')[1]); r[g[0]] = f64(v) if abs(v) > 1 << 52 else v
            elif op == 'const': v = int(arg.split(',')[1]); r[g[0]] = f32(v) if abs(v) > 1 << 24 else v
            elif op.startswith('const'): r[g[0]] = int(arg.split(',')[1])
            elif op.startswith('invoke'):
                v = [r.get(x) for x in g]; last = None
                if 'getProperties' in arg: last = props
                elif '->on()' in arg: last = on
                elif '->he()' in arg: last = he
                elif '->flag154' in arg: last = int(v[0] in files)
                elif '->ev230(' in arg: assert g[1] == g[0] + 1; last = s.exec('ev230', {6: v[0]}, 0, props, files, on, he, logs)
                elif '->evt231(' in arg: last = -0.123
                elif '->ev278(' in arg: last = v[0]
                elif 'Map;->get' in arg: last = v[0].get(v[1])
                elif 'Map;->put' in arg: v[0][v[1]] = v[2]
                elif 'Object;->equals' in arg: last = int(type(v[0]) == type(v[1]) and v[0] == v[1])
                elif 'longValue' in arg: assert isinstance(v[0], Lo); last = int(v[0])
                elif 'intValue' in arg: assert isinstance(v[0], In); last = int(v[0])
                elif 'floatValue' in arg: assert isinstance(v[0], Fl); last = float(v[0])
                elif 'Float;->valueOf' in arg: last = Fl(r32(v[0]))
                elif 'Integer;->valueOf' in arg: last = In(v[0])
                elif 'Math;->round' in arg: last = math.floor(v[0] + .5)
                elif 'Math;->log10' in arg: last = math.log10(v[0])
                elif 'StringBuilder;-><init>' in arg: r[g[0]] = ['']
                elif 'StringBuilder;->append' in arg: v[0][0] += str(v[1]); last = v[0]
                elif 'StringBuilder;->toString' in arg: last = v[0][0]
                elif '->lg(' in arg: logs.append(v[0])
                else: raise Exception((pc, arg))
            elif op.startswith('move-result'): r[g[0]] = last
            elif op.startswith('move'): r[g[0]] = r.get(g[1])
            elif op == 'instance-of': x = r.get(g[1]); r[g[0]] = int(isinstance(x, {'Long;': Lo, 'Integer;': In, 'Float;': Fl, 'AeShotParams;': str}[re.split('[/]', arg)[-1]]))
            elif op in ('check-cast', 'new-instance', 'nop'): pass
            elif op == 'int-to-long': r[g[0]] = r[g[1]]
            elif op == 'long-to-double': r[g[0]] = float(r[g[1]])
            elif op == 'double-to-float': r[g[0]] = r32(r[g[1]])
            elif op == 'mul-long': r[g[0]] = r[g[1]] * r[g[2]]
            elif op == 'div-long': r[g[0]] = r[g[1]] // r[g[2]]
            elif op == 'shr-long/2addr': r[g[0]] >>= r[g[1]]
            elif op == 'mul-double': r[g[0]] = r[g[1]] * r[g[2]]
            elif op == 'add-double': r[g[0]] = r[g[1]] + r[g[2]]
            elif op == 'mul-float': r[g[0]] = r32(r[g[1]] * r[g[2]])
            elif op == 'add-float': r[g[0]] = r32(r[g[1]] + r[g[2]])
            elif op == 'add-float/2addr': r[g[0]] = r32(r[g[0]] + r[g[1]])
            elif op in ('cmp-long', 'cmpg-double', 'cmpl-float'): a, b = r[g[1]], r[g[2]]; r[g[0]] = (a > b) - (a < b)
            elif op == 'return': return r[g[0]]
            else: raise Exception((pc, op, arg))
            pc = NX[pc]
        raise Exception('no end')
    def ev(s, cam, et_ms, iso, dcg=0, on=None, he=0, files=(), slider=0.0, drop=(), extra=None):
        P = s.prog('apply')[0]
        a = [k for k in sorted(P) if P[k][0] == 'instance-of' and 'AeShotParams' in P[k][1]][0]
        e = [k for k in sorted(P) if k > a and P[k][1].endswith("'x96_bright291_on.txt'")][0]
        pr = {'X96ID': cam, 'X96VET': Lo(round(et_ms * 1e6)), 'X96VISO': In(iso), 'X96DCG339': cam if dcg else '-', **(extra or {})}
        for x in drop: pr.pop(x)
        logs = []; r = s.exec('apply', {13: 'AeShotParams', 14: Fl(slider)}, a, pr, set(files), (0 if dcg else 1) if on is None else on, he, logs, e)
        assert isinstance(r, Fl); s.logs = logs; return round(float(r), 3)
N = App(sys.argv[1]); bad = 0
def check(name, got, exp, tol=.004):
    global bad
    ok = abs(got - exp) <= tol; bad += not ok; print('%-66s %+.3f %s' % (name, got, 'ok' if ok else 'EXPECTED %+.3f' % exp))
OFF, DAY = 'x96_uwev462_off.txt', 'x96_uwday465_off.txt'; L25 = math.log10(2.5)
def curve(T): return sum(-.25 * min(max(math.log10(max(T / k, 1)) / L25, 0), 1) for k in (1e9, 1e10))
check('50 MP, his living room 14:55:39 (T 8.66e9)', N.ev('4', 86.6, 100), -.25); print('  log:', N.logs); bad += 'TET=8660000000 ' not in N.logs[0]
check('50 MP, his balcony 14:56:06 (T 6.85e8)', N.ev('4', 6.85, 100), 0); check('50 MP, his yard 11:36 (1.78 ms ISO 72)', N.ev('4', 1.78, 72), 0)
for a, b, n in ((30, 2202, 'evening 22:23'), (30, 1546, 'evening 22:29'), (30, 2713, 'evening 21:29'), (30, 2584, 'evening 21:22')): check('50 MP, %s (%g ms ISO %d)' % (n, a, b), N.ev('4', a, b), -.5)
for a, b, n in ((30, 6400, 'evening 22:25, T 2.4e10'), (50, 6400, 'evening 21:23, T 4e10')): check('DCG, %s' % n, N.ev('4', a, b, dcg=1), -.5, .015)
prev = 0
for T in (5e8, 1e9, 1.2e9, 1.5e9, 2e9, 2.5e9, 5e9, 1e10, 1.6e10, 2e10, 2.5e10, 3e10, 4e10, 5e10, 1e11, 2e11, 3.5e11, 1e12):
    g = N.ev('4', T / 1e8, 100); check('50 MP, T = %.1e' % T, g, curve(T)); assert g <= prev + 1e-6; prev = g
    check('DCG,   T = %.1e (reported 8x)' % T, N.ev('4', T / 1e8, 800, dcg=1), curve(T))
check('slider +1.0, daylit room', N.ev('4', 86.6, 100, slider=1.0), .75); check('slider -0.7 outside', N.ev('4', 1.5, 72, slider=-.7), -.7)
check('HDR+ Enhanced, daylit room', N.ev('4', 86.6, 100, he=1), -.25); check('HDR+ Enhanced, evening', N.ev('4', 30, 2202, he=1), -.5); check('12 MP without DCG, daylit room', N.ev('4', 86.6, 100, on=0), -.25)
check('465 off: daylit room as X96_462', N.ev('4', 86.6, 100, files=[DAY]), -.5); check('462 off: no offset', N.ev('4', 30, 2202, files=[OFF]), 0)
check('manual shutter', N.ev('4', 30, 2202, extra={'X96MANUALNS': 'x'}), 0); check('no meter yet', N.ev('4', 30, 2202, drop=['X96VET']), 0); check('no lens id', N.ev('4', 30, 2202, drop=['X96ID']), 0)
if len(sys.argv) > 2:
    O = App(sys.argv[2]); n = 0
    for cam in ('1', '3', '5', '6', '9', '4'):
        for dcg in (0, 1):
            for he in (0, 1):
                for T in (1e8, 1e9, 1.6e9, 5e9, 2e10, 5e10, 2e11, 1e12):
                    for sl in (0, .4):
                        f = [DAY] if cam == '4' else []; x, y = N.ev(cam, T / 1e8, 100, dcg=dcg, he=he, slider=sl, files=f), O.ev(cam, T / 1e8, 100, dcg=dcg, he=he, slider=sl); n += 1; bad += x != y
    print('other lenses, and 14 mm with 465 off: new == parent in %d cases' % n, '' if not bad else 'MISMATCH'); check('parent, daylit room', O.ev('4', 86.6, 100), -.5)
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
