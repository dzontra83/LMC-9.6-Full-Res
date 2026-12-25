"""Host check for X96_466: interprets the built exif162() (with exif163 / tc172 as stubs) for every lens, mode and case.
Usage: python3 verify466.py classes5.dex [parent_classes5.dex]"""
import re, struct, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
f32 = lambda i: struct.unpack('<f', struct.pack('<I', i & 0xffffffff))[0]
class In(int): pass                                       # java.lang.Integer
class FA(list): pass                                      # float[]
class Tag:
    def __init__(s, k, v): s.k, s.v = k, v
class Pro:                                                # metadata of the reference frame
    def __init__(s, cam, black): s.cam, s.r = cam, {'SENSOR_DYNAMIC_BLACK_LEVEL': black, 'SENSOR_TIMESTAMP': 1, 'SENSOR_EXPOSURE_TIME': 2, 'SENSOR_SENSITIVITY': 3, 'CONTROL_POST_RAW_SENSITIVITY_BOOST': 4}
class Shot:
    def __init__(s, pro): s.f, s.g = pro, 77
class Exif(dict): pass
def prog(path):
    d = Dex(path); (mi,) = [m for m in d.code if d.dis(m).startswith('# Lacquire;->exif162(')]; P = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: P[int(m.group(1))] = (m.group(2), m.group(3))
    o = sorted(P); return P, dict(zip(o, o[1:]))
def run(pr, shot, ex, props=None, files=(), refuse=False):
    P, NX = pr; r = {6: shot, 7: ex}; pc = 0; last = None; logs = []; calls = []; props = props or {}
    for _ in range(500):
        op, arg = P[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; tgt = re.search(r'-> (\d+)$', arg)
        if op.startswith('if-'):
            a = r.get(g[0]); z = 0 if a is None else (a if isinstance(a, (int, float)) and not isinstance(a, In) else 1)
            c = {'eqz': z == 0, 'nez': z != 0, 'lez': z <= 0, 'gtz': z > 0}[op[3:]]; pc = int(tgt.group(1)) if c else NX[pc]; continue
        if op.startswith('goto'): pc = int(tgt.group(1)); continue
        if op == 'return-void': return ex.get('ISO'), logs, calls
        if op == 'const-string': r[g[0]] = eval(arg.split(',', 1)[1].strip())
        elif op == 'const': r[g[0]] = f32(int(arg.split(',')[1]))
        elif op.startswith('const'): r[g[0]] = int(arg.split(',')[1])
        elif op.startswith('sget'): r[g[0]] = {'J': 'ISO', 'F': 'ET'}.get(re.search(r';->(\w+):', arg).group(1)) if 'ExifInterface' in arg else re.search(r';->(\w+):', arg).group(1)
        elif op.startswith('iget'): r[g[0]] = getattr(r[g[1]], re.search(r';->(\w+):', arg).group(1))
        elif op == 'instance-of': assert arg.endswith('[F'); r[g[0]] = int(isinstance(r[g[1]], FA))
        elif op == 'aget': r[g[0]] = r[g[1]][r[g[2]]]
        elif op == 'cmpl-float': a, b = r[g[1]], r[g[2]]; r[g[0]] = -1 if a != a else (a > b) - (a < b)
        elif op == 'add-int/lit8': r[g[0]] = r[g[1]] + int(arg.split(',')[2])
        elif op == 'div-int/lit8': r[g[0]] = r[g[1]] // int(arg.split(',')[2])
        elif op in ('check-cast', 'new-instance', 'nop'): pass
        elif op.startswith('move-result'): r[g[0]] = last
        elif op.startswith('invoke'):
            v = [r.get(x) for x in g]; last = None
            if 'elapsedRealtimeNanos' in arg: last = 1
            elif 'getProperties' in arg: last = props
            elif '->flag154' in arg: last = int(v[0] in files)
            elif 'Lpro;->a(' in arg: last = v[0].r[v[1]]
            elif 'Lpro;->b(' in arg: last = v[0].cam
            elif 'Map;->get' in arg: last = v[0].get(v[1])
            elif 'Object;->equals' in arg: last = int(v[0] == v[1])
            elif 'ExifInterface;->b(' in arg: last = v[0].get(v[1])
            elif 'ExifInterface;->a(' in arg: last = v[0].get(v[1])
            elif 'ExifInterface;->i(' in arg: assert isinstance(v[2], In); last = None if refuse else Tag(v[1], v[2])
            elif 'ExifInterface;->y(' in arg: v[0][v[1].k] = v[1].v
            elif 'Integer;->intValue' in arg: assert isinstance(v[0], In); last = int(v[0])
            elif 'Integer;->valueOf' in arg: last = In(v[0])
            elif 'StringBuilder;-><init>' in arg: r[g[0]] = ['']
            elif 'StringBuilder;->append' in arg: v[0][0] += str(v[1]); last = v[0]
            elif 'StringBuilder;->toString' in arg: last = v[0][0]
            elif '->lg(' in arg: logs.append(v[0])
            elif '->exif163(' in arg or '->tc172(' in arg: calls.append(re.search(r'->(\w+)\(', arg).group(1)); assert v == [shot, ex]
            else: raise Exception((pc, arg))
        else: raise Exception((pc, op, arg))
        pc = NX[pc]
    raise Exception('no end')
N = prog(sys.argv[1]); O = prog(sys.argv[2]) if len(sys.argv) > 2 else None; bad = 0
DCG = lambda b=1022.5: FA([b] * 4)
def case(name, cam, black, iso, exp, **k):
    global bad
    mk = lambda: (Shot(None if cam is None else Pro(cam, black)), Exif({} if iso is None else {'ISO': In(iso), 'ET': '1/25'}))
    got, logs, calls = run(N, *mk(), **k); ok = got == exp and calls == ['tc172', 'exif163'] and sum('X96_466' in x for x in logs) == (exp != iso)
    if O: g0, l0, c0 = run(O, *mk(), **k); ok &= g0 == iso and c0 == calls and [x for x in logs if 'X96_466' not in x] == l0
    bad += not ok; print('%-62s %s -> %s %s' % (name, iso, got, 'ok' if ok else 'EXPECTED %s' % exp))
case('35 mm DCG, his photo 23.12. 21:49', '3', DCG(), 10133, 1267); case('35 mm DCG, daylight 24.12. 07:47', '3', DCG(1021.25), 462, 58)
case('85 mm DCG, his photo 21:30', '5', DCG(1030.75), 60614, 7577); case('14 mm DCG, his photo 21:28', '4', FA([1027.75, 1034.5, 1031.5, 1028.75]), 12951, 1619)
case('200 mm DCG: single gain, unchanged', '9', DCG(1025.75), 5818, 5818); case('front camera', '1', DCG(), 800, 800)
for c in '3459': case('50 MP / normal 12 MP, camera ' + c, c, FA([64.0] * 4), 685, 685)
case('no black level in the metadata', '3', None, 685, 685); case('no reference frame', None, None, 685, 685); case('no ISO tag', '3', DCG(), None, None)
case('manual ISO stays as set', '3', DCG(), 800, 800, props={'x96_manualiso238_off.txt': In(800)}); case('off file', '3', DCG(), 10133, 10133, files={'x96_dcgiso466_off.txt'})
case('tag refused by GCam', '3', DCG(), 10133, 10133, refuse=True); case('very low', '3', DCG(), 3, 1); case('NaN black', '3', DCG(float('nan')), 685, 685); case('highest tag value', '5', DCG(), 65000, 8125)
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
