#!/usr/bin/env python3
"""X96_375 test: run the BUILT code (not a re-implementation) in a small Dalvik interpreter, end to end:
GCam's Ltbt;->w from pc 1830 ('dynamicbl') to 1870 (black handed to FrameMetadata.w), with the classes5
acquire.apply prologue it now calls.

  python3 test375.py [classes2.dex classes5.dex]     (default: ./classes2.dex ./classes5.dex)
With X96_374's dex files the DCG cases must fail (GCam gets the XML's 1024).
"""
import sys, struct as s, math
from pathlib import Path
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D / '../../tools/dex'))
import dex   # noqa: E402
a2 = sys.argv[1] if len(sys.argv) > 2 else str(D / 'classes2.dex')
a5 = sys.argv[2] if len(sys.argv) > 2 else str(D / 'classes5.dex')
d2, d5 = dex.Dex(a2), dex.Dex(a5)
def find(dd, prefix):
    r = [i for i in range(len(dd.methods)) if dd.mname(i).startswith(prefix)]; assert len(r) == 1, prefix; return r[0]
TBT = find(d2, 'Ltbt;->w(Lpro;Lcom/google/googlex/gcam/GyroSampleVector;')
APPLY = find(d5, 'Lacquire;->apply(Ljava/lang/Object;Ljava/lang/Object;)')
W2 = list(d2.insns(TBT)[1]); W5 = list(d5.insns(APPLY)[1])
def starts(w):
    pc = 0
    while pc < len(w):
        yield pc; pc += dex.LEN[dex.FMT[w[pc] & 255]]
ORIG = [j for j in starts(W5) if W5[j] == 0x001a and d5.strings[W5[j + 1]] == 'installed_config'][0]
def sx(v, n): return v - (1 << n) if v & (1 << (n - 1)) else v
def f32(bits): return s.unpack('<f', s.pack('<I', bits & 0xffffffff))[0]
def jfloat(v): return 'NaN' if v != v else repr(float(v))
def jarr(a): return '[' + ', '.join(jfloat(x) for x in a) + ']'
class Long:
    def __init__(self, v): self.v = v


def isinst(v, t):
    if v is None: return False
    if t == '[F': return isinstance(v, list)
    if t == 'Ljava/lang/Long;': return isinstance(v, Long)
    if t == 'Ljava/util/function/BiFunction;': return v == 'acquire-instance'
    if t == 'Ljava/util/Map;': return isinstance(v, dict)
    raise AssertionError('instance-of ' + t)


def step_common(dd, w, pc, r, x, op, a, A4, B4):
    """Shared opcodes. Returns next pc or None if not handled."""
    nxt = pc + dex.LEN[dex.FMT[op]]
    if op == 0x00: return nxt
    if op == 0x07: r[A4] = r[B4]; return nxt
    if op == 0x12: r[A4] = sx(B4, 4); return nxt
    if op == 0x15: r[a] = f32(w[pc + 1] << 16); return nxt
    if op == 0x16: r[a] = sx(w[pc + 1], 16); r[a + 1] = 'hi'; return nxt
    if op == 0x1a: r[a] = dd.strings[w[pc + 1]]; return nxt
    if op == 0x1f:
        t = dd.types[w[pc + 1]]
        if r[a] is not None and not isinst(r[a], t): raise AssertionError('ClassCastException %s' % t)
        return nxt
    if op == 0x20: r[A4] = int(isinst(r[B4], dd.types[w[pc + 1]])); return nxt
    if op == 0x21: r[A4] = len(r[B4]); return nxt
    if op == 0x28: return pc + sx(x >> 8, 8)
    if op == 0x29: return pc + sx(w[pc + 1], 16)
    if op in (0x2d, 0x2e):
        b, c = r[w[pc + 1] & 255], r[w[pc + 1] >> 8]
        r[a] = (-1 if op == 0x2d else 1) if (b != b or c != c) else (b > c) - (b < c); return nxt
    if op == 0x31:
        b, c = r[w[pc + 1] & 255], r[w[pc + 1] >> 8]; r[a] = (b > c) - (b < c); return nxt
    if 0x32 <= op <= 0x37:
        b, c = r[A4], r[B4]
        ok = {0x32: b == c, 0x33: b != c, 0x34: b < c, 0x35: b >= c, 0x36: b > c, 0x37: b <= c}[op]
        return pc + sx(w[pc + 1], 16) if ok else nxt
    if 0x38 <= op <= 0x3d:
        v = r[a]; v = 0 if v is None else (1 if not isinstance(v, (int, float)) else v)
        ok = {0x38: v == 0, 0x39: v != 0, 0x3a: v < 0, 0x3b: v >= 0, 0x3c: v > 0, 0x3d: v <= 0}[op]
        return pc + sx(w[pc + 1], 16) if ok else nxt
    if op == 0x44: arr = r[w[pc + 1] & 255]; r[a] = arr[r[w[pc + 1] >> 8]]; return nxt
    if op == 0x81: r[A4] = r[B4]; r[A4 + 1] = 'hi'; return nxt
    if op == 0x9c: r[a] = r[w[pc + 1] & 255] - r[w[pc + 1] >> 8]; r[a + 1] = 'hi'; return nxt
    if op == 0xd8: r[a] = r[w[pc + 1] & 255] + sx(w[pc + 1] >> 8, 8); return nxt
    return None


def run_apply(key, value, env):
    r = {13: key, 14: value, 12: 'this'}; pc = 0; res = None
    for _ in range(2000):
        if pc == ORIG: return 'ORIG'
        x = W5[pc]; op = x & 255; a = (x >> 8) & 255; A4, B4 = (x >> 8) & 15, x >> 12
        if op in (0x0a, 0x0c): r[a] = res; pc += 1; continue
        if op == 0x0b: r[a] = res; r[a + 1] = 'hi'; pc += 1; continue
        if op == 0x11: return r[a]
        if op == 0x22: r[a] = {'sb': ''}; pc += 2; continue
        if op in (0x6e, 0x70, 0x71, 0x72):
            n = x >> 12; argv = [r.get((W5[pc + 2] >> (4 * i)) & 15) for i in range(n)]
            key_ = d5.mname(W5[pc + 1]).split('(')[0]
            if key_ == 'Lacquire;->on': res = int(env['on'])
            elif key_ == 'Lacquire;->flag154': res = int(argv[0] in env['files'])
            elif key_ == 'Lacquire;->lg': env['logs'].append(argv[0]); res = None
            elif key_ == 'Ljava/lang/System;->getProperties': res = env['props']
            elif key_ == 'Ljava/lang/System;->currentTimeMillis': res = env['now']
            elif key_ == 'Ljava/util/Map;->get': res = argv[0].get(argv[1])
            elif key_ == 'Ljava/util/Map;->put': argv[0][argv[1]] = argv[2]; res = None
            elif key_ == 'Ljava/lang/Long;->longValue': res = argv[0].v
            elif key_ == 'Ljava/lang/Long;->valueOf': res = Long(argv[0])
            elif key_ == 'Ljava/lang/StringBuilder;-><init>': res = None
            elif key_ == 'Ljava/lang/StringBuilder;->append':
                v = argv[1]; argv[0]['sb'] += 'null' if v is None else str(v); res = argv[0]
            elif key_ == 'Ljava/lang/StringBuilder;->toString': res = argv[0]['sb']
            elif key_ == 'Ljava/util/Arrays;->toString': res = jarr(argv[0])
            else: raise AssertionError('unmocked ' + key_)
            pc += 3; continue
        nxt = step_common(d5, W5, pc, r, x, op, a, A4, B4)
        if nxt is None: raise AssertionError('apply opcode %#x at %d' % (op, pc))
        pc = nxt
    raise AssertionError('apply: no return')


def run_tbt(dyn, lmc, env):
    """GCam's Ltbt;->w from 1830 to 1870; returns the 4 floats given to FrameMetadata.w and the apply calls."""
    r = {3: 'pro', 5: 'FrameMetadata', 7: 'pnu'}; pc = 1830; res = None; got = None; calls = []
    for _ in range(5000):
        if pc == 1870: assert W2[1870] == 0x2c28; return got, calls
        x = W2[pc]; op = x & 255; a = (x >> 8) & 255; A4, B4 = (x >> 8) & 15, x >> 12
        if op in (0x0a, 0x0c): r[a] = res; pc += 1; continue
        if op == 0x0b: r[a] = res; r[a + 1] = 'hi'; pc += 1; continue
        if op == 0x62: r[a] = d2.fields[W2[pc + 1]][2]; pc += 2; continue
        if op == 0x22: r[a] = {'fa': [None] * 4}; pc += 2; continue
        if op in (0x6e, 0x70, 0x71, 0x72):
            n = x >> 12; argv = [r.get((W2[pc + 2] >> (4 * i)) & 15) for i in range(n)]
            key_ = d2.mname(W2[pc + 1]).split('(')[0]
            if key_ == 'Lpro;->a': assert argv == ['pro', 'SENSOR_DYNAMIC_BLACK_LEVEL']; res = dyn
            elif key_ == 'Lmod/update_data;->getBlackLevel': assert argv == ['pnu', dyn]; res = lmc
            elif key_ == 'Ljava/lang/Class;->forName': assert argv == ['acquire']; res = 'acquire-class'
            elif key_ == 'Ljava/lang/Class;->newInstance': assert argv == ['acquire-class']; res = 'acquire-instance'
            elif key_ == 'Ljava/util/function/BiFunction;->apply':
                assert argv[0] == 'acquire-instance'; calls.append((argv[1], argv[2]))
                res = run_apply(argv[1], argv[2], env); assert res != 'ORIG'
            elif key_ == 'Lcom/google/googlex/gcam/FloatArray4;-><init>': res = None
            elif key_ == 'Lcom/google/googlex/gcam/FloatArray4;->b': res = 4
            elif key_ == 'Lcom/google/googlex/gcam/FloatArray4;->d': argv[0]['fa'][argv[1]] = argv[2]; res = None
            elif key_ == 'Lcom/google/googlex/gcam/FrameMetadata;->w': assert argv[0] == 'FrameMetadata'; got = list(argv[1]['fa']); res = None
            else: raise AssertionError('unmocked ' + key_)
            pc += 3; continue
        nxt = step_common(d2, W2, pc, r, x, op, a, A4, B4)
        if nxt is None: raise AssertionError('tbt opcode %#x at %d' % (op, pc))
        pc = nxt
    raise AssertionError('tbt: did not reach 1870')


TELE = [1028.5, 1028.0, 1028.25, 1030.75]; MAIN = [1021.5, 1021.25, 1021.5, 1021.75]; XML = [1024.0] * 4
B10 = [63.90625, 63.90625, 63.859375, 63.859375]; PRESET = [64.0] * 4
env = {'on': False, 'files': set(), 'props': {'X96ID': '5'}, 'now': 1_000_000, 'logs': []}
ok = 0
def check(name, dyn, lmc, want, logs_added, **kw):
    global ok
    for k, v in kw.items(): env[k] = v
    n0 = len(env['logs']); got, calls = run_tbt(dyn, lmc, env)
    assert got == want, (name, got, want)
    assert len(env['logs']) - n0 == logs_added, (name, env['logs'][n0:])
    assert (calls == []) == (dyn is None), (name, calls)
    ok += 1; print('ok  %-52s -> %s %s' % (name, jarr(got), ('| ' + env['logs'][-1]) if logs_added else ''))

check('tele DCG, XML manual 1024: driver black', TELE, XML, TELE, 1)
assert isinstance(env['props']['X96BL375'], Long) and env['props']['X96BL375'].v == 1_000_000
assert env['logs'][-1] == 'X96_375 DCG black from the camera driver [1028.5, 1028.0, 1028.25, 1030.75] cam 5 (XML / LMC: [1024.0, 1024.0, 1024.0, 1024.0])'
check('same burst 0.5 s later: driver black, no log', TELE, XML, TELE, 0, now=1_000_500)
check('1.999 s after the line: still no log', TELE, XML, TELE, 0, now=1_001_999)
check('2.6 s later: driver black, log again', TELE, XML, TELE, 1, now=1_002_600)
env['props']['X96ID'] = '3'
check('main DCG (driver 1021.5 < XML 1024)', MAIN, XML, MAIN, 1, now=1_010_000)
check('XML already black mode 1 (LMC returns the driver array)', MAIN, MAIN, MAIN, 0, now=1_010_100)
check('50 MP mode on(): LMC unchanged', TELE, XML, XML, 0, on=True, now=1_020_000)
check('10-bit stream (black ~64): LMC unchanged', B10, PRESET, PRESET, 0, on=False)
check('off file: LMC unchanged', TELE, XML, XML, 0, files={'x96_dcgblack375_off.txt'})
env['files'] = set()
check('driver gave no black (null): LMC, apply not called', None, XML, XML, 0)
check('NaN in the driver black: LMC', [1028.0, float('nan'), 1028.0, 1028.0], XML, XML, 0)
check('driver value 4096 (out of range): LMC', [1028.0, 1028.0, 4096.0, 1028.0], XML, XML, 0)
check('driver value 511.99 (below 512): LMC', [511.99, 1028.0, 1028.0, 1028.0], XML, XML, 0)
check('driver array of 3: LMC', [1028.0, 1028.0, 1028.0], XML, XML, 0)
check('driver 512.0 / 4095.9 (edges): driver', [512.0, 4095.9, 1028.0, 1028.0], XML, [512.0, 4095.9, 1028.0, 1028.0], 1, now=1_030_000)
env['props']['X96BL375'] = 'junk'
check('junk in the X96BL375 property: driver, log, fixed', TELE, XML, TELE, 1, now=1_030_100)
assert isinstance(env['props']['X96BL375'], Long)
for k in ('noise', 'installed_config', 'raw', None):
    assert run_apply(k, [1.0], env) == 'ORIG', k
ok += 1; print('ok  String / null keys go to the old dispatch untouched')
print('PASS', ok, 'checks')
