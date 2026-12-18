#!/usr/bin/env python3
"""X96_369 tests: run the BUILT classes5.dex instructions (not a re-implementation) in a small Dalvik interpreter.

  python3 test369.py [classes5.dex]

1. bento192 (ZSL ShotParams): Bento off with merge 0 / 1 / 2 (lens pref, GR1), kept with -1 / 3 / 4, forced only in
   50 MP GR3 (and GR1 with x96_gr1_bento217_on.txt), never forced in 12 MP, HDR+e / off193 untouched, off file = 368.
2. evt231 (tele ZSL offset): -0.1 daylight, ramp to -0.3 at 1e10, -0.3 up to 2.5e11, ramp to 0 at 7e11, 0 beyond;
   continuous; the 10:31 shots' meters (4.09e10, 4.50e10) -> -0.3.
3. X96_368's tele first-shot cap still in place (balET254).
"""
import sys, struct as s
from pathlib import Path

D = Path(__file__).resolve().parent
data = Path(sys.argv[1] if len(sys.argv) > 1 else D / 'classes5.dex').read_bytes()
ctx = {'data': data, '__name__': 'x'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], ctx)
strings, types, methods, codes, ins, u4 = ctx['strings'], ctx['types'], ctx['methods'], ctx['codes'], ctx['ins'], ctx['u4']


def M(c, n): r = [i for i, m in enumerate(methods) if m[0] == c and m[1] == n]; assert len(r) == 1; return r[0]
def code(mi): co = codes[mi]; return list(s.unpack_from('<%dH' % u4(co + 12), data, co + 16))
def f32(x): return s.unpack('<f', s.pack('<f', x))[0]
def bits2f(v): return s.unpack('<f', s.pack('<I', v & 0xffffffff))[0]
def sx(v, n): return v - (1 << n) if v & (1 << (n - 1)) else v


class Obj:
    def __init__(self, cls, **kw): self.cls = cls; self.__dict__.update(kw)
class FloatO:
    def __init__(self, v): self.v = f32(v)
    def __eq__(self, o): return isinstance(o, FloatO) and o.v == self.v
    def __repr__(self): return repr(self.v)
class IntO:
    def __init__(self, v): self.v = v
    def __eq__(self, o): return isinstance(o, IntO) and o.v == self.v
    def __repr__(self): return str(self.v)


INSTANCE = {'Landroid/hardware/camera2/CaptureRequest;': lambda o: isinstance(o, Obj) and o.cls == 'CaptureRequest',
            'Ljava/lang/Integer;': lambda o: isinstance(o, IntO), 'Ljava/lang/Float;': lambda o: isinstance(o, FloatO),
            'Ljava/lang/Long;': lambda o: isinstance(o, int) and not isinstance(o, bool)}


class VM:
    def __init__(self, env): self.env = env; self.logs = []

    def call(self, mi, a):
        c, n, p = methods[mi]; e = self.env
        key = c + '->' + n
        if key == 'Lacquire;->flag154': return int(a[0] in e['files'])
        if key == 'Lacquire;->lg': self.logs.append(a[0]); return None
        if key == 'Ljava/lang/System;->getProperties': return e['props']
        if key == 'Ljava/util/Map;->get': return a[0].get(a[1])
        if key == 'Ljava/util/Map;->put': old = a[0].get(a[1]); a[0][a[1]] = a[2]; return old
        if key == 'Ljava/util/Map;->remove': return a[0].pop(a[1], None)
        if key in ('Lacquire;->balET212', 'Lacquire;->balISO212'):
            return (a[0] if n == 'balET212' else a[1])
        if key == 'Ljava/lang/Class;->forName':
            if a[0] not in e['classes']: raise RuntimeError('ClassNotFound ' + a[0])
            return Obj('Class', name=a[0])
        if key == 'Ljava/lang/Class;->getDeclaredField': return Obj('Field', owner=a[0].name, name=a[1])
        if key == 'Ljava/lang/reflect/Field;->get':
            assert a[1] == 0 or a[1] is None; e['reflect_get'] = e.get('reflect_get', 0) + 1
            return e['classes'][a[0].owner][a[0].name]
        if key == 'Ljava/lang/reflect/Field;->getInt':
            assert a[1] == 0 or a[1] is None; return e['classes'][a[0].owner][a[0].name]
        if key == 'Landroid/hardware/camera2/CaptureRequest;->get':
            assert a[1] is e['aekey']; return a[0].aec
        if key == 'Ljava/lang/Integer;->intValue': return a[0].v
        if key == 'Ljava/lang/Integer;->valueOf': return IntO(a[0])
        if key == 'Ljava/lang/Float;->floatValue': return a[0].v
        if key == 'Ljava/lang/Float;->valueOf': return FloatO(a[0])
        if key == 'Ljava/lang/Object;->equals': return int(a[0] == a[1])
        if key == 'Ljava/lang/StringBuilder;-><init>': a[0].buf = ''; return None
        if key == 'Ljava/lang/StringBuilder;->append': a[0].buf += str(a[1]); return a[0]
        if key == 'Ljava/lang/StringBuilder;->toString': return a[0].buf
        if key == 'Lacquire;->he': return int(e['he'])
        if key == 'Lacquire;->on': return int(e['on'])
        if key == 'Lmod/Fix/Pref;->MenuValue': return e['menu'][a[0]]
        if key == 'Lmod/lens/LensValue;->SetLensKeyValue': return a[0] + e['lens']
        if key == 'Ljava/lang/Math;->log10': import math; return math.log10(a[0])
        if key.startswith('Lcom/google/googlex/gcam/GcamModuleJNI;->ShotParams_bento_'):
            assert a[0] == a[1].ptr; e['jni'].append((n.split('_bento_')[1].replace('_set', ''), a[2])); return None
        raise AssertionError('unmocked ' + key + p)

    def run(self, mi, regs, start=0, stop=None):
        w = code(mi); pcs = dict(ins(w)); r = dict(regs); pc = start; res = None; steps = 0
        while True:
            steps += 1; assert steps < 5000
            if stop is not None and pc == stop: return ('stop', r)
            x = pcs[pc]; op = x[0] & 255; a = (x[0] >> 8) & 255; A4, B4 = (x[0] >> 8) & 15, x[0] >> 12; nxt = pc + len(x)
            if op in (0x0a, 0x0c): r[a] = res
            elif op == 0x0b: r[a] = res
            elif op == 0x01: r[A4] = r[B4]
            elif op == 0x04: r[A4] = r[B4]
            elif op == 0x12: r[A4] = sx(B4, 4)
            elif op == 0x13: r[a] = sx(x[1], 16)
            elif op == 0x14: r[a] = sx(x[1] | x[2] << 16, 32)
            elif op == 0x16: r[a] = sx(x[1], 16)
            elif op == 0x17: r[a] = sx(x[1] | x[2] << 16, 32)
            elif op == 0x1a: r[a] = strings[x[1]]
            elif op == 0x1f:
                t = types[x[1]]; v = r[a]
                assert v in (None, 0) or t not in INSTANCE or INSTANCE[t](v) or t.endswith('$Key;'), ('ClassCast', t, v)
            elif op == 0x20:
                t = types[x[1]]; v = r[B4]; r[A4] = int(v not in (None, 0) and INSTANCE[t](v))
            elif op == 0x22: r[a] = Obj(types[x[1]])
            elif op in (0x28,): nxt = pc + sx(a, 8)
            elif op == 0x29: nxt = pc + sx(x[1], 16)
            elif op in (0x2d, 0x2e):
                b, c = x[1] & 255, x[1] >> 8; fb, fc = r[b] if isinstance(r[b], float) else bits2f(r[b]), r[c] if isinstance(r[c], float) else bits2f(r[c])
                r[a] = -1 if fb < fc else (0 if fb == fc else 1)
            elif op == 0x31: b, c = x[1] & 255, x[1] >> 8; r[a] = (r[b] > r[c]) - (r[b] < r[c])
            elif 0x32 <= op <= 0x37:
                va, vb = r[A4], r[B4]; cond = [va == vb, va != vb, va < vb, va >= vb, va > vb, va <= vb][op - 0x32]
                if cond: nxt = pc + sx(x[1], 16)
            elif 0x38 <= op <= 0x3d:
                v = r[a]; v = 0 if v is None else (1 if not isinstance(v, (int, float)) else v)
                cond = [v == 0, v != 0, v < 0, v >= 0, v > 0, v <= 0][op - 0x38]
                if cond: nxt = pc + sx(x[1], 16)
            elif op in (0x0f, 0x10, 0x11): return ('ret', r[a])
            elif op == 0x0e: return ('ret', None)
            elif op in (0x6e, 0x70, 0x71, 0x72):
                n = x[0] >> 12; rr = [(x[2] >> (4 * i)) & 15 for i in range(min(n, 4))]
                pr = methods[x[1]][2]; params = []; q = 1
                while pr[q] != ')':                                      # parameter descriptors
                    j = q
                    while pr[j] == '[': j += 1
                    j = pr.index(';', j) + 1 if pr[j] == 'L' else j + 1
                    params.append(pr[q:j]); q = j
                argv = []; k = 0
                if op != 0x71: argv.append(r.get(rr[0])); k = 1
                for t_ in params:                                        # a wide value is passed in its low register
                    argv.append(r.get(rr[k])); k += 2 if t_ in ('J', 'D') else 1
                assert k == n, (methods[x[1]], n, k)
                res = self.call(x[1], argv)
            elif op == 0x18: r[a] = s.unpack('<d', s.pack('<4H', *x[1:5]))[0]
            elif op == 0x86: r[A4] = float(r[B4])
            elif op == 0x30: b, c = x[1] & 255, x[1] >> 8; r[a] = -1 if r[b] < r[c] else (0 if r[b] == r[c] else 1)
            elif op == 0xad: b, c = x[1] & 255, x[1] >> 8; r[a] = r[b] * r[c]
            elif op == 0xab: b, c = x[1] & 255, x[1] >> 8; r[a] = r[b] + r[c]
            elif op == 0x8c: r[A4] = f32(r[B4])
            elif op == 0x53: r[A4] = r[B4].ptr
            elif op == 0x81: r[A4] = r[B4]
            elif op == 0x82: r[A4] = f32(float(r[B4]))
            elif op == 0x84: r[A4] = sx(r[B4] & 0xffffffff, 32)
            elif op == 0x9d: b, c = x[1] & 255, x[1] >> 8; r[a] = r[b] * r[c]
            elif op == 0xa6: b, c = x[1] & 255, x[1] >> 8; r[a] = f32(r[b] + r[c])
            elif op == 0xa7: b, c = x[1] & 255, x[1] >> 8; r[a] = f32(r[b] - r[c])
            elif op == 0xb2: r[A4] = sx((r[A4] * r[B4]) & 0xffffffff, 32)
            elif op == 0xbd: r[A4] = r[A4] * r[B4]
            elif op == 0xbe: qa, qb = r[A4], r[B4]; qq = abs(qa) // abs(qb); r[A4] = qq if (qa < 0) == (qb < 0) else -qq
            elif op == 0xc9: r[A4] = f32(r[A4] / r[B4])
            else: raise AssertionError('opcode %#x at %d' % (op, pc))
            pc = nxt


checks = 0
def ok(cond, what):
    global checks
    assert cond, what
    checks += 1

# ---------------------------------------------------------------------------------------------- 1. Bento
BENTO = M('Lacquire;', 'bento192')
def bento(on, qs, merge, files=(), he=False, lens='_3'):
    env = {'on': on, 'he': he, 'files': set(files), 'lens': lens, 'jni': [], 'props': {},
           'menu': {'quick_save': qs, 'pref_merge_key' + lens: merge}}
    vm = VM(env); how, _ = vm.run(BENTO, {7: Obj('ShotParams', ptr=0x1234)})
    assert how == 'ret'
    return env['jni'], vm.logs
OFF = [('enabled', 0), ('force_apply', 0)]
FORCE = [('enabled', 1), ('force_apply', 1)]
j, l = bento(False, 2, 1)                                              # tester: 12 MP, stream GR3, Sabre
ok(j == OFF and any('merge 1' in x for x in l) and not any('BENTO_FORCE' in x for x in l), (j, l))
for m in (0, 2):
    j, l = bento(False, 3, m); ok(j == OFF and any('merge %d' % m in x for x in l), (m, j, l))
for m in (-1, 3, 4):                                                   # Default / Spatial RGB / Auto: GCam's own
    for qs in (0, 2, 3):
        j, l = bento(False, qs, m); ok(j == [] and l == [], (m, qs, j, l))
j, l = bento(True, 2, 1)                                               # 50 MP GR3: merge 3, forced as before
ok(j == FORCE and any('BENTO_FORCE' in x for x in l), (j, l))
j, l = bento(True, 3, 3)                                               # 50 MP GR1 = Sabre whatever the lens pref
ok(j == OFF and any('merge 1' in x for x in l), (j, l))
j, l = bento(True, 3, 1, files=['x96_gr1_bento217_on.txt'])            # GR1 opt-in: forced as before
ok(j == FORCE, j)
for qs in (0, 1):                                                      # 50 MP ER / SR: lens pref
    j, _ = bento(True, qs, 1); ok(j == OFF, (qs, j))
    j, _ = bento(True, qs, 3); ok(j == [], (qs, j))
j, l = bento(True, 3, 1, he=True); ok(j == [] and l == [], 'HDR+e untouched')
j, l = bento(False, 2, 1, files=['x96_bento_force_off193.txt']); ok(j == [] and l == [], 'off193: GCam setting')
j, l = bento(False, 2, 1, files=['x96_bento369_off.txt']); ok(j == FORCE, '369 off: 368 forced 12 MP GR3')
j, l = bento(True, 3, 1, files=['x96_bento369_off.txt']); ok(j == [], '369 off: 368 left GR1 alone')
j, l = bento(False, 0, 1, lens='_4'); ok(j == OFF, 'per-lens key read')

# ---------------------------------------------------------------------------------------------- 2. tele curve
EVT = M('Lacquire;', 'evt231')
def evt(T):
    how, v = VM({'props': {}, 'files': set()}).run(EVT, {6: int(T), 7: 0})
    return v if isinstance(v, float) else bits2f(v)
for T, want in [(5e8, -0.1), (2e9, -0.1), (1e10, -0.3), (2.3e10, -0.3), (3.6e10, -0.3), (4.09e10, -0.3),
                (4.5e10, -0.3), (6e10, -0.3), (1e11, -0.3), (2.49e11, -0.3), (7e11, 0.0), (1e12, 0.0)]:
    ok(abs(evt(T) - want) < 1e-3, (T, evt(T), want))
v = evt(4.4721e9); ok(abs(v - -0.2) < 2e-3, ('mid ramp', v))                    # sqrt(2e9 * 1e10)
v = evt(4.1833e11); ok(abs(v - -0.15) < 2e-3, ('night ramp kept', v))           # sqrt(2.5e11 * 7e11)
import math
prev = None; worst = 0
for k in range(0, 3001):
    T = 10 ** (8.5 + k * 0.0015); v = evt(T)
    if prev is not None: worst = max(worst, abs(v - prev))
    prev = v
ok(worst < 0.01, ('continuous', worst))

# ---------------------------------------------------------------------------------------------- 3. 368 still there
BET = M('Lacquire;', 'balET254')
how, e_ = VM({'props': {'X96ID': '5'}, 'files': set()}).run(BET, {12: 9999992, 13: 0, 14: 313, 15: 0})
ok(e_ == 20000000, e_)
print('test369: %d checks PASS' % checks)
