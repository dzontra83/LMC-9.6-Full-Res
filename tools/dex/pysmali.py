#!/usr/bin/env python3
"""smali / baksmali for this project in plain Python: no apktool.jar, no JDK. Dex 035 to 039 without debug info, call sites and method handles, which is what the parent APKs hold.

  D = PyDex(bytes)              a dex with every reference resolved
  D.write()                     the same dex again, laid out as smali 3 (dexlib2) does it. An untouched classes2 / classes5 comes out byte for byte the same (selftest)
  D.text(cls)                   one class as baksmali writes it with .locals, sequential labels and no debug info: header, fields and methods, so that the class Smali of rebuild/X9U_016/patch016.py works on it.
                                Annotations and values of static fields are not in the text and stay as they are
  D.take(cls, text)             puts the methods of that text back in place; methods that did not change keep their code word for word
  D.new(text)                   a class from a whole smali file (no annotations), new or in place of the one there
  D.drop(cls)                   takes a class out
What nothing refers to any more (strings, types, methods ..) is left out by write().

  python3 pysmali.py selftest X.dex ...      python3 pysmali.py d X.dex CLASS ...      python3 pysmali.py dir X.dex DIR   (every class as a file, with the values of static fields; without annotations)"""
import hashlib, re, struct, sys, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from dex import FMT, LEN, NAME, uleb

OP = {}
for _o in range(256):
    if NAME[_o] != 'unused': OP.setdefault(NAME[_o], _o)
FLAGS = [('public', 1), ('private', 2), ('protected', 4), ('static', 8), ('final', 0x10), ('synchronized', 0x20), ('volatile', 0x40), ('bridge', 0x40), ('transient', 0x80), ('varargs', 0x80), ('native', 0x100), ('interface', 0x200),
         ('abstract', 0x400), ('strictfp', 0x800), ('synthetic', 0x1000), ('annotation', 0x2000), ('enum', 0x4000), ('constructor', 0x10000), ('declared-synchronized', 0x20000)]
ONLY = {'volatile': 'f', 'transient': 'f', 'enum': 'cf', 'bridge': 'm', 'varargs': 'm', 'synchronized': 'm', 'native': 'm', 'strictfp': 'm', 'constructor': 'm', 'declared-synchronized': 'm', 'interface': 'c', 'annotation': 'c'}
def names(acc, kind): return ''.join(n + ' ' for n, v in FLAGS if acc & v and kind in ONLY.get(n, 'cfm'))
def flags(words, kind):
    v = 0
    for w in words: v |= [x for n, x in FLAGS if n == w and kind in ONLY.get(n, 'cfm')][0]
    return v


def enc(v):
    o = bytearray()
    while True:
        z = v & 0x7f; v >>= 7; o.append(z | 0x80 if v else z)
        if not v: return bytes(o)
def sleb(b, p):
    v = sh = 0
    while True:
        z = b[p]; p += 1; v |= (z & 0x7f) << sh; sh += 7
        if z < 0x80: return (v - (1 << sh) if z & 0x40 else v), p
def esleb(v):
    o = bytearray()
    while True:
        z = v & 0x7f; v >>= 7
        if (v == 0 and not z & 0x40) or (v == -1 and z & 0x40): o.append(z); return bytes(o)
        o.append(z | 0x80)
def unmutf(b, p):
    """-> text (one character for every UTF-16 unit), end"""
    e = b.index(0, p); s = b[p:e]
    if s.isascii(): return s.decode(), e + 1
    o = []; i = 0
    while i < len(s):
        c = s[i]
        if c < 0x80: o.append(chr(c)); i += 1
        elif c < 0xe0: o.append(chr((c & 31) << 6 | s[i + 1] & 63)); i += 2
        else: o.append(chr((c & 15) << 12 | (s[i + 1] & 63) << 6 | s[i + 2] & 63)); i += 3
    return ''.join(o), e + 1
def mutf(s):
    if s.isascii() and '\0' not in s: return s.encode()
    o = bytearray()
    for ch in s:
        c = ord(ch)
        if 0 < c < 0x80: o.append(c)
        elif c < 0x800: o += bytes((0xc0 | c >> 6, 0x80 | c & 63))
        else: o += bytes((0xe0 | c >> 12, 0x80 | c >> 6 & 63, 0x80 | c & 63))
    return bytes(o)
def units(s):
    """a Python text with characters over ffff -> UTF-16 units"""
    return ''.join(c if ord(c) < 0x10000 else ''.join(map(chr, struct.unpack('<2H', c.encode('utf-16-le')))) for c in s)
def s16(x): return x - 0x10000 if x & 0x8000 else x
def s32(x): return x - 0x100000000 if x & 0x80000000 else x
def params(p):
    """'(ILjava/lang/Object;)V' -> ('V', ('I', 'Ljava/lang/Object;'))"""
    m = re.fullmatch(r'\((.*)\)(.*)', p, re.S); return m.group(2), tuple(re.findall(r'\[*(?:L[^;]*;|[ZBCSIJFD])', m.group(1)))
def shorty(q): return ''.join('L' if t[0] in 'L[' else t for t in (q[0],) + q[1])
def width(q): return sum(2 if t in 'JD' else 1 for t in q[1])
def mtext(m): return '%s->%s(%s)%s' % (m[0], m[1], ''.join(m[2][1]), m[2][0])
def kind(o, f):
    if o in (0x1a, 0x1b): return 's'
    if f in ('21c', '22c') and 0x52 <= o <= 0x6d: return 'f'
    if f in ('35c', '3rc') and 0x6e <= o <= 0x78: return 'm'
    if f in ('21c', '22c', '35c', '3rc') and o < 0xfa: return 't'
    assert f not in ('45cc', '4rcc') and o < 0xfa, hex(o)


class Code:
    """regs, ins, outs, w (words; the places in refs hold 0), refs [(place, kind, what, long)], tries [(start, count, ((type, address) ..), catch all or None)]"""
    __slots__ = ('regs', 'ins', 'outs', 'w', 'refs', 'tries')
    def same(a, b): return all(getattr(a, k) == getattr(b, k) for k in Code.__slots__)


def walk(w):
    """(address, length, is it a table)"""
    pc = 0
    while pc < len(w):
        x = w[pc]
        if x == 0x100: n = 4 + w[pc + 1] * 2
        elif x == 0x200: n = 2 + w[pc + 1] * 4
        elif x == 0x300: n = 4 + (w[pc + 1] * (w[pc + 2] | w[pc + 3] << 16) + 1) // 2
        else: yield pc, LEN[FMT[x & 255]], False; pc += LEN[FMT[x & 255]]; continue
        yield pc, n, True; pc += n


class Klass: __slots__ = ('type', 'acc', 'sup', 'ifs', 'src', 'ann', 'sf', 'inf', 'dm', 'vm', 'values', 'data')         # sf, inf: [(field, access)]; dm, vm: [[method, access, code]]


class PyDex:
    def __init__(d, b):
        d.b = b = bytes(b); u = lambda o: struct.unpack_from('<I', b, o)[0]; h = lambda o: struct.unpack_from('<H', b, o)[0]; d.head = b[:8]; m = u(0x34); d.map = {}
        for i in range(u(m)): t, _, n, o = struct.unpack_from('<HHII', b, m + 4 + 12 * i); d.map[t] = (n, o)
        assert not {7, 8, 0x2003} & set(d.map), 'debug info, call sites or method handles'
        sec = lambda t: d.map.get(t, (0, 0))
        n, o = sec(1); d.S = [unmutf(b, uleb(b, u(o + 4 * i))[1])[0] for i in range(n)]
        n, o = sec(2); d.T = [d.S[u(o + 4 * i)] for i in range(n)]
        d.lists = []; lists = {0: ()}; n, p = sec(0x1001)                                             # lists of types, in the order of the file
        for _ in range(n): p += -p % 4; k = u(p); v = tuple(d.T[h(p + 4 + 2 * j)] for j in range(k)); lists[p] = v; d.lists.append(v); p += 4 + 2 * k
        n, o = sec(3); d.P = [(d.T[u(o + 12 * i + 4)], lists[u(o + 12 * i + 8)]) for i in range(n)]
        for i in range(n): assert d.S[u(o + 12 * i)] == shorty(d.P[i])
        n, o = sec(4); d.F = [(d.T[h(o + 8 * i)], d.S[u(o + 8 * i + 4)], d.T[h(o + 8 * i + 2)]) for i in range(n)]
        n, o = sec(5); d.M = [(d.T[h(o + 8 * i)], d.S[u(o + 8 * i + 4)], d.P[h(o + 8 * i + 2)]) for i in range(n)]
        # ---- values and annotations
        d.arrays = []; arrays = {}; n, p = sec(0x2005)
        for _ in range(n): q = p; v, p = d.array(p); arrays[q] = v; d.arrays.append(v)
        d.anns = []; anns = {}; n, p = sec(0x2004)
        for _ in range(n): q = p; v, p = d.annotation(p + 1); v = (b[q], v); anns[q] = v; d.anns.append(v)
        d.sets = []; sets = {0: None}; n, p = sec(0x1003)
        for _ in range(n): p += -p % 4; k = u(p); v = tuple(anns[u(p + 4 + 4 * j)] for j in range(k)); sets[p] = v; d.sets.append(v); p += 4 + 4 * k
        d.srefs = []; refs = {}; n, p = sec(0x1002)
        for _ in range(n): p += -p % 4; k = u(p); v = tuple(sets[u(p + 4 + 4 * j)] for j in range(k)); refs[p] = v; d.srefs.append(v); p += 4 + 4 * k
        d.dirs = []; dirs = {0: None}; n, p = sec(0x2006)
        for _ in range(n):
            p += -p % 4; q = p; c, f, m_, a = struct.unpack_from('<4I', b, p); p += 16; g = lambda k, T, R: tuple((T[u(p + 8 * j)], R[u(p + 8 * j + 4)]) for j in range(k))
            x = g(f, d.F, sets); p += 8 * f; y = g(m_, d.M, sets); p += 8 * m_; z = g(a, d.M, refs); p += 8 * a; dirs[q] = [sets[c], x, y, z]; d.dirs.append(dirs[q])
        # ---- classes and code
        d.K = []; n, o = sec(6); codes = []; datas = []
        for i in range(n):
            t, acc, sup, ifs, src, ann, data, vals = struct.unpack_from('<8I', b, o + 32 * i); k = Klass(); k.type, k.acc, k.sup, k.ifs = d.T[t], acc, None if sup == 0xffffffff else d.T[sup], lists[ifs]
            k.src, k.ann, k.values, k.data = None if src == 0xffffffff else d.S[src], dirs[ann], arrays[vals] if vals else None, bool(data); k.sf, k.inf, k.dm, k.vm = [], [], [], []
            if data:
                datas.append((data, k)); c, p = [], data
                for _ in range(4): v, p = uleb(b, p); c.append(v)
                for l, z in ((k.sf, c[0]), (k.inf, c[1])):
                    j = 0
                    for _ in range(z): v, p = uleb(b, p); j += v; a, p = uleb(b, p); l.append((d.F[j], a))
                for l, z in ((k.dm, c[2]), (k.vm, c[3])):
                    j = 0
                    for _ in range(z):
                        v, p = uleb(b, p); j += v; a, p = uleb(b, p); q, p = uleb(b, p); e = [d.M[j], a, None]; l.append(e)
                        if q: codes.append((q, e))
            d.K.append(k)
        assert datas == sorted(datas, key=lambda x: x[0]), 'class data in another order than the classes'
        seen = {}
        for q, e in codes: assert q not in seen, 'shared code'; seen[q] = 1; e[2] = d.code(q)

    # ------------------------------------------------------------ reading
    def value(d, p):
        b = d.b; x = b[p]; t, a = x & 31, x >> 5; p += 1
        if t == 0x1c: v, p = d.array(p); return (t, v), p
        if t == 0x1d: v, p = d.annotation(p); return (t, v), p
        if t == 0x1e: return (t, None), p
        if t == 0x1f: return (t, a), p
        raw = b[p:p + a + 1]; p += a + 1
        if t in (0x17, 0x18, 0x19, 0x1a, 0x1b, 0x15): return (t, {0x17: d.S, 0x18: d.T, 0x19: d.F, 0x1a: d.M, 0x1b: d.F, 0x15: d.P}[t][int.from_bytes(raw, 'little')]), p
        assert t in (0, 2, 3, 4, 6, 0x10, 0x11), t; return (t, raw), p                                    # numbers stay as they are written
    def array(d, p):
        n, p = uleb(d.b, p); o = []
        for _ in range(n): v, p = d.value(p); o.append(v)
        return tuple(o), p
    def annotation(d, p):
        t, p = uleb(d.b, p); n, p = uleb(d.b, p); o = []
        for _ in range(n): k, p = uleb(d.b, p); v, p = d.value(p); o.append((d.S[k], v))
        return (d.T[t], tuple(o)), p
    def code(d, q):
        b = d.b; c = Code(); c.regs, c.ins, c.outs, nt, dbg, n = struct.unpack_from('<4H2I', b, q); assert dbg == 0; w = c.w = list(struct.unpack_from('<%dH' % n, b, q + 16)); c.refs = []; c.tries = []
        for pc, ln, table in walk(w):
            if table: continue
            o = w[pc] & 255; k = kind(o, FMT[o])
            if not k: continue
            i = w[pc + 1]; long = o == 0x1b; w[pc + 1] = 0
            if long: i |= w[pc + 2] << 16; w[pc + 2] = 0
            c.refs.append((pc + 1, k, {'s': d.S, 't': d.T, 'f': d.F, 'm': d.M}[k][i], long))
        if nt:
            p = q + 16 + 2 * n + 2 * (n & 1); base = p + 8 * nt
            for i in range(nt):
                s, m, h = struct.unpack_from('<IHH', b, p + 8 * i); z, r = sleb(b, base + h); l = []
                for _ in range(abs(z)): t, r = uleb(b, r); a, r = uleb(b, r); l.append((d.T[t], a))
                c.tries.append((s, m, tuple(l), uleb(b, r)[0] if z <= 0 else None))
        return c

    # ------------------------------------------------------------ writing
    def write(d):
        S, T, P, F, M = set(), set(), set(), set(), set()
        def ty(t): T.add(t); S.add(t)
        def pr(q): P.add(q); S.add(shorty(q)); ty(q[0]); [ty(t) for t in q[1]]
        def fi(f):
            if f not in F: F.add(f); ty(f[0]); S.add(f[1]); ty(f[2])
        def me(m):
            if m not in M: M.add(m); ty(m[0]); S.add(m[1]); pr(m[2])
        def val(v):
            t, x = v
            if t == 0x1c: [val(y) for y in x]
            elif t == 0x1d: an(x)
            elif t in (0x17, 0x18, 0x19, 0x1a, 0x1b, 0x15): {0x17: S.add, 0x18: ty, 0x19: fi, 0x1a: me, 0x1b: fi, 0x15: pr}[t](x)
        def an(a): ty(a[0]); [(S.add(k), val(v)) for k, v in a[1]]
        USED = {k: set() for k in ('lists', 'arrays', 'anns', 'sets', 'srefs')}; dirs = []
        def st(s):
            if s is None: return
            USED['sets'].add(s)
            for a in s: USED['anns'].add(a); an(a[1])
        for k in d.K:
            ty(k.type); k.sup and ty(k.sup); [ty(t) for t in k.ifs]; k.ifs and USED['lists'].add(k.ifs); k.src is None or S.add(k.src)
            for f, _ in k.sf + k.inf: fi(f)
            if k.values is not None: USED['arrays'].add(k.values); [val(v) for v in k.values]
            if k.ann is not None:
                dirs.append(k.ann); st(k.ann[0]); [(fi(f), st(s)) for f, s in k.ann[1]]; [(me(m), st(s)) for m, s in k.ann[2]]
                for m, r in k.ann[3]: me(m); USED['srefs'].add(r); [st(s) for s in r]
            for m, _, c in k.dm + k.vm:
                me(m)
                if c is None: continue
                for _, kk, x, _ in c.refs: {'s': S.add, 't': ty, 'f': fi, 'm': me}[kk](x)
                for t in c.tries: [ty(x) for x, _ in t[2]]
        for q in P: q[1] and USED['lists'].add(q[1])
        if () in d.sets: USED['sets'].add(())                                                              # smali writes an empty set for old Androids, used or not
        first = {}
        for i, k in enumerate(sorted(d.K, key=lambda k: k.type)): k.values and first.setdefault(k.values, i)
        def keep(old, used):                                                                              # the order of the file, then what is new
            seen = set(); return [x for x in old if x in used and not (x in seen or seen.add(x))] + sorted((x for x in used if x not in seen), key=repr)
        def table(l, h):                                                                                  # smali holds lists and arrays in a Java hash table and writes them as they lie there
            n, c = len(l), 16
            while n >= c - c // 4: c *= 2
            return sorted(l, key=lambda a: (lambda x: (x ^ x >> 16) & c - 1)(h(a)))
        def tidy(k, l):
            try: q = order(k, getattr(d, k)); return order(k, l) if q == getattr(d, k) else l                # only when the old file follows the same rule
            except ValueError: return l
        def order(k, l): return table(sorted(l, key=lambda a: first.get(a, 0)), jarray) if k == 'arrays' else table(l, lambda a: jarray([(0x17, t) for t in a])) if k == 'lists' else l
        lists, arrays, anns, sets, srefs = (tidy(k, keep(getattr(d, k), USED[k])) for k in ('lists', 'arrays', 'anns', 'sets', 'srefs')); ids = {id(x) for x in dirs}; dirs = [x for x in d.dirs if id(x) in ids]; assert len(dirs) == len(ids)
        Ss = sorted(S); si = {s: i for i, s in enumerate(Ss)}; Ts = sorted(T, key=si.get); ti = {t: i for i, t in enumerate(Ts)}; assert len(Ts) < 65536
        Ps = sorted(P, key=lambda q: (ti[q[0]], [ti[t] for t in q[1]])); pi = {q: i for i, q in enumerate(Ps)}; Fs = sorted(F, key=lambda f: (ti[f[0]], si[f[1]], ti[f[2]])); fi_ = {f: i for i, f in enumerate(Fs)}
        Ms = sorted(M, key=lambda m: (ti[m[0]], si[m[1]], pi[m[2]])); mi = {m: i for i, m in enumerate(Ms)}; assert max(len(Ps), len(Fs), len(Ms)) < 65536
        secs = [(0, 1, 0)]; o = 112; at = {}
        for t, l, z in ((1, Ss, 4), (2, Ts, 4), (3, Ps, 12), (4, Fs, 8), (5, Ms, 8), (6, d.K, 32)):
            at[t] = o
            if l: secs.append((t, len(l), o)); o += z * len(l)
        data0 = o; out = bytearray()
        def pos(): return data0 + len(out)
        def align(): out.extend(b'\0' * (-pos() % 4))
        def begin(t, n):
            if n: secs.append((t, n, pos()))
        begin(0x2002, len(Ss)); so = []
        for s in Ss: so.append(pos()); out.extend(enc(len(s)) + mutf(s) + b'\0')
        align() if lists else None; begin(0x1001, len(lists)); lo = {(): 0}
        for l in lists: align(); lo[l] = pos(); out.extend(struct.pack('<I%dH' % len(l), len(l), *(ti[t] for t in l)))
        def ev(v):
            t, x = v
            if t == 0x1c: return bytes((t,)) + ea(x)
            if t == 0x1d: return bytes((t,)) + ean(x)
            if t == 0x1e: return bytes((t,))
            if t == 0x1f: return bytes((t | x << 5,))
            if isinstance(x, bytes): return bytes((t | len(x) - 1 << 5,)) + x
            i = {0x17: si, 0x18: ti, 0x19: fi_, 0x1a: mi, 0x1b: fi_, 0x15: pi}[t][x]; r = i.to_bytes(max(1, (i.bit_length() + 7) // 8), 'little'); return bytes((t | len(r) - 1 << 5,)) + r
        def ea(a): return enc(len(a)) + b''.join(ev(v) for v in a)
        def ean(a): return enc(ti[a[0]]) + enc(len(a[1])) + b''.join(enc(si[k]) + ev(v) for k, v in sorted(a[1], key=lambda y: si[y[0]]))
        begin(0x2005, len(arrays)); ao = {None: 0}
        for a in arrays: ao[a] = pos(); out.extend(ea(a))
        begin(0x2004, len(anns)); no = {}
        for a in anns: no[a] = pos(); out.extend(bytes((a[0],)) + ean(a[1]))
        align() if sets else None; begin(0x1003, len(sets)); eo = {None: 0}
        for s in sets: align(); eo[s] = pos(); out.extend(struct.pack('<I%dI' % len(s), len(s), *(no[a] for a in sorted(s, key=lambda a: ti[a[1][0]]))))
        align() if srefs else None; begin(0x1002, len(srefs)); ro = {}
        for s in srefs: align(); ro[s] = pos(); out.extend(struct.pack('<I%dI' % len(s), len(s), *(eo[a] for a in s)))
        align() if dirs else None; begin(0x2006, len(dirs)); do = {}
        for x in dirs:
            align(); do[id(x)] = pos(); out.extend(struct.pack('<4I', eo[x[0]], len(x[1]), len(x[2]), len(x[3])))
            for l, ix, so_ in ((x[1], fi_, eo), (x[2], mi, eo), (x[3], mi, ro)): out.extend(b''.join(struct.pack('<2I', *y) for y in sorted((ix[f], so_[s]) for f, s in l)))
        order = [e for k in sorted(d.K, key=lambda k: k.type) for l in (k.dm, k.vm) for e in sorted(l, key=lambda e: mi[e[0]]) if e[2] is not None]
        align(); begin(0x2001, len(order)); co = {}
        for e in order:
            align(); co[id(e)] = pos(); c = e[2]; w = list(c.w)
            for p, kk, x, long in c.refs:
                i = {'s': si, 't': ti, 'f': fi_, 'm': mi}[kk][x]; w[p] = i & 65535
                if long: w[p + 1] = i >> 16
                else: assert i < 65536, 'const-string/jumbo needed'
            out.extend(struct.pack('<4H2I', c.regs, c.ins, c.outs, len(c.tries), 0, len(w)) + struct.pack('<%dH' % len(w), *w))
            if c.tries:
                if len(w) & 1: out.extend(b'\0\0')
                hs = []; [hs.append(t[2:]) for t in c.tries if t[2:] not in hs]; r = bytearray(enc(len(hs))); ho = {}
                for h in hs: ho[h] = len(r); r += esleb(len(h[0]) if h[1] is None else -len(h[0])) + b''.join(enc(ti[t]) + enc(a) for t, a in h[0]) + (b'' if h[1] is None else enc(h[1]))
                out.extend(b''.join(struct.pack('<IHH', t[0], t[1], ho[t[2:]]) for t in c.tries) + r)
        full = [k for k in d.K if k.data]; begin(0x2000, len(full)); ko = {}
        for k in full:
            ko[k.type] = pos(); r = bytearray(b''.join(enc(len(l)) for l in (k.sf, k.inf, k.dm, k.vm)))
            for l in (k.sf, k.inf):
                j = 0
                for i, a in sorted((fi_[f], a) for f, a in l): r += enc(i - j) + enc(a); j = i
            for l in (k.dm, k.vm):
                j = 0
                for i, a, c in sorted((mi[e[0]], e[1], co.get(id(e), 0)) for e in l): r += enc(i - j) + enc(a) + enc(c); j = i
            out.extend(r)
        align(); mp = pos(); secs.append((0x1000, 1, mp)); out.extend(struct.pack('<I', len(secs)) + b''.join(struct.pack('<HHII', t, 0, n, p) for t, n, p in sorted(secs, key=lambda x: x[2])))
        z = bytearray(112); z += struct.pack('<%dI' % len(so), *so) + struct.pack('<%dI' % len(Ts), *(si[t] for t in Ts)) + b''.join(struct.pack('<3I', si[shorty(q)], ti[q[0]], lo[q[1]]) for q in Ps)
        z += b''.join(struct.pack('<2HI', ti[f[0]], ti[f[2]], si[f[1]]) for f in Fs) + b''.join(struct.pack('<2HI', ti[m[0]], pi[m[2]], si[m[1]]) for m in Ms); N = 0xffffffff
        z += b''.join(struct.pack('<8I', ti[k.type], k.acc, N if k.sup is None else ti[k.sup], lo[k.ifs], N if k.src is None else si[k.src], do[id(k.ann)] if k.ann is not None else 0, ko.get(k.type, 0), ao[k.values]) for k in d.K); assert len(z) == data0; z += out
        z[:8] = d.head; n = {t: c for t, c, _ in secs}; struct.pack_into('<20I', z, 32, len(z), 112, 0x12345678, 0, 0, mp, *(v for t in (1, 2, 3, 4, 5, 6) for v in (n.get(t, 0), at[t] if n.get(t) else 0)), len(z) - data0, data0)
        z[12:32] = hashlib.sha1(z[32:]).digest(); struct.pack_into('<I', z, 8, zlib.adler32(z[12:]) & 0xffffffff); return bytes(z)

    # ------------------------------------------------------------ text
    def klass(d, c): return [k for k in d.K if k.type == c][0]
    def text(d, c, values=False):
        """values: with the values of static fields (only for reading)"""
        k = d.klass(c); V = dict(zip(sorted((f for f, _ in k.sf), key=lambda f: (f[1], f[2])), k.values or ())) if values else {}; val = lambda f: ' = ' + literal(V[f]) if f in V and V[f][0] != 0x1e else ''
        o = ['.class %s%s\n.super %s\n' % (names(k.acc, 'c'), c, k.sup)] + ['.source "%s"\n' % k.src if k.src is not None else ''] + ['.implements %s\n' % i for i in k.ifs]
        for l, t in ((k.sf, '# static fields'), (k.inf, '# instance fields')):
            if l: o.append('\n\n' + t + '\n' + '\n'.join('.field %s%s:%s%s\n' % (names(a, 'f'), f[1], f[2], val(f)) for f, a in l))
        for l, t in ((k.dm, '# direct methods'), (k.vm, '# virtual methods')):
            if l: o.append('\n\n' + t + '\n' + '\n'.join(show(*e) for e in l))
        return ''.join(o)
    def take(d, c, t):
        """-> names of the methods that changed"""
        k = d.klass(c); ch = []; have = {(m[1], m[2]): e for e in k.dm + k.vm for m in (e[0],)}; seen = set()
        for m, a, body in methods(t):
            key = (m[0], m[1]); e = have.get(key); seen.add(key); me = (c,) + key; assert e is not None or not a & 0x400, key
            if e is not None and show(*e) == body and e[1] == a: continue
            ch.append(m[0]); code = assemble(body, me, a) if not a & 0x500 else None
            if e is None: e = [me, a, None]; (k.dm if a & 0x1000a else k.vm).append(e); k.data = True
            e[1], e[2] = a, code
        gone = set(have) - seen; k.dm = [e for e in k.dm if (e[0][1], e[0][2]) not in gone]; k.vm = [e for e in k.vm if (e[0][1], e[0][2]) not in gone]; return ch + ['- ' + g[0] for g in gone]
    def new(d, t):
        assert '.annotation' not in t; k = Klass(); m = re.search(r'^\.class ([^\n]*?)(L[^\s;]+;)$', t, re.M); k.type, k.acc = m.group(2), flags(m.group(1).split(), 'c'); k.sup = re.search(r'^\.super (\S+)$', t, re.M).group(1); k.ann = k.values = None
        s = re.search(r'^\.source "(.*)"$', t, re.M); k.src = s and s.group(1); k.ifs = tuple(re.findall(r'^\.implements (\S+)$', t, re.M)); k.sf, k.inf, k.dm, k.vm, k.data = [], [], [], [], True; vals = {}
        for a, n, ty, v in re.findall(r'^\.field ([^\n]*?)([^\s:]+):(\S+)(?: = ([^\n]+))?$', t, re.M):
            f = (k.type, n, ty); a = flags(a.split(), 'f'); (k.sf if a & 8 else k.inf).append((f, a))
            if v: vals[f] = v
        l = [constant(f[2], vals.get(f)) for f, _ in sorted(k.sf, key=lambda x: (x[0][1], x[0][2]))]         # as smali: in the order of the fields, nothing after the last one that is not zero
        while l and l[-1] in ((0, b'\0'), (2, b'\0'), (3, b'\0'), (4, b'\0'), (6, b'\0'), (0x10, b'\0'), (0x11, b'\0'), (0x1e, None), (0x1f, 0)): l.pop()
        k.values = tuple(l) or None
        for m, a, body in methods(t): (k.dm if a & 0x1000a else k.vm).append([(k.type,) + m, a, assemble(body, (k.type,) + m, a) if not a & 0x500 else None])
        at = [i for i, x in enumerate(d.K) if x.type == k.type]
        if at: d.K[at[0]] = k
        else: d.K.append(k)
        return k.type
    def drop(d, c): n = len(d.K); d.K = [k for k in d.K if k.type != c]; assert len(d.K) == n - 1, c


def literal(v):
    """the value of a static field as baksmali writes it"""
    t, x = v
    if t == 0x17: return quote(x)
    if t == 0x1f: return 'true' if x else 'false'
    if t == 0x10: return repr(round(struct.unpack('<f', bytes(4 - len(x)) + x)[0], 9)) + 'f'
    if t == 0x11: return repr(struct.unpack('<d', bytes(8 - len(x)) + x)[0])
    if t == 3: return num(int.from_bytes(x, 'little'))
    if t in (0, 2, 4, 6): return num(int.from_bytes(x, 'little', signed=True)) + {0: 't', 2: 's', 4: '', 6: 'L'}[t]
    return x if t == 0x18 else 'null'
def jhash(v):
    """hashCode() of a value in smali's library"""
    t, x = v; wide = lambda raw: int.from_bytes(raw, 'little')
    if t in (0x17, 0x18):
        h = 0
        for c in x: h = 31 * h + ord(c) & 0xffffffff
        return h
    if t in (0x1e, 0x1f): return x or 0
    if t in (0, 2, 4): return int.from_bytes(x, 'little', signed=True) & 0xffffffff
    if t == 3: return wide(x)
    if t == 6: n = int.from_bytes(x, 'little', signed=True) & (1 << 64) - 1; return 31 * (n & 0xffffffff) + (n >> 32) & 0xffffffff
    if t == 0x10: return wide(bytes(4 - len(x)) + x)
    if t == 0x11: n = wide(bytes(8 - len(x)) + x); return (n ^ n >> 32) & 0xffffffff
    if t == 0x1c: return jarray(x)
    raise ValueError(hex(t))
def jarray(a):
    h = 1
    for v in a: h = 31 * h + jhash(v) & 0xffffffff
    return h


def constant(t, v):
    """the value of a static field as it stands in the file"""
    if t[0] in 'L[': return (0x17, unquote(v)) if v and v[0] == '"' else (0x1e, None)
    v = v or ('false' if t == 'Z' else '0x0'); c = {'B': 0, 'S': 2, 'C': 3, 'I': 4, 'J': 6, 'F': 0x10, 'D': 0x11, 'Z': 0x1f}[t]
    if t == 'Z': return (c, int(v == 'true'))
    if t in 'FD':
        raw = struct.pack('<f' if t == 'F' else '<d', float.fromhex(v) if 'x' in v else float(v.rstrip('fFdD')))
        while len(raw) > 1 and raw[0] == 0: raw = raw[1:]
        return (c, raw)
    x = int(re.sub(r'[Lts]$', '', v), 16) if 'x' in v else int(v); n = 1
    while not (0 <= x < 1 << 8 * n if t == 'C' else -(1 << 8 * n - 1) <= x < 1 << 8 * n - 1): n += 1
    return (c, x.to_bytes(n, 'little', signed=t != 'C'))


def methods(t):
    """[((name, prototype), access, whole text)]"""
    o = []
    for m in re.finditer(r'^\.method ([^\n]*?)([^\s(]+)(\([^\n]*)\n.*?^\.end method\n', t, re.S | re.M): o.append(((m.group(2), params(m.group(3).strip())), flags(m.group(1).split(), 'm'), m.group(0)))
    return o


ESC = {'\n': '\\n', '\t': '\\t', '\r': '\\r', '"': '\\"', "'": "\\'", '\\': '\\\\'}
def quote(s): return '"' + ''.join(ESC.get(c) or (c if ' ' <= c < '\x7f' else '\\u%04x' % ord(c)) for c in s) + '"'
def unquote(s):
    assert s[0] == s[-1] == '"', s; r = {'n': '\n', 't': '\t', 'r': '\r'}
    return units(re.sub(r'\\(u[0-9a-fA-F]{4}|.)', lambda m: chr(int(m.group(1)[1:], 16)) if m.group(1)[0] == 'u' and len(m.group(1)) == 5 else r.get(m.group(1), m.group(1)), s[1:-1]))
def num(v, long=False): return ('-0x%x' % -v if v < 0 else '0x%x' % v) + ('L' if long and not -1 << 31 <= v < 1 << 31 else '')


def show(m, acc, c):
    """a method as baksmali writes it"""
    head = '.method %s%s(%s)%s\n' % (names(acc, 'm'), m[1], ''.join(m[2][1]), m[2][0])
    if c is None: return head + '.end method\n'
    w = c.w; loc = c.regs - c.ins; ref = {p: x for p, _, x, _ in c.refs}; reg = lambda r: 'v%d' % r if r < loc else 'p%d' % (r - loc); L = {}; ins = list(walk(w)); tab = {}
    def label(p, a): L.setdefault((a, p), None); return (a, p)
    def target(pc):
        x = w[pc]; f = FMT[x & 255]
        return pc + {'10t': lambda: (x >> 8) - 256 if x & 0x8000 else x >> 8, '20t': lambda: s16(w[pc + 1]), '21t': lambda: s16(w[pc + 1]), '22t': lambda: s16(w[pc + 1]), '30t': lambda: s32(w[pc + 1] | w[pc + 2] << 16), '31t': lambda: s32(w[pc + 1] | w[pc + 2] << 16)}[f]()
    for pc, n, table in ins:
        if table: continue
        o = w[pc] & 255; f = FMT[o]
        if f in ('10t', '20t', '30t'): label('goto_', target(pc))
        elif f in ('21t', '22t'): label('cond_', target(pc))
        elif f == '31t':
            t = target(pc); label({0x26: 'array_', 0x2b: 'pswitch_data_', 0x2c: 'sswitch_data_'}[o], t)
            if o != 0x26:
                q = t + 4 if o == 0x2b else t + 2 + 2 * w[t + 1]; tab[t] = pc
                for i in range(w[t + 1]): label('pswitch_' if o == 0x2b else 'sswitch_', pc + s32(w[q + 2 * i] | w[q + 2 * i + 1] << 16))
    after = {}; addr = [pc for pc, _, _ in ins]
    for s, n, h, ca in c.tries:
        a, z = label('try_start_', s), label('try_end_', s + n); last = max(p for p in addr if p < s + n)
        for t, x in h: after.setdefault(last, []).append((z, '.catch %s {:%%s .. :%%s} :%%s' % t, a, z, label('catch_', x)))
        if ca is not None: after.setdefault(last, []).append((z, '.catchall {:%s .. :%s} :%s', a, z, label('catchall_', ca)))
    nr = {}
    for a, p in sorted(L): L[a, p] = '%s%x' % (p, nr.get(p, 0)); nr[p] = nr.get(p, 0) + 1
    here = {}
    for a, p in sorted(L):
        if p != 'try_end_': here.setdefault(a, []).append(':' + L[a, p])
    out = [head + '    .locals %d\n' % loc]
    for pc, n, table in ins:
        x = w[pc]; o = x & 255; a = x >> 8; s = []
        if table:
            k = w[pc + 1]
            if x == 0x100: s.append('.packed-switch %s' % num(s32(w[pc + 2] | w[pc + 3] << 16))); s += ['    :' + L[tab[pc] + s32(w[pc + 4 + 2 * i] | w[pc + 5 + 2 * i] << 16), 'pswitch_'] for i in range(k)]; s.append('.end packed-switch')
            elif x == 0x200:
                q = pc + 2; s.append('.sparse-switch'); s += ['    %s -> :%s' % (num(s32(w[q + 2 * i] | w[q + 2 * i + 1] << 16)), L[tab[pc] + s32(w[q + 2 * k + 2 * i] | w[q + 2 * k + 2 * i + 1] << 16), 'sswitch_']) for i in range(k)]; s.append('.end sparse-switch')
            else:
                raw = struct.pack('<%dH' % (n - 4), *w[pc + 4:pc + n]); z = w[pc + 2] | w[pc + 3] << 16; s.append('.array-data %d' % k)
                s += ['    %s%s' % (num(int.from_bytes(raw[i * k:i * k + k], 'little', signed=True), k == 8), {1: 't', 2: 's'}.get(k, '')) for i in range(z)]; s.append('.end array-data')
            s = '\n    '.join(s)
        else:
            f = FMT[o]; g = NAME[o]
            if f == '10x': s = g
            elif f == '12x': s = '%s %s, %s' % (g, reg(a & 15), reg(a >> 4))
            elif f == '11n': s = '%s %s, %s' % (g, reg(a & 15), num((a >> 4) - 16 if a & 128 else a >> 4))
            elif f == '11x': s = '%s %s' % (g, reg(a))
            elif f in ('10t', '20t', '30t'): s = '%s :%s' % (g, L[target(pc), 'goto_'])
            elif f == '22x': s = '%s %s, %s' % (g, reg(a), reg(w[pc + 1]))
            elif f == '32x': s = '%s %s, %s' % (g, reg(w[pc + 1]), reg(w[pc + 2]))
            elif f == '21t': s = '%s %s, :%s' % (g, reg(a), L[target(pc), 'cond_'])
            elif f == '22t': s = '%s %s, %s, :%s' % (g, reg(a & 15), reg(a >> 4), L[target(pc), 'cond_'])
            elif f == '21s': s = '%s %s, %s' % (g, reg(a), num(s16(w[pc + 1])))
            elif f == '21h': s = '%s %s, %s' % (g, reg(a), num(s32(w[pc + 1] << 16)) if o == 0x15 else num(s16(w[pc + 1]) << 48, True))
            elif f == '23x': s = '%s %s, %s, %s' % (g, reg(a), reg(w[pc + 1] & 255), reg(w[pc + 1] >> 8))
            elif f == '22b': v = w[pc + 1] >> 8; s = '%s %s, %s, %s' % (g, reg(a), reg(w[pc + 1] & 255), num(v - 256 if v & 128 else v))
            elif f == '22s': s = '%s %s, %s, %s' % (g.replace('rsub-int/lit16', 'rsub-int'), reg(a & 15), reg(a >> 4), num(s16(w[pc + 1])))
            elif f == '31i': s = '%s %s, %s' % (g, reg(a), num(s32(w[pc + 1] | w[pc + 2] << 16)))
            elif f == '51l': s = '%s %s, %s' % (g, reg(a), num(struct.unpack('<q', struct.pack('<4H', *w[pc + 1:pc + 5]))[0], True))
            elif f == '31t': s = '%s %s, :%s' % (g, reg(a), L[target(pc), {0x26: 'array_', 0x2b: 'pswitch_data_', 0x2c: 'sswitch_data_'}[o]])
            else:
                r = ref[pc + 1]; k = kind(o, f); r = quote(r) if k == 's' else r if k == 't' else '%s->%s:%s' % r if k == 'f' else mtext(r)
                if f in ('21c', '31c'): s = '%s %s, %s' % (g, reg(a), r)
                elif f == '22c': s = '%s %s, %s, %s' % (g, reg(a & 15), reg(a >> 4), r)
                elif f == '35c': y = w[pc + 2]; s = '%s {%s}, %s' % (g, ', '.join(reg(q) for q in [y & 15, y >> 4 & 15, y >> 8 & 15, y >> 12, a & 15][:a >> 4]), r)
                elif f == '3rc': y = w[pc + 2]; s = '%s {%s}, %s' % (g, '%s .. %s' % (reg(y), reg(y + a - 1)) if a else '', r)
                else: raise AssertionError(f)
        out.append('\n' + ''.join('    %s\n' % l for l in here.get(pc, ())) + '    %s\n' % s); ends = set()
        for z, t, *l in after.get(pc, ()):
            out.append(('' if z in ends else '    :%s\n' % L[z]) + '    ' + t % tuple(L[q] for q in l) + '\n'); ends.add(z)
    return ''.join(out) + '.end method\n'


def assemble(t, m, acc):
    """the text of a method -> Code"""
    par = width(m[2]) + (0 if acc & 8 else 1); c = Code(); c.ins, c.outs, c.refs, c.tries = par, 0, [], []; items, labels, catches = [], {}, []; loc = None; tab = None
    for l in t.split('\n')[1:]:
        l = l.strip()
        if not l or l[0] == '#' or l == '.end method': continue
        if '#' in l and not l.startswith('const-string'): l = l.split('#')[0].strip()
        if tab is not None:
            if l.startswith('.end '): items.append(tab); tab = None
            else: tab[1].append(l)
        elif l.startswith('.locals'): loc = int(l.split()[1])
        elif l[0] == ':': labels[l[1:]] = len(items); assert ' ' not in l, l
        elif l.startswith('.catch'): x = re.fullmatch(r'\.catch(all)? ?(\S+)? \{:(\S+) \.\. :(\S+)\} :(\S+)', l); catches.append((None if x.group(1) else x.group(2),) + x.group(3, 4, 5))
        elif l.startswith(('.packed-switch', '.sparse-switch', '.array-data')): tab = (l, [])
        else: assert l[0] != '.', l; items.append(l)
    c.regs = loc + par; reg = lambda r: int(r[1:]) + (loc if r[0] == 'p' else 0); val = lambda s: int(re.sub(r'[Lts]$', '', s), 16) if 'x' in s else int(s.rstrip('Lts'))
    sizes = []; ops = []
    for x in items:
        if isinstance(x, tuple): ops.append(None); sizes.append({'.p': 4 + 2 * len(x[1]), '.s': 2 + 4 * len(x[1]), '.a': 4 + (int(x[0].split()[1]) * len(x[1]) + 1) // 2 if x[0][1] == 'a' else 0}[x[0][:2]]); continue
        n, _, r = x.partition(' '); o = {'rsub-int': 0xd1}.get(n) or OP[n]; ops.append((o, n, r.strip())); sizes.append(LEN[FMT[o]])
    grow = {}                                                                                              # goto that has to be longer
    while True:
        at, pc = [], 0
        for i, x in enumerate(items):
            if isinstance(x, tuple): pc += pc & 1
            at.append(pc); pc += sizes[i]
        at.append(pc); more = False
        for i, q in enumerate(ops):
            if q and FMT[q[0]] in ('10t', '20t'):
                dist = at[labels[q[2][1:]]] - at[i]; lim = 127 if FMT[q[0]] == '10t' else 32767
                if not -lim - 1 <= dist <= lim or dist == 0: n = 'goto/16' if lim == 127 and -32768 <= dist <= 32767 and dist else 'goto/32'; ops[i] = (OP[n], n, q[2]); sizes[i] = LEN[FMT[OP[n]]]; more = True
        if not more: break
    A = lambda l: at[labels[l.lstrip(':')]]; w = c.w = []; owner = {}
    for i, q in enumerate(ops):
        if q and FMT[q[0]] == '31t': owner[labels[q[2].split(':')[1]]] = at[i]
    def u16(v): return [v & 65535]
    def u32(v): return [v & 65535, v >> 16 & 65535]
    def chk(v, n): assert -(1 << n - 1) <= v < 1 << n - 1, (m[1], v, n); return v
    def small(r, n=16): v = reg(r); assert 0 <= v < n, (m[1], r, v, n); return v
    for i, x in enumerate(items):
        while len(w) < at[i]: w.append(0)
        pc = at[i]; assert len(w) == pc
        if isinstance(x, tuple):
            k = x[0].split()
            if k[0] == '.packed-switch': w += [0x100, len(x[1])] + u32(val(k[1])); [w.extend(u32(A(l) - owner[i])) for l in x[1]]
            elif k[0] == '.sparse-switch': p = [l.split(' -> ') for l in x[1]]; w += [0x200, len(p)]; [w.extend(u32(val(a))) for a, _ in p]; [w.extend(u32(A(b) - owner[i])) for _, b in p]
            else: z = int(k[1]); raw = b''.join((val(l) & (1 << 8 * z) - 1).to_bytes(z, 'little') for l in x[1]); raw += b'\0' * (len(raw) & 1); w += [0x300, z] + u32(len(x[1])) + list(struct.unpack('<%dH' % (len(raw) // 2), raw))
            continue
        o, n, r = ops[i]; f = FMT[o]
        if f == '10x': w.append(o); continue
        if f in ('35c', '3rc'):
            z = re.fullmatch(r'\{(.*?)\}, (.*)', r, re.S); l, y = z.groups(); k = kind(o, f)
            if f == '3rc': a, _, b = l.partition(' .. '); lo = reg(a) if a else 0; cnt = (reg(b) if b else lo) - lo + 1 if a else 0; w += [o | cnt << 8, 0, lo]; assert lo + cnt <= c.regs
            else: v = [small(q) for q in l.split(', ')] if l else []; cnt = len(v); assert cnt < 6; v += [0] * (5 - cnt); w += [o | (cnt << 4 | v[4]) << 8, 0, v[0] | v[1] << 4 | v[2] << 8 | v[3] << 12]
            c.refs.append((pc + 1, k, y if k == 't' else mref(y), False))
            if k == 'm': assert cnt == width(mref(y)[2]) + (0 if o in (0x71, 0x77) else 1), (m[1], x); c.outs = max(c.outs, cnt)
            continue
        if f in ('21c', '31c'):
            a, y = r.split(', ', 1); k = kind(o, f); w += [o | small(a, 256) << 8, 0] + ([0] if f == '31c' else []); c.refs.append((pc + 1, k, unquote(y) if k == 's' else fref(y) if k == 'f' else y, f == '31c')); continue
        p = r.split(', ')
        if f == '22c': w += [o | (small(p[0]) | small(p[1]) << 4) << 8, 0]; k = kind(o, f); c.refs.append((pc + 1, k, fref(p[2]) if k == 'f' else p[2], False))
        elif f == '12x': w.append(o | (small(p[0]) | small(p[1]) << 4) << 8)
        elif f == '11n': w.append(o | (small(p[0]) | (chk(val(p[1]), 4) & 15) << 4) << 8)
        elif f == '11x': w.append(o | small(p[0], 256) << 8)
        elif f == '10t': w.append(o | (chk(A(p[0]) - pc, 8) & 255) << 8)
        elif f == '20t': w += [o] + u16(chk(A(p[0]) - pc, 16))
        elif f == '30t': w += [o] + u32(A(p[0]) - pc)
        elif f == '22x': w += [o | small(p[0], 256) << 8, reg(p[1])]
        elif f == '32x': w += [o, reg(p[0]), reg(p[1])]
        elif f == '21t': w += [o | small(p[0], 256) << 8] + u16(chk(A(p[1]) - pc, 16))
        elif f == '22t': w += [o | (small(p[0]) | small(p[1]) << 4) << 8] + u16(chk(A(p[2]) - pc, 16))
        elif f == '21s': w += [o | small(p[0], 256) << 8] + u16(chk(val(p[1]), 16))
        elif f == '21h': v = val(p[1]); z = 16 if o == 0x15 else 48; assert v % (1 << z) == 0; w += [o | small(p[0], 256) << 8] + u16(v >> z)
        elif f == '23x': w += [o | small(p[0], 256) << 8, small(p[1], 256) | small(p[2], 256) << 8]
        elif f == '22b': w += [o | small(p[0], 256) << 8, small(p[1], 256) | (chk(val(p[2]), 8) & 255) << 8]
        elif f == '22s': w += [o | (small(p[0]) | small(p[1]) << 4) << 8] + u16(chk(val(p[2]), 16))
        elif f == '31i': v = val(p[1]); assert -1 << 31 <= v < 1 << 32; w += [o | small(p[0], 256) << 8] + u32(v)
        elif f == '51l': w += [o | small(p[0], 256) << 8] + list(struct.unpack('<4H', struct.pack('<Q', val(p[1]) & (1 << 64) - 1)))
        elif f == '31t': w += [o | small(p[0], 256) << 8] + u32(A(p[1]) - pc)
        else: raise AssertionError(f)
    by = []
    for t_, s, e, h in catches:
        s, e, h = A(s), A(e), A(h)
        if not by or by[-1][:2] != [s, e]: by.append([s, e, [], None])
        if t_ is None: assert by[-1][3] is None; by[-1][3] = h
        else: assert by[-1][3] is None; by[-1][2].append((t_, h))
    by.sort(key=lambda b: b[0]); assert all(a[1] <= b[0] for a, b in zip(by, by[1:])), (m[1], 'ranges of .catch overlap')
    for s, e, l, ca in by:
        if c.tries and c.tries[-1][0] + c.tries[-1][1] == s and c.tries[-1][2:] == (tuple(l), ca) and e - c.tries[-1][0] < 65536: p = c.tries.pop(); s = p[0]
        if e > s: c.tries.append((s, e - s, tuple(l), ca))
    return c


def mref(s): m = re.fullmatch(r'(\S+?)->([^\s(]+)(\(.*)', s); return m.group(1), m.group(2), params(m.group(3))
def fref(s): m = re.fullmatch(r'(\S+?)->([^\s:]+):(\S+)', s); return m.group(1), m.group(2), m.group(3)


def selftest(p):
    b = Path(p).read_bytes(); d = PyDex(b); w = d.write(); same = w == b; print('%s: %d classes, written again: %s' % (p, len(d.K), 'byte for byte the same' if same else 'DIFFERENT, %d and %d bytes' % (len(b), len(w)))); bad = n = 0
    for k in d.K:
        for m, a, c in k.dm + k.vm:
            if c is None: continue
            n += 1; t = show(m, a, c); r = assemble(t, m, a)
            if not c.same(r):
                bad += 1
                if bad < 6: print('  not the same:', mtext(m), [x for x in Code.__slots__ if getattr(c, x) != getattr(r, x)])
    print('  %d methods to text and back: %d not the same' % (n, bad)); return same and not bad


if __name__ == '__main__':
    if sys.argv[1] == 'selftest': sys.exit(not all([selftest(p) for p in sys.argv[2:]]))
    D = PyDex(Path(sys.argv[2]).read_bytes())
    if sys.argv[1] == 'dir':
        for k in D.K: p = Path(sys.argv[3]) / (k.type[1:-1] + '.smali'); p.parent.mkdir(parents=True, exist_ok=True); p.write_text(D.text(k.type, True), errors='surrogatepass')
    else: [print(D.text(c)) for c in sys.argv[3:]]
