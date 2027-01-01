"""Java class files -> smali, without D8 and apktool (own code). For small classes of ours: javac makes the class files, this writes what pysmali.py puts into a dex.
Plain and mechanical: local variable i of the JVM is register 6 + i, place d of its stack is the register behind them, v0 to v5 are for work. Arguments of a call lie side by side on the stack, so every call is a /range one.
Needs javac with --release 8 -XDstringConcat=inline -g:none (no invokedynamic, no nests). What it does not know stops it: nothing is left out silently.
python3 java2smali.py OUT_DIR FILE.class ..       check(out): registers under 256"""
import struct, sys
from pathlib import Path
T0 = 6                                                                                                # registers for work
WIDE = 'JD'


class Cls:
    def __init__(s, b):
        assert b[:4] == b'\xca\xfe\xba\xbe'; s.b = b; n, = struct.unpack_from('>H', b, 8); s.cp = [None] * n; o = 10; i = 1
        while i < n:
            t = b[o]; o += 1
            if t == 1: l, = struct.unpack_from('>H', b, o); s.cp[i] = (t, mutf(b[o + 2:o + 2 + l])); o += 2 + l
            elif t == 3: s.cp[i] = (t, struct.unpack_from('>i', b, o)[0]); o += 4
            elif t == 4: s.cp[i] = (t, struct.unpack_from('>I', b, o)[0]); o += 4
            elif t == 5: s.cp[i] = (t, struct.unpack_from('>q', b, o)[0]); o += 8; i += 1
            elif t == 6: s.cp[i] = (t, struct.unpack_from('>Q', b, o)[0]); o += 8; i += 1
            elif t in (7, 8): s.cp[i] = (t, struct.unpack_from('>H', b, o)[0]); o += 2
            elif t in (9, 10, 11, 12): s.cp[i] = (t, *struct.unpack_from('>HH', b, o)); o += 4
            else: raise ValueError('constant of kind %d: compile with --release 8 -XDstringConcat=inline' % t)
            i += 1
        s.acc, th, su, ni = struct.unpack_from('>HHHH', b, o); o += 8; s.name, s.sup = s.cls(th), s.cls(su); s.ifs = [s.cls(x) for x in struct.unpack_from('>%dH' % ni, b, o)]; o += 2 * ni; s.fields, s.methods = [], []
        for k in (s.fields, s.methods):
            c, = struct.unpack_from('>H', b, o); o += 2
            for _ in range(c):
                a, nm, d, na = struct.unpack_from('>HHHH', b, o); o += 8; at = {}
                for _ in range(na): an, al = struct.unpack_from('>HI', b, o); at[s.cp[an][1]] = b[o + 6:o + 6 + al]; o += 6 + al
                k.append((a, s.cp[nm][1], s.cp[d][1], at))
    def cls(s, i): n = s.cp[s.cp[i][1]][1]; return n if n[0] == '[' else 'L%s;' % n
    def ref(s, i): _, c, nt = s.cp[i]; _, n, d = s.cp[nt]; return s.cls(c), s.cp[n][1], s.cp[d][1]


def mutf(b):
    o, i = [], 0
    while i < len(b):
        c = b[i]
        if c < 0x80: o.append(c); i += 1
        elif c >> 5 == 6: o.append((c & 31) << 6 | b[i + 1] & 63); i += 2
        else: o.append((c & 15) << 12 | (b[i + 1] & 63) << 6 | b[i + 2] & 63); i += 3
    return ''.join(map(chr, o))
def quote(t):
    r = ''
    for c in t: r += {'"': '\\"', '\\': '\\\\', '\n': '\\n', '\t': '\\t', '\r': '\\r', "'": "\\'"}.get(c) or (c if ' ' <= c <= '~' else '\\u%04x' % ord(c))
    return '"%s"' % r
def args(d):
    o, i = [], 1
    while d[i] != ')':
        j = i
        while d[j] == '[': j += 1
        j = d.index(';', j) + 1 if d[j] == 'L' else j + 1; o.append(d[i:j]); i = j
    return o, d[i + 1:]
FLAG = [(1, 'public'), (2, 'private'), (4, 'protected'), (8, 'static'), (16, 'final')]
def flags(a, kind):
    r = [n for v, n in FLAG if a & v]
    if kind == 'm': r += [n for v, n in ((0x40, 'bridge'), (0x80, 'varargs'), (0x100, 'native'), (0x400, 'abstract'), (0x1000, 'synthetic')) if a & v]; r += ['declared-synchronized'] if a & 0x20 else []
    elif kind == 'f': r += [n for v, n in ((0x40, 'volatile'), (0x80, 'transient'), (0x1000, 'synthetic')) if a & v]
    else: r += [n for v, n in ((0x200, 'interface'), (0x400, 'abstract'), (0x1000, 'synthetic')) if a & v]
    return ' '.join(r)
cat = lambda t: 2 if t[0] in WIDE else 1
mv = lambda t: 'move-wide/from16' if t[0] in WIDE else 'move/from16' if t[0] in 'IFZBSC' else 'move-object/from16'
ELEM = {'Z': '-boolean', 'B': '-byte', 'S': '-short', 'C': '-char', 'J': '-wide', 'D': '-wide', 'L': '-object', '[': '-object', 'I': '', 'F': ''}


class Method:
    def __init__(s, c, acc, name, desc, at):
        s.c, s.acc, s.name, s.desc = c, acc, name, desc; s.out = ['.method %s' % ' '.join(x for x in (flags(acc, 'm'), 'constructor' if name[0] == '<' else '', name + desc) if x)]
        if acc & 0x20 and not acc & 0x500: raise ValueError('synchronized method %s: write a block' % name)
        if 'Code' not in at: s.out.append('.end method'); return
        b = at['Code']; ms, ml, cl = struct.unpack_from('>HHI', b); s.code = b[8:8 + cl]; o = 8 + cl; n, = struct.unpack_from('>H', b, o); o += 2; s.ex = [struct.unpack_from('>HHHH', b, o + 8 * i) for i in range(n)]
        s.S = T0 + ml; s.regs = s.S + ms + 1; assert s.regs < 240, name; s.work(ml)
    def work(s, ml):
        """follows the code along every way until the types of variables and stack no longer change; the text of an instruction is the one of its last visit"""
        A, ret = args(s.desc); A = ([] if s.acc & 8 else [s.c.name]) + A; loc = [None] * (ml + 2); pre = []; r = p = 0
        for t in A: pre.append('%s v%d, p%d' % (mv(t), T0 + r, p)); loc[r] = t; r += cat(t); p += cat(t)
        s.at = {0: (loc, [])}; s.txt = {}; s.lab = {x for e in s.ex for x in e[:3]}; s.data = {}; s.nx = {}; s.todo = [0]
        def hand(i):
            for a, z, h, t in s.ex:
                if a <= i < z: s.flow(h, s.L, [s.c.cls(t) if t else 'Ljava/lang/Throwable;'])
        while s.todo:
            i = s.todo.pop(); L, K = s.at[i]; s.L, s.K, s.o = list(L), list(K), []; hand(i); go, nxt = s.op(i); hand(i); s.txt[i] = s.o; s.nx[i] = nxt if go else None     # what a store leaves is seen by its handler too
            if go: s.flow(nxt, s.L, s.K)
        s.write(pre)
    def flow(s, t, L, K):
        """this state reaches t; where two ways differ, a variable is unknown there"""
        if t not in s.at: s.at[t] = (list(L), list(K)); s.todo.append(t); return
        l, k = s.at[t]; assert len(k) == len(K), (s.name, t, k, K); ch = False
        for old, new, must in ((l, L, 0), (k, K, 1)):
            for i, (x, y) in enumerate(zip(old, new)):
                if x != y and x is not None: n = join(x, y); assert n or not must, (s.name, t, x, y); ch |= n != x; old[i] = n
        if ch: s.todo.append(t)
    # ---- stack
    def pos(s, d): return s.S + sum(cat(t) for t in s.K[:d])
    def push(s, t): r = s.pos(len(s.K)); s.K.append(t); return r
    def pop(s): t = s.K.pop(); return s.pos(len(s.K)), t
    def e(s, *l): s.o.extend(l)
    def jump(s, t): s.lab.add(t); s.flow(t, s.L, s.K); return ':l_%x' % t
    def const(s, r, v, wide=False):
        if wide: s.e('const-wide/16 v%d, %s' % (r, hx(v)) if -32768 <= v < 32768 else 'const-wide/32 v%d, %s' % (r, hx(v)) if -2**31 <= v < 2**31 else 'const-wide v%d, %sL' % (r, hx(v)))
        else: s.e('const/16 v%d, %s' % (r, hx(v)) if -32768 <= v < 32768 else 'const v%d, %s' % (r, hx(v)))
    def bin(s, n, t, out=None):
        r2, t2 = s.pop(); r1, t1 = s.pop(); r = s.push(out or t); s.e('%s v%d, v%d, v%d' % (n, r, r1, r2))
    def un(s, n, t):
        """both registers of these are small ones"""
        r1, t1 = s.pop(); s.e('%s v0, v%d' % (mv(t1), r1), '%s v2, v0' % n); r = s.push(t); s.e('%s v%d, v2' % (mv(t), r))
    def op(s, i):
        c, K = s.code, s.K; o = c[i]; u1 = lambda k=1: c[i + k]; s2 = lambda k=1: struct.unpack_from('>h', c, i + k)[0]; u2 = lambda k=1: struct.unpack_from('>H', c, i + k)[0]; n = i + 1
        if o == 0: pass
        elif o == 1: s.const(s.push('N'), 0)
        elif o <= 8: s.const(s.push('I'), o - 3)
        elif o <= 10: s.const(s.push('J'), o - 9, True)
        elif o <= 13: s.const(s.push('F'), struct.unpack('>i', struct.pack('>f', o - 11))[0])
        elif o <= 15: s.const(s.push('D'), struct.unpack('>q', struct.pack('>d', o - 14))[0], True)
        elif o == 16: s.const(s.push('I'), struct.unpack_from('>b', c, i + 1)[0]); n += 1
        elif o == 17: s.const(s.push('I'), s2()); n += 2
        elif o in (18, 19, 20):
            k = s.c.cp[u1() if o == 18 else u2()]; n += 1 if o == 18 else 2
            if k[0] == 3: s.const(s.push('I'), k[1])
            elif k[0] == 4: s.const(s.push('F'), k[1] - (k[1] >> 31 << 32))
            elif k[0] == 5: s.const(s.push('J'), k[1], True)
            elif k[0] == 6: s.const(s.push('D'), k[1] - (k[1] >> 63 << 64), True)
            elif k[0] == 8: s.e('const-string v%d, %s' % (s.push('Ljava/lang/String;'), quote(s.c.cp[k[1]][1])))
            else: nm = s.c.cp[k[1]][1]; s.e('const-class v%d, %s' % (s.push('Ljava/lang/Class;'), nm if nm[0] == '[' else 'L%s;' % nm))
        elif 21 <= o <= 45: 
            x = u1() if o <= 25 else (o - 26) % 4; n += o <= 25; t = s.L[x]; assert t and t != '?', (s.name, i, x, t); r = s.push(t); s.e('%s v%d, v%d' % (mv(t), r, T0 + x))
        elif 46 <= o <= 53:
            ri, _ = s.pop(); ra, a = s.pop(); t = a[1:] if a[0] == '[' else None; assert t, (s.name, i, a); r = s.push('I' if t in 'ZBSC' else t); s.e('aget%s v%d, v%d, v%d' % (ELEM[t[0]], r, ra, ri))
        elif 54 <= o <= 78:
            x = u1() if o <= 58 else (o - 59) % 4; n += o <= 58; r, t = s.pop(); s.e('%s v%d, v%d' % (mv(t), T0 + x, r)); s.L[x] = t
            if cat(t) == 2: s.L[x + 1] = None
            if x and s.L[x - 1] and cat(s.L[x - 1]) == 2: s.L[x - 1] = None
        elif 79 <= o <= 86: rv, _ = s.pop(); ri, _ = s.pop(); ra, a = s.pop(); assert a[0] == '[', (s.name, i, a); s.e('aput%s v%d, v%d, v%d' % (ELEM[a[1]], rv, ra, ri))
        elif o == 87: s.pop()
        elif o == 88: 
            if cat(s.pop()[1]) == 1: s.pop()
        elif o == 89: t = K[-1]; a = s.pos(len(K) - 1); s.e('%s v%d, v%d' % (mv(t), s.push(t), a))
        elif o in (90, 91, 92, 93, 94, 95):
            # taken off into work registers, put back in the new order
            if o == 95: take, order = 2, (0, 1)
            elif o == 90: take, order = 2, (0, 1, 0)
            elif o == 91: take, order = (2, (0, 1, 0)) if cat(K[-2]) == 2 else (3, (0, 2, 1, 0))
            elif o == 92: take, order = (1, (0, 0)) if cat(K[-1]) == 2 else (2, (1, 0, 1, 0))
            elif o == 93: take, order = (2, (0, 1, 0)) if cat(K[-1]) == 2 else (3, (1, 0, 2, 1, 0))
            else: a = 1 if cat(K[-1]) == 2 else 2; z = 1 if cat(K[-1 - a]) == 2 else 2; take = a + z; q = tuple(range(a))[::-1]; order = q + tuple(range(a, take))[::-1] + q; assert take < 4, s.name
            w = []
            for k in range(take): r, t = s.pop(); w.append((2 * k, t)); s.e('%s v%d, v%d' % (mv(t), 2 * k, r))
            for k in order: q, t = w[k]; s.e('%s v%d, v%d' % (mv(t), s.push(t), q))
        elif 96 <= o <= 115: s.bin('%s-%s' % (('add', 'sub', 'mul', 'div', 'rem')[(o - 96) // 4], ('int', 'long', 'float', 'double')[o % 4]), 'IJFD'[o % 4])
        elif 116 <= o <= 119: s.un('neg-' + ('int', 'long', 'float', 'double')[o % 4], 'IJFD'[o % 4])
        elif 120 <= o <= 131: s.bin('%s-%s' % (('shl', 'shr', 'ushr', 'and', 'or', 'xor')[(o - 120) // 2], ('int', 'long')[o % 2]), 'IJ'[o % 2])
        elif o == 132: x, k = u1(), struct.unpack_from('>b', c, i + 2)[0]; n += 2; s.e('add-int/lit8 v%d, v%d, %s' % (T0 + x, T0 + x, hx(k)))
        elif 133 <= o <= 147: a, z = (('int', 'long'), ('int', 'float'), ('int', 'double'), ('long', 'int'), ('long', 'float'), ('long', 'double'), ('float', 'int'), ('float', 'long'), ('float', 'double'), ('double', 'int'), ('double', 'long'), ('double', 'float'), ('int', 'byte'), ('int', 'char'), ('int', 'short'))[o - 133]; s.un('%s-to-%s' % (a, z), {'int': 'I', 'long': 'J', 'float': 'F', 'double': 'D', 'byte': 'I', 'char': 'I', 'short': 'I'}[z])
        elif 148 <= o <= 152: s.bin(('cmp-long', 'cmpl-float', 'cmpg-float', 'cmpl-double', 'cmpg-double')[o - 148], 'I')
        elif 153 <= o <= 158 or o in (198, 199): r, t = s.pop(); n += 2; s.e('if-%sz v%d, %s' % ({198: 'eq', 199: 'ne'}.get(o) or ('eq', 'ne', 'lt', 'ge', 'gt', 'le')[o - 153], r, s.jump(i + s2())))
        elif 159 <= o <= 166: r2, t2 = s.pop(); r1, t1 = s.pop(); n += 2; s.e('%s v0, v%d' % (mv(t1), r1), '%s v1, v%d' % (mv(t2), r2), 'if-%s v0, v1, %s' % (('eq', 'ne', 'lt', 'ge', 'gt', 'le', 'eq', 'ne')[o - 159], s.jump(i + s2())))
        elif o == 167: s.e('goto/32 ' + s.jump(i + s2())); return False, None
        elif o in (170, 171):
            q = (i + 4) & ~3; df, a = struct.unpack_from('>ii', c, q); r, t = s.pop(); name = ':d_%x' % i
            if o == 170: z, = struct.unpack_from('>i', c, q + 8); T = struct.unpack_from('>%di' % (z - a + 1), c, q + 12); s.data[i] = [name, '.packed-switch %s' % hx(a)] + ['    ' + s.jump(i + x) for x in T] + ['.end packed-switch']
            else: P = [struct.unpack_from('>ii', c, q + 8 + 8 * j) for j in range(a)]; s.data[i] = [name, '.sparse-switch'] + ['    %s -> %s' % (hx(v), s.jump(i + x)) for v, x in P] + ['.end sparse-switch']
            s.e('%s-switch v%d, %s' % ('packed' if o == 170 else 'sparse', r, name), 'goto/32 ' + s.jump(i + df)); return False, None
        elif 172 <= o <= 176: r, t = s.pop(); s.e('return%s v%d' % ('-wide' if cat(t) == 2 else '-object' if o == 176 else '', r)); return False, None
        elif o == 177: s.e('return-void'); return False, None
        elif o in (178, 179, 180, 181):
            k, nm, d = s.c.ref(u2()); n += 2; f = '%s->%s:%s' % (k, nm, d); w = ELEM[d[0]]; t = 'I' if d in 'ZBSC' else d
            if o == 178: s.e('sget%s v%d, %s' % (w, s.push(t), f))
            elif o == 179: s.e('sput%s v%d, %s' % (w, s.pop()[0], f))
            elif o == 180: r, _ = s.pop(); s.e('move-object/from16 v0, v%d' % r, 'iget%s v2, v0, %s' % (w, f), '%s v%d, v2' % (mv(t), s.push(t)))
            else: rv, tv = s.pop(); r, _ = s.pop(); s.e('move-object/from16 v0, v%d' % r, '%s v2, v%d' % (mv(tv), rv), 'iput%s v2, v0, %s' % (w, f))
        elif o in (182, 183, 184, 185):
            k, nm, d = s.c.ref(u2()); n += 4 if o == 185 else 2; A, ret = args(d); rs = [s.pop() for _ in A] + ([] if o == 184 else [s.pop()]); cnt = sum(cat(t) for t in A) + (o != 184); first = s.pos(len(K))
            own = k == s.c.name and any(nm == m[1] and d == m[2] and m[0] & 2 for m in s.c.methods)
            kind = {182: 'virtual', 184: 'static', 185: 'interface'}.get(o) or ('direct' if nm == '<init>' or own else 'super')
            if kind == 'virtual' and own: kind = 'direct'
            s.e('invoke-%s%s, %s->%s%s' % (kind, '/range {v%d .. v%d}' % (first, first + cnt - 1) if cnt else ' {}', k, nm, d))
            if nm == '<init>':
                t = rs[-1][1]; real = k if t.startswith('new ') else t
                for q in (K, s.L):
                    for j, x in enumerate(q):
                        if x == t and t.startswith('new '): q[j] = real
            if ret != 'V': t = 'I' if ret in 'ZBSC' else ret; s.e('move-result%s v%d' % ('-wide' if cat(t) == 2 else '-object' if t[0] in 'L[' else '', s.push(t)))
        elif o == 187: t = s.c.cls(u2()); n += 2; s.e('new-instance v%d, %s' % (s.push('new %x %s' % (i, t)), t))
        elif o in (188, 189): 
            t = '[' + ({4: 'Z', 5: 'C', 6: 'F', 7: 'D', 8: 'B', 9: 'S', 10: 'I', 11: 'J'}[u1()] if o == 188 else s.c.cls(u2())); n += 1 if o == 188 else 2; r, _ = s.pop(); s.e('move/from16 v0, v%d' % r, 'new-array v2, v0, %s' % t, 'move-object/from16 v%d, v2' % s.push(t))
        elif o == 190: r, _ = s.pop(); s.e('move-object/from16 v0, v%d' % r, 'array-length v2, v0', 'move/from16 v%d, v2' % s.push('I'))
        elif o == 191: s.e('throw v%d' % s.pop()[0]); return False, None
        elif o == 192: t = s.c.cls(u2()); n += 2; r, _ = s.pop(); assert s.push(t) == r; s.e('check-cast v%d, %s' % (r, t))
        elif o == 193: t = s.c.cls(u2()); n += 2; r, _ = s.pop(); s.e('move-object/from16 v0, v%d' % r, 'instance-of v2, v0, %s' % t, 'move/from16 v%d, v2' % s.push('I'))
        elif o in (194, 195): s.e('monitor-%s v%d' % ('enter' if o == 194 else 'exit', s.pop()[0]))
        elif o == 196 and c[i + 1] == 132: x, k = struct.unpack_from('>Hh', c, i + 2); n += 5; s.const(0, k); s.e('add-int v%d, v%d, v0' % (T0 + x, T0 + x))      # i += 1000
        else: raise ValueError('%s: bytecode %d is not known' % (s.name, o))
        return True, n
    def write(s, pre):
        o = s.out; o.append('    .locals %d' % s.regs); o.extend('    ' + x for x in pre); seq = sorted(s.txt); hand = {e[2] for e in s.ex}; ends = sorted(s.lab)
        for j, i in enumerate(seq):
            if i in s.lab: o.append('    :l_%x' % i)
            if i in hand: o.append('    move-exception v%d' % s.S)
            o.extend('    ' + x for x in s.txt[i]); nx = seq[j + 1] if j + 1 < len(seq) else None
            assert s.nx[i] in (None, nx), (s.name, i, 'code without its next instruction')
            o.extend('    :l_%x' % x for x in ends if i < x and (nx is None or x < nx))                  # a label where nothing can be reached: the end of a piece
        cut = sorted({x for e in s.ex for x in e[:2]})                                                # pieces of a try may not lie over each other in a dex: cut up, each with its handlers in the JVM's order
        for a, z in zip(cut, cut[1:]):
            if not any(a <= i < z for i in s.txt): continue
            for b, y, h, t in s.ex:
                if b <= a and z <= y:
                    o.append('    %s {:l_%x .. :l_%x} :l_%x' % ('.catch %s' % s.c.cls(t) if t else '.catchall', a, z, h))
                    if not t: break
        for d in s.data.values(): o.extend('    ' + x for x in d)
        o.append('.end method')


def hx(v): return ('-0x%x' % -v) if v < 0 else '0x%x' % v
def join(x, y):
    if x is None or y is None: return None
    if x == y: return x
    if x == 'N': return y if y[0] in 'L[' else None
    if y == 'N': return x if x[0] in 'L[' else None
    if x[0] in 'L[' and y[0] in 'L[': return 'Ljava/lang/Object;'
    return None
def smali(b):
    c = Cls(b); o = ['.class %s' % ' '.join(x for x in (flags(c.acc, 'c'), c.name) if x), '.super ' + c.sup] + ['.implements ' + i for i in c.ifs]
    for a, n, d, at in c.fields:
        v = ''
        if 'ConstantValue' in at:
            k = c.cp[struct.unpack('>H', at['ConstantValue'])[0]]
            if k[0] == 8: v = ' = ' + quote(c.cp[k[1]][1])
            elif k[0] == 3: v = ' = ' + ('true' if k[1] else 'false') if d == 'Z' else ' = ' + hx(k[1])
            elif k[0] == 4: v = ' = %sf' % repr(struct.unpack('>f', struct.pack('>I', k[1]))[0])
            elif k[0] == 5: v = ' = %sL' % hx(k[1])
            else: raise ValueError('double constant %s' % n)
        o.append('.field %s %s:%s%s' % (flags(a, 'f'), n, d, v))
    for m in c.methods: o += Method(c, *m).out
    return c.name, '\n'.join(o) + '\n'


if __name__ == '__main__':
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for f in sys.argv[2:]: n, t = smali(Path(f).read_bytes()); (out / (n[1:-1].split('/')[-1] + '.smali')).write_text(t); print(n, t.count('\n'), 'lines')
