#!/usr/bin/env python3
"""X96_368 tests: run the BUILT classes5.dex instructions (not a re-implementation) in a small Dalvik interpreter.

  python3 test368.py [classes5.dex]

balET254 / balISO254: tele and teleconverter first 50 MP shot of a session -> 1/50 s, later shots 1/30 s, off file,
main camera / UW / manual / ISO <= 50 / 209 ISO-capped shutters unchanged, same ET x ISO, ET and ISO agree.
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

# ---------------------------------------------------------------------------------------------- 1. tele first shot
BET, BISO = M('Lacquire;', 'balET254'), M('Lacquire;', 'balISO254')
def bal(cam, et, iso, props, files=()):
    vm = VM({'props': props, 'files': set(files)})
    r0 = {12: et, 13: 0, 14: iso, 15: 0}
    t1, e = vm.run(BET, r0); t2, i = vm.run(BISO, r0)
    return e, i, vm.logs
for cam in ('5', '9'):
    p = {'X96ID': cam}
    e, i, logs = bal(cam, 9999992, 313, p)                              # 09:36:39 failure: vf 10 ms ISO 313
    ok(e == 20000000 and i == 156 and any('X96_368 tele: first' in l for l in logs), (cam, e, i, logs))
    e, i, logs = bal(cam, 12501028, 324, p)                             # its GCam plan frame 12.5 ms ISO 324
    ok(e == 20000000 and i == 202, (e, i))
    e, i, _ = bal(cam, 15014686, 396, p)                                # 10:04:59 failure: plan 15 ms ISO 396
    ok(e == 20000000 and i == 297, (e, i))
    p2 = {'X96ID': cam, 'X96FS368': 'X96FS368'}                         # second shot of the session
    e, i, logs = bal(cam, 12501028, 324, p2)
    ok(e == 33333333 and i == 121 and not any('X96_368' in l for l in logs), (e, i))  # = the 367 request (ISO 121)
    e, i, _ = bal(cam, 12501028, 324, {'X96ID': cam}, files=['x96_telefirst368_off.txt'])
    ok(e == 33333333 and i == 121, 'off file -> 367')
    e, i, _ = bal(cam, 25000000, 40, {'X96ID': cam})                    # ISO <= 50: no stretch at all
    ok(e == 25000000 and i == 40, (e, i))
    e, i, _ = bal(cam, 49444654, 800, {'X96ID': cam})                   # 209 ISO-capped 49 ms: unchanged
    ok(e == 49444654 and i == 800, (e, i))
    e, i, _ = bal(cam, 12501028, 324, {'X96ID': cam}, files=['x96_teleslow362_off.txt'])
    ok(e == 12501028 and i == 324, 'teleslow362 off: no tele stretch, as before')
e, i, logs = bal('3', 9999992, 313, {'X96ID': '3'})                     # main: 1/30 s, first shot or not
ok(e == 33333333 and i == 93 and not any('X96_368' in l for l in logs), (e, i))
e, i, _ = bal('4', 9999992, 313, {'X96ID': '4'})
ok(e == 33333333 and i == 93, 'UW unchanged')
e, i, _ = bal('5', 9999992, 313, {'X96ID': '5', 'X96MANUALNS': 1})
ok(e == 9999992 and i == 313, 'manual: no stretch')
for et, iso in [(9999992, 313), (10270252, 262), (21044104, 571), (8000000, 3200)]:
    e, i, _ = bal('5', et, iso, {'X96ID': '5'})
    ok(abs(e * i - et * iso) <= e, ('same ET x ISO', et, iso, e, i))

print('test368: %d checks PASS' % checks)
