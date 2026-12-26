"""Host check for X96_491. python3 verify491.py SMALI489 SMALI490 SMALI491 GCAM_SMALI...        (smali of classes5; as for verify490.py)
 1. What our code tells GCam about a photo (every call of GCam's library, method by method) is that of 489 again: nothing chooses merge 3 in DCG.
 2. acquire.exit259: Android's crash buffer is read after an ordinary crash and after a native one, not after anything else.
 3. Whole photos with the phone of verify490.py: the ISO kept for the noise reduction follows the shutter, with movement and with a phone that lies still; otherwise it is the viewfinder's."""
import collections, re, sys
from pathlib import Path
A, B, C = map(Path, sys.argv[1:4]); R = Path(__file__).resolve().parent.parent; sys.dont_write_bytecode = True; bad = 0


def ok(what, good):
    global bad; bad += not good; print('%-6s %s' % ('ok' if good else 'WRONG', what))


def calls(d):
    o = collections.Counter()
    for p in d.rglob('*.smali'):
        m = ''
        for l in p.read_text().split('\n'):
            if l.startswith('.method'): m = l.split()[-1]
            elif 'GcamModuleJNI;->' in l and 'invoke' in l: o[p.stem, m, re.search(r'GcamModuleJNI;->(\w+)', l)[1]] += 1
    return o


a, b, c = calls(A), calls(B), calls(C); extra = sorted(set(b) - set(a)); print('       490 had more than 489:', ', '.join('%s.%s' % (x, z) for x, y, z in extra))
ok('calls of GCam\'s library: 489 %d, 491 %d, the same ones' % (sum(a.values()), sum(c.values())), a == c and {x for x, y, z in extra} == {'X96Lamp490'})
sets = sorted({'%s.%s' % (x, y.split('(')[0]) for x, y, z in c if re.search('merge_method|bento', z)}); print('       merge or Bento is set in:', ', '.join(sets))
ok('no trace of the DCG lamp part', not any('Lamp490' in p.read_text() or 'dcglamp490' in p.read_text() for p in C.rglob('*.smali')))

sys.argv = ['verify489.py', str(A), str(C)] + sys.argv[4:]; t = (R / 'X96_489/verify489.py').read_text().replace('Path(__file__).resolve().parent', 'Path(%r)' % str(R / 'X96_489')); g = {'__name__': 'x', '__file__': str(R / 'X96_489/verify489.py')}; exec(compile(t[:t.index('\nJOBS = [')], 'verify489.py', 'exec'), g)
START, NEW, OLD, Obj = g['START'], g['NEW'], g['OLD'], g['Obj']; HEAD = 'ApplicationExitInfo(timestamp=12/26/26, 4:03 PM pid=18492 user=0 process=org.codeaurora.snapcam '
CASES = (('app crash', 'reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0 importance=300', 2), ('native crash', 'reason=5 (APP CRASH(NATIVE)) subreason=0 (UNKNOWN) status=11 importance=100', 2), ('our own exit', 'reason=2 (SIGNALED) subreason=0 (UNKNOWN) status=9 importance=100', 0),
         ('closed by the user', 'reason=10 (USER REQUESTED) subreason=21 (FORCE STOP) status=0', 0), ('too many apps', 'reason=13 (OTHER KILLS BY SYSTEM) subreason=4 (TOO MANY EMPTY PROCS) status=0', 0), ('low memory', 'reason=3 (LOW_MEMORY) subreason=0 (UNKNOWN) status=9', 0))
for what, s, want in CASES:
    p = START(NEW, '3', 0); p.p.pop('X96EXIT259', None); real, said = p.invoke, []
    def invoke(kind, cls, sig, name, params, ret, v):
        if name == 'currentApplication': return Obj('Landroid/app/Application;')
        if name == 'getSystemService': return Obj('Landroid/app/ActivityManager;')
        if name == 'getPackageName': return 'org.codeaurora.snapcam'
        if name == 'getHistoricalProcessExitReasons': return p.jset([HEAD + s, HEAD + 'reason=4 (APP CRASH(EXCEPTION)) subreason=0 (UNKNOWN) status=0'])           # an older crash alone is no reason
        if name in ('dump258', 'crash261') and cls == 'Lacquire;': said.append(v[0]) if name == 'dump258' else None; return None
        return real(kind, cls, sig, name, params, ret, v)
    p.invoke = invoke; p.call('Lacquire;->exit259()V'); ok('last run ended by: %-20s -> %s' % (what, ' + '.join(x.split(', ')[1] for x in said) or 'nothing read'), len(said) == want and all(x.startswith('X96_464 crash of the previous run') for x in said))

G = sys.argv[3:]; sys.argv = ['verify490.py', str(A), str(C)] + G; t = (R / 'X96_490/verify490.py').read_text(); v = {'__name__': 'y', '__file__': str(R / 'X96_490/verify490.py')}; exec(compile(t[:t.index('\nKITCHEN = ')], 'verify490.py', 'exec'), v)
for lens in '3459':
    for he in (0, 1):
        for what, scene, lies in (('not known', v['NO'], 0), ('moves fast', v['MOVES'], 0), ('television', v['TV'], 0), ('still, phone lies', v['STILL'], 1)):
            v['now'].light = None; plan = [v['PLAN'](lens)] * (20 if he else 2); p = v['lamps'](lens, he); p.lamp = 6; p.scene, p.lie = scene, lies; p.press(he, plan); p.advance(1500); r = p.press(he, plan)
            m = [re.search(r': (\d+) ns ISO (\d+) (?:stay|-> (\d+) ns ISO (\d+))', x) for x in r['log'] if 'X96_490 ' in x and ' ns ISO ' in x]; k = [int(re.search(r'push iso=(\d+)', x)[1]) for x in r['log'] if 'NIGHT_SNAP push' in x]; vf = p.p['X96VISO'].v; want = [round(vf * int(q[4]) / int(q[2])) if q[4] else vf for q in m[-1:]]
            ok('lens %s %s, %s: %s -> noise reduction for ISO %s, viewfinder %d' % (lens, 'HDR+E ' if he else 'normal', what, m[-1][0][2:] if m else None, k, vf), len(k) == 1 and k == want)
print('ALL OK' if not bad else '%d WRONG' % bad); sys.exit(bool(bad))
