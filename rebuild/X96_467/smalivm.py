"""Small interpreter for the smali of classes5 (host checks): registers, exceptions, boxes, strings, maps; everything Android comes from the test."""
import re, struct
from pathlib import Path

W = {'I': 32, 'J': 64}
def s32(x): x &= 0xffffffff; return x - (1 << 32) if x >> 31 else x
def s64(x): x &= (1 << 64) - 1; return x - (1 << 64) if x >> 63 else x
def f2b(f): return struct.unpack('<i', struct.pack('<f', f))[0]
def b2f(b): return struct.unpack('<f', struct.pack('<i', s32(b)))[0]
def d2b(f): return struct.unpack('<q', struct.pack('<d', f))[0]
def b2d(b): return struct.unpack('<d', struct.pack('<q', s64(b)))[0]


class Box:
    def __init__(s, k, v): s.k, s.v = k, v
    def __eq__(s, o): return isinstance(o, Box) and (s.k, s.v) == (o.k, o.v)
    def __hash__(s): return hash((s.k, s.v))
    def __repr__(s): return {0: 'false', 1: 'true'}[s.v] if s.k == 'Boolean' else repr(s.v)
class Obj:
    def __init__(s, cls, **f): s.cls, s.f = cls, f
    def __repr__(s): return s.cls.strip('L;').split('/')[-1] + '@%x' % (id(s) & 0xffff)
class JClass(Obj):
    def __init__(s, name): super().__init__('Ljava/lang/Class;'); s.name = name
    def __repr__(s): return 'class ' + s.name
class Arr:
    def __init__(s, t, n): s.t, s.a = t, [0 if t in ('I', 'J', 'Z', 'B', 'S', 'C', 'F', 'D') else None] * n
class JThrow(Exception):
    def __init__(s, cls, msg='', cause=None): super().__init__(cls, msg); s.obj = Obj(cls, msg=msg, cause=cause)
def jstr(x):
    if x is None: return 'null'
    if isinstance(x, (str, Box)): return x if isinstance(x, str) else repr(x)
    if isinstance(x, list): return '[' + ', '.join(jstr(y) for y in x) + ']'
    if isinstance(x, Obj) and 'msg' in x.f: return (x.cls.strip('L;').replace('/', '.') + ': ' if x.cls.startswith('Ljava/') else '') + str(x.f['msg'])
    return repr(x)


def split_proto(p):
    a, r = re.match(r'\((.*?)\)(.*)', p).groups(); return re.findall(r'\[*(?:L[^;]+;|[A-Z])', a), r


class VM:
    def __init__(s, folder):
        s.m, s.super, s.static, s.fields, s.steps, s.count = {}, {}, {}, {}, 0, {}
        for p in sorted(Path(folder).glob('*.smali')):
            t = p.read_text(); c = re.search(r'^\.class .*?(L\S+;)$', t, re.M).group(1); s.super[c] = re.search(r'^\.super (\S+)', t, re.M).group(1)
            for m in re.finditer(r'^\.field ([^\n]*?)(\S+):(\S+)(?: = (.*))?$', t, re.M):
                if 'static' in m[1]: s.static[c + '->' + m[2] + ':' + m[3]] = s.lit(m[4]) if m[4] else (0 if m[3] in 'IJZBSCFD' else None)
                else: s.fields.setdefault(c, {})[m[2]] = 0 if m[3] in 'IJZBSCFD' else None
            for m in re.finditer(r'^\.method ([^\n]*?)(\S+)(\([^\n]*)\n(.*?)^\.end method', t, re.S | re.M): s.m[c + '->' + m[2] + m[3]] = [m[1], m[3], m[4], None]
    @staticmethod
    def lit(x):
        x = x.strip()
        if x.startswith('"'): return eval(x)
        x = x.split('#')[0].strip().rstrip('L').rstrip('t').rstrip('s')
        if x in ('true', 'false'): return int(x == 'true')
        if x == 'null': return None
        return int(x, 16) if '0x' in x else int(x)
    def compile(s, k):
        head, proto, body, _ = s.m[k]; I, L, C, D, cur = [], {}, [], {}, None; n = 0
        for l in body.split('\n'):
            l = l.strip()
            if not l or l.startswith('#'): continue
            if cur:
                if l.startswith('.end'): D[cur[0]] = cur[1]; cur = None
                else: cur[1].append(l)
                continue
            if l.startswith('.locals'): n = int(l.split()[1]); continue
            if l.startswith('.catch'):
                q = re.match(r'\.catch(all)? ?(\S+)? ?\{(\S+) \.\. (\S+)\} (\S+)', l); C.append((None if q[1] else q[2], q[3], q[4], q[5])); continue
            if l.startswith(('.array-data', '.packed-switch', '.sparse-switch')): cur = (lastlab, [l]); continue
            if l.startswith('.'): continue
            if l.startswith(':'): L[l] = len(I); lastlab = l; continue
            op, _, a = l.partition(' '); regs = None
            if op.startswith(('invoke', 'filled-new-array')):
                q = re.match(r'\{([^}]*)\}, (.*)', a); r = q[1]
                if '..' in r:
                    x, y = [z.strip() for z in r.split('..')]; regs = [x[0] + str(i) for i in range(int(x[1:]), int(y[1:]) + 1)]
                else: regs = [z.strip() for z in r.split(',') if z.strip()]
                I.append((op, regs, q[2])); continue
            if op == 'const-string': r, x = a.split(', ', 1); I.append((op, [r], eval(x))); continue
            I.append((op, [z.strip() for z in a.split(', ')] if a else [], None))
        params, ret = split_proto(proto); st = 'static' in head; regno = {}; i = 0; pmap = []
        if not st: regno['p0'] = n; i = 1; pmap.append(0)
        for t in params: pmap.append(i); i += 2 if t in 'JD' else 1
        for j in range(i): regno['p%d' % j] = n + j
        for j in range(n): regno['v%d' % j] = j
        out = []
        for op, a, ref in I: out.append((op, [regno.get(z, z) for z in a], ref))
        s.m[k][3] = (out, L, [(t, L[x], L[y], L[h]) for t, x, y, h in C], [n + j for j in pmap], n + i, D)
        return s.m[k][3]

    def find(s, cls, sig):
        while cls:
            if cls + '->' + sig in s.m: return cls + '->' + sig
            cls = s.super.get(cls)
    def new(s, cls):
        o = Obj(cls)
        c = cls
        while c in s.super: o.f.update({k: v for k, v in s.fields.get(c, {}).items() if k not in o.f}); c = s.super[c]
        return o
    def call(s, k, *args):
        code = s.m[k][3] or s.compile(k); I, L, C, pm, n, D = code; s.count[k] = s.count.get(k, 0) + 1
        r = [None] * n
        for p, v in zip(pm, args): r[p] = v
        pc = 0; last = None; exc = None
        while True:
            op, a, ref = I[pc]; s.steps += 1
            try:
                # ---- control
                if op.startswith('if-'):
                    y = op[3:]; x = r[a[0]]
                    if y.endswith('z'):
                        if y == 'eqz': c = x is None or (type(x) is int and x == 0)
                        elif y == 'nez': c = not (x is None or (type(x) is int and x == 0))
                        else: c = {'ltz': x < 0, 'gez': x >= 0, 'gtz': x > 0, 'lez': x <= 0}[y]
                        t = a[1]
                    else:
                        z = r[a[1]]; t = a[2]
                        if y in ('eq', 'ne'):
                            same = (x == z) if (type(x) is int and type(z) is int) else (x is z or (isinstance(x, str) and isinstance(z, str) and x == z) or (x is None and z == 0) or (z is None and x == 0))
                            c = same == (y == 'eq')
                        else: c = {'lt': x < z, 'ge': x >= z, 'gt': x > z, 'le': x <= z}[y]
                    pc = L[t] if c else pc + 1; continue
                if op.startswith('goto'): pc = L[a[0]]; continue
                if op.startswith('return'): return None if op == 'return-void' else r[a[0]]
                if op == 'throw': raise Raise(r[a[0]])
                # ---- calls
                if op.startswith('invoke'):
                    cls, _, sig = ref.partition('->'); name, _, pr = sig.partition('('); params, ret = split_proto('(' + pr)
                    vals = []; i = 0
                    if 'static' not in op: vals.append(r[a[0]]); i = 1
                    for t in params: vals.append(r[a[i]]); i += 2 if t in 'JD' else 1
                    last = s.invoke(op.split('/')[0][7:], cls, sig, name, params, ret, vals)
                elif op.startswith('move-result'): r[a[0]] = last
                elif op == 'move-exception': r[a[0]] = exc
                elif op.startswith('move'): r[a[0]] = r[a[1]]
                # ---- constants / objects
                elif op == 'const-string': r[a[0]] = ref
                elif op == 'const-class': r[a[0]] = s.cls(a[1])
                elif op.startswith('const'): r[a[0]] = s.lit(a[1])
                elif op == 'new-instance': r[a[0]] = s.new(a[1])
                elif op == 'new-array': r[a[0]] = Arr(a[2][1:], r[a[1]])
                elif op in ('filled-new-array', 'filled-new-array/range'): last = Arr(ref[1:], len(a)); last.a = [r[x] for x in a]
                elif op == 'array-length': r[a[0]] = len(s.nn(r[a[1]]).a)
                elif op.startswith('aget'): r[a[0]] = s.nn(r[a[1]]).a[r[a[2]]]
                elif op.startswith('aput'): s.nn(r[a[1]]).a[r[a[2]]] = r[a[0]]
                elif op == 'fill-array-data': r[a[0]].a = [s.lit(x) for x in D[a[1]][1:]]
                elif op == 'check-cast':
                    if not s.isa(r[a[0]], a[1], True): raise JThrow('Ljava/lang/ClassCastException;', '%r -> %s' % (r[a[0]], a[1]))
                elif op == 'instance-of': r[a[0]] = int(r[a[1]] is not None and s.isa(r[a[1]], a[2], False))
                elif op.startswith('sget'): r[a[0]] = s.static[a[1]] if a[1] in s.static else s.sget(a[1])
                elif op.startswith('sput'): s.static[a[1]] = r[a[0]]
                elif op.startswith('iget'): r[a[0]] = s.iget(s.nn(r[a[1]]), a[2])
                elif op.startswith('iput'): s.nn(r[a[1]]).f[a[2].split('->')[1].split(':')[0]] = r[a[0]]
                elif op in ('nop', 'monitor-enter', 'monitor-exit'): pass
                else: s.math(op, a, r)
                pc += 1
            except (JThrow, Raise) as e:
                exc = e.obj
                for t, x, y, h in C:
                    if x <= pc < y and (t is None or s.excisa(exc, t)): pc = h; break
                else: raise
    def math(s, op, a, r):
        m = re.match(r'(add|sub|mul|div|rem|and|or|xor|shl|shr|ushr|rsub)-(int|long|float|double)(/2addr|/lit8|/lit16)?$', op)
        if m:
            o, t, k = m.groups(); x, y = (r[a[0]], r[a[1]]) if k == '/2addr' else (r[a[1]], s.lit(a[2]) if k in ('/lit8', '/lit16') else r[a[2]])
            if op == 'rsub-int': x, y = r[a[1]], s.lit(a[2])
            if t in ('float', 'double'):
                g, h = (b2f, f2b) if t == 'float' else (b2d, d2b); x, y = g(x), g(y)
                r[a[0]] = h({'add': lambda: x + y, 'sub': lambda: x - y, 'mul': lambda: x * y, 'div': lambda: x / y if y else float('inf')}[o]()); return
            w = s32 if t == 'int' else s64; b = 31 if t == 'int' else 63
            if o in ('div', 'rem'):
                if y == 0: raise JThrow('Ljava/lang/ArithmeticException;', '/ by zero')
                q = abs(x) // abs(y); q = -q if (x < 0) != (y < 0) else q; v = q if o == 'div' else x - q * y
            else: v = {'add': lambda: x + y, 'sub': lambda: x - y, 'mul': lambda: x * y, 'and': lambda: x & y, 'or': lambda: x | y, 'xor': lambda: x ^ y, 'shl': lambda: x << (y & b),
                       'shr': lambda: x >> (y & b), 'ushr': lambda: (x & ((1 << (b + 1)) - 1)) >> (y & b), 'rsub': lambda: y - x}[o]()
            r[a[0]] = w(v); return
        if op == 'cmp-long': x, y = r[a[1]], r[a[2]]; r[a[0]] = (x > y) - (x < y); return
        m = re.match(r'cmp([lg])-(float|double)', op)
        if m:
            g = b2f if m[2] == 'float' else b2d; x, y = g(r[a[1]]), g(r[a[2]]); r[a[0]] = (-1 if m[1] == 'l' else 1) if x != x or y != y else (x > y) - (x < y); return
        m = re.match(r'(int|long|float|double)-to-(\w+)', op)
        if m:
            x = r[a[1]]; x = b2f(x) if m[1] == 'float' else b2d(x) if m[1] == 'double' else x
            def cl(v, n): v = 0 if v != v else max(-(1 << n), min((1 << n) - 1, v)); return int(v)
            r[a[0]] = {'int': lambda: s32(int(x)) if m[1] == 'long' else cl(x, 31), 'long': lambda: cl(x, 63), 'float': lambda: f2b(float(x)), 'double': lambda: d2b(float(x)),
                       'byte': lambda: ((x + 128) & 255) - 128, 'char': lambda: x & 0xffff, 'short': lambda: ((x + 32768) & 65535) - 32768}[m[2]](); return
        if op in ('neg-int', 'neg-long'): r[a[0]] = -r[a[1]]; return
        if op == 'neg-float': r[a[0]] = f2b(-b2f(r[a[1]])); return
        raise NotImplementedError(op)
    @staticmethod
    def nn(x):
        if x is None: raise JThrow('Ljava/lang/NullPointerException;')
        return x
    _cls = {}
    def cls(s, n):
        n = n if n.startswith(('L', '[')) or len(n) < 2 else 'L' + n.replace('.', '/') + ';'
        return s._cls.setdefault(n, JClass(n))
    def excisa(s, o, t): return t in ('Ljava/lang/Throwable;', 'Ljava/lang/Exception;') or o.cls == t
    def isa(s, x, t, cast):
        if x is None: return cast
        if isinstance(x, Box): return t in ('Ljava/lang/%s;' % x.k, 'Ljava/lang/Number;', 'Ljava/lang/Object;')
        if isinstance(x, str): return t in ('Ljava/lang/String;', 'Ljava/lang/CharSequence;', 'Ljava/lang/Object;')
        if isinstance(x, Arr): return t.startswith('[') or t == 'Ljava/lang/Object;'
        if isinstance(x, (list, dict, set)): return cast or t in ('Ljava/util/List;',)
        c = getattr(x, 'cls', None)
        while c:
            if c == t or t in getattr(x, 'impl', ()): return True
            c = s.super.get(c)
        return cast and not str(getattr(x, 'cls', '')).startswith('Ljava/lang')
    def iget(s, o, ref):
        n = ref.split('->')[1].split(':')[0]
        if n not in o.f: return s.igetx(o, ref)
        return o.f[n]
    def igetx(s, o, ref): raise NotImplementedError('iget ' + ref)
    def invoke(s, kind, cls, sig, name, params, ret, v):
        k = None
        if kind in ('virtual', 'interface') and isinstance(v[0], Obj): k = s.find(v[0].cls, sig)
        elif kind in ('static', 'direct', 'super'): k = s.find(cls, sig)
        if k and s.m[k][2].strip(): return s.call(k, *v)          # (native methods have no body)
        if kind != 'static' and name != '<init>': s.nn(v[0])
        return s.api(cls, name, params, ret, v, sig)
    # java.lang / java.util used by the code; the test overrides android()
    def api(s, cls, name, params, ret, v, sig):
        c = cls.strip('L;'); k = c.split('/')[-1] + '.' + name
        if name == '<init>':
            if c in ('java/util/ArrayList', 'java/util/concurrent/ConcurrentLinkedQueue', 'java/util/HashSet', 'java/util/concurrent/ConcurrentHashMap', 'java/lang/StringBuilder', 'java/util/HashMap'):
                v[0].f['d'] = {} if 'Map' in c else '' if 'Builder' in c else list(s.data(v[1])) if len(v) > 1 and isinstance(v[1], Obj) else []; return
            if c == 'java/lang/Object': return
        if c == 'java/lang/StringBuilder':
            if name == 'append':
                x = v[1]; t = params[0]
                x = b2f(x) if t == 'F' else b2d(x) if t == 'D' else {0: 'false', 1: 'true'}[x] if t == 'Z' else x
                v[0].f['d'] += str(x) if t in 'IJFDZ' else jstr(x); return v[0]
            if name == 'toString': return v[0].f['d']
        if c in ('java/lang/Integer', 'java/lang/Long', 'java/lang/Boolean', 'java/lang/Float', 'java/lang/Double', 'java/lang/Number'):
            K = c.split('/')[-1]
            if name == 'valueOf': return Box(K, b2f(v[0]) if K == 'Float' else b2d(v[0]) if K == 'Double' else v[0])
            if name.endswith('Value'): x = v[0].v; return f2b(x) if name[0] == 'f' else d2b(x) if name[0] == 'd' else int(x)
            if name.startswith('parse'):
                try: return int(v[0], v[1] if len(v) > 1 else 10)
                except ValueError: raise JThrow('Ljava/lang/NumberFormatException;', v[0])
            if name == 'toHexString': return '%x' % (v[0] & (0xffffffff if K == 'Integer' else (1 << 64) - 1))
        if name == 'equals': return int(v[0] == v[1] if isinstance(v[0], (str, Box)) else v[0] is v[1])
        if name == 'toString': return jstr(v[0])
        if name == 'getClass': return s.cls('Ljava/lang/%s;' % v[0].k if isinstance(v[0], Box) else 'Ljava/lang/String;' if isinstance(v[0], str) else getattr(v[0], 'cls', '?'))
        if name == 'hashCode' or k == 'System.identityHashCode': return id(v[-1]) & 0x7fffffff
        if c == 'java/lang/String':
            f = {'concat': lambda: v[0] + s.nn(v[1]), 'contains': lambda: int(s.nn(v[1]) in v[0]), 'indexOf': lambda: v[0].find(v[1]), 'startsWith': lambda: int(v[0].startswith(v[1])), 'endsWith': lambda: int(v[0].endswith(v[1])),
                 'replaceAll': lambda: re.sub(v[1], v[2], v[0]), 'substring': lambda: v[0][v[1]:v[2]] if len(v) > 2 else v[0][v[1]:], 'valueOf': lambda: jstr(v[0]) if params[0][0] in 'L[' else str(v[0]),
                 'length': lambda: len(v[0]), 'isEmpty': lambda: int(not v[0]), 'trim': lambda: v[0].strip(), 'split': lambda: s.arr('Ljava/lang/String;', re.split(v[1], v[0]))}.get(name)
            if f: return f()
        d = v[0].f.get('d') if v and isinstance(v[0], Obj) else None
        if isinstance(d, (dict, list)):
            if isinstance(d, dict):
                f = {'get': lambda: d.get(v[1]), 'put': lambda: s.mput(d, v[1], v[2]), 'remove': lambda: d.pop(v[1], None), 'containsKey': lambda: int(v[1] in d), 'clear': d.clear, 'size': lambda: len(d),
                     'putIfAbsent': lambda: d.get(v[1]) if v[1] in d else s.mput(d, v[1], v[2]), 'isEmpty': lambda: int(not d)}.get(name)
            else:
                def rm():
                    for i, x in enumerate(d):
                        if x is v[1]: del d[i]; return 1
                    return 0
                f = {'get': lambda: d[v[1]], 'add': lambda: (d.append(v[1]), 1)[1], 'offer': lambda: (d.append(v[1]), 1)[1], 'size': lambda: len(d), 'poll': lambda: d.pop(0) if d else None,
                     'peek': lambda: d[0] if d else None, 'remove': rm, 'clear': d.clear, 'isEmpty': lambda: int(not d), 'iterator': lambda: Obj('Ljava/util/Iterator;', it=list(d))}.get(name)
            if f: return f()
        if k == 'Iterator.hasNext': return int(bool(v[0].f['it']))
        if k == 'Iterator.next': return v[0].f['it'].pop(0)
        return s.android(c, name, params, ret, v, sig)
    @staticmethod
    def mput(d, k, x):
        if k is None or x is None: raise JThrow('Ljava/lang/NullPointerException;', 'map')
        o = d.get(k); d[k] = x; return o
    @staticmethod
    def data(o): return o.f['d']
    @staticmethod
    def arr(t, l): x = Arr(t, 0); x.a = list(l); return x
    def lst(s, l): return Obj('Ljava/util/ArrayList;', d=list(l))
    def sget(s, ref):
        if ref.endswith('->TYPE:Ljava/lang/Class;'): return s.cls({'Integer': 'I', 'Long': 'J', 'Boolean': 'Z', 'Float': 'F'}[ref.split(';')[0].split('/')[-1]])
        return s._cls.setdefault('static ' + ref, Obj('Lstatic;', msg=ref.split('->')[1].split(':')[0]))
    def android(s, c, name, params, ret, v, sig): raise NotImplementedError(c + '.' + name + sig)


class Raise(Exception):
    def __init__(s, o): super().__init__(o); s.obj = o
