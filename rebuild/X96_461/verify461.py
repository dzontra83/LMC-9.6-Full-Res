"""Host check for X96_461: interprets the built fire150 (418 check to the end of the burst submission) and result150 (start to the
exposure lookup) for whole shot sequences. Usage: python3 verify461.py classes5.dex [460]   (460 = expect the parent's behaviour)"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import Dex
d = Dex(sys.argv[1]); PARENT = len(sys.argv) > 2
def prog(name):
    (mi,) = [m for m in d.code if d.dis(m).startswith('# %s(' % name)]; P = {}
    for l in d.dis(mi).splitlines()[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: P[int(m.group(1))] = (m.group(2), m.group(3))
    o = sorted(P); return P, dict(zip(o, o[1:]))
FIRE, RES = prog('Lacquire;->fire150'), prog('LX96C;->result150')
def at(P, text, after=-1): return [k for k in sorted(P[0]) if k > after and P[0][k][0] == 'const-string' and text in P[0][k][1]][0]
F0 = at(FIRE, "'x96_dec418_off.txt'"); F1 = at(FIRE, "'x96_nightsnap443_off.txt'", F0)
R1 = [k for k in sorted(RES[0]) if 'SENSOR_EXPOSURE_TIME' in RES[0][k][1]][0]
class O:
    def __init__(s, n): s.n = n
    def __repr__(s): return s.n
class Cam:
    """phone + app state: system properties, marker files, HDR+E pref, camera session"""
    def __init__(s, lens='3', he=0, files=()):
        s.props = {'X96P358': 'P358', 'X96M358': 9, 'X96H': O('handler'), 'X96GEN150': O('gen'), 'X96CAM': lens, 'X96Y413': O('yuv')}
        s.he, s.files, s.out, s.log = he, set(files), [], []; s.reopen()
    def reopen(s): s.ses = O('session')
    def exec(s, P, r, pc, end):
        P, NX = P; last = None; props = s.props
        for _ in range(4000):
            if pc == end: return r
            op, arg = P[pc]; g = [int(x) for x in re.findall(r'\bv(\d+)', arg)]; tgt = re.search(r'-> (\d+)$', arg)
            if op.startswith('if-'):
                a = r.get(g[0]); y = op.split('-')[1]
                if y in ('eqz', 'nez'): c = (not a) if y == 'eqz' else bool(a)
                elif y == 'gtz': c = a > 0
                elif y in ('eq', 'ne'): c = (a is r.get(g[1])) if y == 'eq' else (a is not r.get(g[1]))
                else: c = {'lt': a < r[g[1]], 'ge': a >= r[g[1]]}[y]
                pc = int(tgt.group(1)) if c else NX[pc]; continue
            if op.startswith('goto'): pc = int(tgt.group(1)); continue
            if op.startswith('const-string'): r[g[0]] = eval(arg.split(',', 1)[1].strip())
            elif op == 'const-class': r[g[0]] = O('class')
            elif op.startswith('const'): r[g[0]] = int(arg.split(',')[1])
            elif op.startswith('invoke'):
                v = [r.get(x) for x in g]; last = O('x')
                if '->flag154' in arg: last = int(v[0] in s.files)
                elif '->he()' in arg: last = s.he
                elif '->lg(' in arg: s.log.append(v[0]); last = None
                elif 'getProperties' in arg: last = props
                elif 'Map;->put' in arg:
                    if v[0] == 'P358': last = None                       # X96P358.put('burst') is null on this lens (390)
                    else: last = v[0].get(v[1]); v[0][v[1]] = v[2]
                elif 'Map;->get' in arg: last = v[0].get(v[1])
                elif 'Map;->remove' in arg: last = v[0].pop(v[1], None)
                elif 'Object;->equals' in arg: last = int(v[0] == v[1])
                elif 'ArrayList;-><init>' in arg: r[g[0]] = []
                elif 'List;->add' in arg: v[0].append(v[1]); last = 1
                elif 'List;->size' in arg: last = len(v[0])
                elif 'List;->get' in arg: last = v[0][v[1]]
                elif 'Integer;->intValue' in arg: last = v[0]
                elif 'Integer;->valueOf' in arg or 'Long;->valueOf' in arg: last = v[0]
                elif 'CameraCaptureSession;->captureBurst(' in arg: s.out.append(('burst', len(v[1]))); assert v[0] is s.ses
                elif 'CameraCaptureSession;->capture(' in arg: s.out.append(('418', 1)); assert v[0] is s.ses
                elif 'Method;->invoke' in arg: s.out.append(('held', len(v[2][0].f)))
            elif op.startswith('move-result'): r[g[0]] = last
            elif op.startswith('move'): r[g[0]] = r.get(g[1])
            elif op == 'instance-of': x = r.get(g[1]); r[g[0]] = int(isinstance(x, int) if 'Integer' in arg else x is not None)
            elif op == 'new-instance': r[g[0]] = O('new')
            elif op == 'new-array': r[g[0]] = [None] * r[g[1]]
            elif op == 'aput-object': r[g[1]][r[g[2]]] = r[g[0]]
            elif op == 'iput-object': r[g[1]].f = r[g[0]]
            elif op == 'sget-object': r[g[0]] = O('static')
            elif op == 'add-int/lit8': r[g[0]] = r[g[1]] + int(arg.split(',')[2])
            elif op in ('check-cast', 'nop'): pass
            elif op == 'sub-int': r[g[0]] = r[g[1]] - r[g[2]]
            elif op == 'return-void': return r
            else: raise Exception((pc, op, arg))
            pc = NX[pc]
        raise Exception('no end')
    def press(s):
        s.out, s.log = [], []; s.cb = O('X96C'); s.props['X96CB148'] = s.cb
        keep = {5: O('handler'), 9: s.props, 10: s.ses, 13: O('request')}
        r = s.exec(FIRE, {0: s.cb, 1: 9, 2: [], **keep}, F0, F1)
        assert r[9] is s.props and r[10] is s.ses and r[5] is keep[5] and len(r[2]) == 9        # what the rest of fire150 uses
        return s.out
    def result(s):
        s.out = []; s.exec(RES, {6: s.cb, 7: s.ses, 8: O('req'), 9: O('res')}, 0, R1); return s.out
    def fail(s): s.props.pop('X96W411', None)            # onCaptureFailed / onCaptureBufferLost / aborted / 366 restart
    def shot(s): a = s.press(); return a, s.result(), s.result()
D, B = ('418', 1), ('burst', 9); W1, W2 = ('burst', 1), ('burst', 8); H1 = ('held', 1)
bad = 0
def check(name, got, new, old=None):
    global bad
    exp = old if PARENT and old is not None else new; ok = got == exp; bad += not ok
    print('%-62s %s %s' % (name, got, 'ok' if ok else 'EXPECTED %s' % (exp,)))
fast, wait, uw_fast, uw_wait, warm = ([D, B], [], []), ([D, W1], [W2], []), ([B], [], []), ([W1], [W2], []), ([B], [], [])
for lens, a, b in (('3', fast, wait), ('5', fast, wait), ('4', uw_fast, uw_wait), ('9', uw_fast, uw_wait)):
    c = Cam(lens); check('cam %s normal, first shot' % lens, c.shot(), a, b); check('cam %s normal, second shot' % lens, c.shot(), warm)
    check('cam %s normal, third shot' % lens, c.shot(), warm)
    c.reopen(); check('cam %s normal, after reopening' % lens, c.shot(), a, b); check('cam %s normal, next' % lens, c.shot(), warm)
c = Cam('3', he=1); check('HDR+E, first shot: still waits', c.shot(), ([D, H1], [W2], [])); check('HDR+E, second shot', c.shot(), ([('held', 9)], [], []))
c = Cam('3'); c.shot(); c.he = 1; check('HDR+E after a normal shot', c.shot(), ([('held', 9)], [], []))
c = Cam('3', he=1); c.shot(); c.he = 0; check('normal after an HDR+E shot', c.shot(), warm)
c = Cam('3'); c.shot(); c.fail(); check('normal, shot after a lost frame: protected again', c.shot(), fast, wait); check('  and the one after', c.shot(), warm)
c = Cam('3'); a = c.press(); c.fail(); b = c.result(); check('first shot loses a frame before its first result', (a, b), ([D, B], []), ([D, W1], [W2])); check('  next shot (as 460)', c.shot(), warm)
c = Cam('3'); c.shot(); c.press(); c.fail(); c.result(); check('second shot loses its first frame: next one protected', c.shot(), fast, wait)
c = Cam('3'); c.press(); check('first shot without any result: next one protected', c.shot(), fast, wait)
c = Cam('3', files=['x96_wait461_on.txt']); check('x96_wait461_on.txt: 460 behaviour, first', c.shot(), wait); check('  second', c.shot(), warm)
c = Cam('3', files=['x96_gentle329_off.txt']); check('x96_gentle329_off.txt, first', c.shot(), fast); check('  second (418 again, as 460)', c.shot(), fast)
c = Cam('3', files=['x96_dec418_off.txt']); check('x96_dec418_off.txt, first', c.shot(), uw_fast, uw_wait)
c = Cam('3'); c.shot(); n = c.log[:]; c.reopen(); c.press(); print('log, first shot :', [x[:110] for x in c.log]); c.result(); c.press(); print('log, second shot:', c.log)
print('FAILED %d' % bad if bad else 'all ok'); sys.exit(bool(bad))
