"""refck.py — reference-type check for hand-assembled Dalvik (complements tyck.py).

tyck.py treats every object reference as one kind. ART does not: storing / passing / returning a reference whose
verifier type is not assignable to the declared type (e.g. a plain java.lang.Object into a ShutterButton field) is a
hard VerifyError that rejects the WHOLE class. This pass tracks the declared class of every reference register and
checks iput/sput-object values and objects, invoke receivers and arguments, and return-object.

Hierarchy: class_defs of every dex given (app classes). Framework classes are unknown: a check is reported only when
it is certain to fail the way ART fails it — source is exactly java.lang.Object (or a known app class whose chain ends
in Object without the target) and the target is a non-interface, non-Object class. Interfaces are accepted (ART treats
them leniently). Merges of different types become unknown (no check) unless both chains are known (LUB).

  python3 refck.py target.dex [other.dex ...] [--only Lcls;]      prints problems, exit 1 if any
"""
import sys, os, struct
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dex import Dex, FMT, NAME, LEN, s16, s32, uleb

OBJ = 'Ljava/lang/Object;'
UNK = '?'
NUL = 'null'
FRAMEWORK_INTERFACES = {
    'Ljava/lang/Runnable;', 'Ljava/lang/CharSequence;', 'Ljava/lang/Comparable;', 'Ljava/lang/Iterable;',
    'Ljava/lang/AutoCloseable;', 'Ljava/io/Closeable;', 'Ljava/io/Serializable;', 'Ljava/lang/Cloneable;',
    'Ljava/util/Map;', 'Ljava/util/List;', 'Ljava/util/Collection;', 'Ljava/util/Set;', 'Ljava/util/Queue;',
    'Ljava/util/Deque;', 'Ljava/util/Iterator;', 'Ljava/util/concurrent/Executor;', 'Ljava/util/concurrent/ExecutorService;',
    'Ljava/util/concurrent/BlockingQueue;', 'Ljava/util/concurrent/Future;', 'Ljava/util/concurrent/Callable;',
    'Ljava/util/function/Consumer;', 'Ljava/util/function/Function;', 'Ljava/util/function/Supplier;',
    'Landroid/content/DialogInterface;', 'Landroid/content/DialogInterface$OnClickListener;',
    'Landroid/content/DialogInterface$OnMultiChoiceClickListener;', 'Landroid/view/View$OnClickListener;',
    'Landroid/hardware/SensorEventListener;', 'Landroid/media/ImageReader$OnImageAvailableListener;',
    'Ljava/lang/reflect/InvocationHandler;', 'Ljava/lang/reflect/Type;', 'Landroid/os/Parcelable;',
    'Ljava/lang/Thread$UncaughtExceptionHandler;', 'Landroid/content/SharedPreferences$OnSharedPreferenceChangeListener;',
    'Landroid/content/SharedPreferences;', 'Landroid/content/SharedPreferences$Editor;',
}
# a few framework superclass facts that matter for common casts
FRAMEWORK_SUPER = {
    'Ljava/util/Properties;': 'Ljava/util/Hashtable;', 'Ljava/util/Hashtable;': 'Ljava/util/Dictionary;',
    'Ljava/util/Dictionary;': OBJ, 'Ljava/lang/String;': OBJ, 'Ljava/lang/Integer;': 'Ljava/lang/Number;',
    'Ljava/lang/Long;': 'Ljava/lang/Number;', 'Ljava/lang/Float;': 'Ljava/lang/Number;', 'Ljava/lang/Number;': OBJ,
    'Ljava/lang/Boolean;': OBJ, 'Ljava/lang/Class;': OBJ, 'Ljava/lang/Thread;': OBJ, 'Ljava/lang/StringBuilder;': OBJ,
    'Ljava/util/ArrayList;': OBJ, 'Ljava/util/HashMap;': OBJ, 'Ljava/util/concurrent/ConcurrentHashMap;': OBJ,
    'Ljava/util/concurrent/ConcurrentLinkedQueue;': OBJ, 'Ljava/util/concurrent/LinkedBlockingQueue;': OBJ,
}
FRAMEWORK_IMPL = {   # class -> interfaces (for the lenient interface rule it is enough to know targets are interfaces)
}


def parse_proto(p):
    a = p.index('('); b = p.index(')'); ps = []; s = p[a + 1:b]; i = 0
    while i < len(s):
        j = i
        while s[j] == '[': j += 1
        if s[j] == 'L': j = s.index(';', j)
        ps.append(s[i:j + 1]); i = j + 1
    return ps, p[b + 1:]


def is_ref(t): return t[0] in 'L['


class Hier:
    def __init__(self, dexes):
        self.sup = dict(FRAMEWORK_SUPER); self.sup[OBJ] = None; self.iface = set(FRAMEWORK_INTERFACES); self.app = set()
        for d in dexes:
            n, off = struct.unpack_from('<II', d.b, 96)
            for k in range(n):
                o = off + 32 * k
                cls = d.types[d.u32(o)]; acc = d.u32(o + 4); sp = d.u32(o + 8)
                self.app.add(cls)
                self.sup[cls] = d.types[sp] if sp != 0xffffffff else None
                if acc & 0x200: self.iface.add(cls)

    def chain(self, c):
        out = []; seen = set()
        while c and c not in seen:
            seen.add(c); out.append(c)
            if c not in self.sup: out.append(None); break      # unknown framework class: chain open
            c = self.sup[c]
        return out

    def assignable(self, src, dst):
        """True / False / None (unknown)."""
        if src in (UNK, NUL) or dst == OBJ or src == dst: return True
        if dst in self.iface: return True
        if src == OBJ: return False                            # Object -> a specific class: ART hard failure
        if dst[0] == '[' or src[0] == '[':
            if src == OBJ: return False
            return None
        ch = self.chain(src)
        if dst in ch: return True
        if dst not in self.app and dst not in self.sup: return None   # unknown framework class or interface
        if ch and ch[-1] is None: return None                  # reaches an unknown framework class
        return False                                           # chain ended at Object (or root) without dst

    def lub(self, a, b):
        if a == b: return a
        if a == NUL: return b
        if b == NUL: return a
        if UNK in (a, b): return UNK
        ca, cb = self.chain(a), self.chain(b)
        if (ca and ca[-1] is None) or (cb and cb[-1] is None): return UNK
        for c in ca:
            if c in cb: return c
        return OBJ


def check(d, h, mi):
    errs = []
    n = d.mname(mi); cls, rest = n.split('->'); name = rest[:rest.index('(')]; proto = rest[rest.index('('):]
    off = d.code[mi]
    regs, ins, outs, ntries, _, ninsn = struct.unpack_from('<HHHHII', d.b, off)
    w = list(struct.unpack_from('<%dH' % ninsn, d.b, off + 16))
    tries = []
    if ntries:
        p = off + 16 + 2 * ninsn + (2 if ninsn % 2 else 0); hoff = p + 8 * ntries
        for k in range(ntries):
            st, cnt, ho = struct.unpack_from('<IHH', d.b, p + 8 * k)
            q = hoff + ho; n_, q = uleb(d.b, q); n_ = n_ if n_ < 0x40 else n_ - 0x80
            hs = []
            for _ in range(abs(n_)):
                t, q = uleb(d.b, q); a, q = uleb(d.b, q); hs.append(a)
            if n_ <= 0:
                a, q = uleb(d.b, q); hs.append(a)
            tries.append((st, st + cnt, hs))
    static = getattr(d, 'static', {}).get(mi, name == '<clinit>')
    ps, ret = parse_proto(proto)
    st0 = ['-'] * regs; r = regs - ins
    if not static: st0[r] = cls; r += 1
    for t in ps:
        if t in 'JD': r += 2
        else:
            st0[r] = t if is_ref(t) else '-'; r += 1
    state = {0: st0}; work = [0]; mres = {}

    def E(pc, msg): errs.append('%s @%d %s: %s' % (n, pc, NAME.get(w[pc] & 0xff, '?'), msg))

    def flow(pc, s):
        if pc >= len(w): return
        if pc in state:
            old = state[pc]; new = [x if x == y else (h.lub(x, y) if (x not in '-' and y not in '-') else '-') for x, y in zip(old, s)]
            if new != old: state[pc] = new; work.append(pc)
        else: state[pc] = list(s); work.append(pc)

    def need(pc, s, rg, dst, what):
        if not is_ref(dst): return
        src = s[rg]
        if src == '-': return                                  # tyck reports kind errors
        ok = h.assignable(src, dst)
        if ok is False: E(pc, 'v%d is %s, %s needs %s' % (rg, src, what, dst))

    while work:
        pc = work.pop(); s = list(state[pc]); x = w[pc]; o = x & 0xff
        if o == 0 and x in (0x100, 0x200, 0x300): continue
        f = FMT[o]; ln = LEN[f]; A4 = (x >> 8) & 0xf; B4 = (x >> 12) & 0xf; AA = (x >> 8) & 0xff
        for a_, b_, hs in tries:
            if a_ <= pc < b_:
                for hh in hs: flow(hh, s)
        nxt = [pc + ln]
        def setr(rg, t):
            if rg < regs: s[rg] = t
        if o in (0x07, 0x08, 0x09):
            dst, src = (A4, B4) if f == '12x' else (AA, w[pc + 1]) if f == '22x' else (w[pc + 1], w[pc + 2])
            setr(dst, s[src])
        elif o in (0x01, 0x02, 0x03):
            dst, src = (A4, B4) if f == '12x' else (AA, w[pc + 1]) if f == '22x' else (w[pc + 1], w[pc + 2])
            setr(dst, NUL if s[src] == NUL else '-')
        elif o in (0x04, 0x05, 0x06):
            dst = A4 if f == '12x' else AA if f == '22x' else w[pc + 1]; setr(dst, '-'); setr(dst + 1, '-')
        elif o == 0x0c: setr(AA, mres.get(pc, UNK))
        elif o in (0x0a,): setr(AA, '-')
        elif o == 0x0b: setr(AA, '-'); setr(AA + 1, '-')
        elif o == 0x0d: setr(AA, UNK)
        elif o == 0x0e or o in (0x0f, 0x10, 0x27): nxt = []
        elif o == 0x11:
            need(pc, s, AA, ret, 'return'); nxt = []
        elif o == 0x12: setr(A4, NUL if ((x >> 12) & 0xf) == 0 else '-')
        elif o in (0x13, 0x14, 0x15):
            v = w[pc + 1] | ((w[pc + 2] << 16) if o == 0x14 else 0); setr(AA, NUL if v == 0 else '-')
        elif o in (0x16, 0x17, 0x18, 0x19): setr(AA, '-'); setr(AA + 1, '-')
        elif o in (0x1a, 0x1b): setr(AA, 'Ljava/lang/String;')
        elif o == 0x1c: setr(AA, 'Ljava/lang/Class;')
        elif o == 0x1f: setr(AA, d.types[w[pc + 1]])
        elif o == 0x20: setr(A4, '-')
        elif o == 0x21: setr(A4, '-')
        elif o == 0x22: setr(AA, d.types[w[pc + 1]])
        elif o == 0x23: setr(A4, d.types[w[pc + 1]])
        elif o in (0x28, 0x29, 0x2a):
            nxt = [pc + (((x >> 8) - 256 if (x >> 8) & 0x80 else (x >> 8)) if o == 0x28 else s16(w[pc + 1]) if o == 0x29 else s32(w[pc + 1] | w[pc + 2] << 16))]
        elif o in (0x2b, 0x2c):
            tbl = pc + s32(w[pc + 1] | w[pc + 2] << 16); nxt = [pc + ln]
            if w[tbl] == 0x100:
                cnt = w[tbl + 1]
                for k in range(cnt): nxt.append(pc + s32(w[tbl + 4 + 2 * k] | w[tbl + 5 + 2 * k] << 16))
            else:
                cnt = w[tbl + 1]
                for k in range(cnt): nxt.append(pc + s32(w[tbl + 2 + 4 * cnt // 2 + 2 * k] | w[tbl + 3 + 4 * cnt // 2 + 2 * k] << 16))
        elif 0x2d <= o <= 0x31: setr(AA, '-')
        elif 0x32 <= o <= 0x3d: nxt = [pc + ln, pc + s16(w[pc + 1])]
        elif 0x44 <= o <= 0x4a:
            v, arr = AA, w[pc + 1] & 0xff
            if o == 0x46:
                at = s[arr]; setr(v, at[1:] if at not in (UNK, NUL, '-') and at.startswith('[') else UNK)
            elif o == 0x45: setr(v, '-'); setr(v + 1, '-')
            else: setr(v, '-')
        elif 0x52 <= o <= 0x58:
            fc, ft, fnm = d.fields[w[pc + 1]]
            if name != '<init>': need(pc, s, B4, fc, 'object of field ' + fnm)
            if o == 0x53: setr(A4, '-'); setr(A4 + 1, '-')
            else: setr(A4, ft if o == 0x54 else '-')
        elif 0x59 <= o <= 0x5f:
            fc, ft, fnm = d.fields[w[pc + 1]]
            if name != '<init>' or s[B4] != cls: need(pc, s, B4, fc, 'object of field ' + fnm)
            if o == 0x5b: need(pc, s, A4, ft, 'iput-object ' + fc + '->' + fnm)
        elif 0x60 <= o <= 0x66:
            fc, ft, fnm = d.fields[w[pc + 1]]
            if o == 0x61: setr(AA, '-'); setr(AA + 1, '-')
            else: setr(AA, ft if o == 0x62 else '-')
        elif 0x67 <= o <= 0x6d:
            fc, ft, fnm = d.fields[w[pc + 1]]
            if o == 0x69: need(pc, s, AA, ft, 'sput-object ' + fc + '->' + fnm)
        elif (0x6e <= o <= 0x72) or (0x74 <= o <= 0x78):
            m = w[pc + 1]; mn = d.mname(m); mcls, mrest = mn.split('->'); mnm = mrest[:mrest.index('(')]
            mps, mret = parse_proto(mrest[mrest.index('('):])
            if o <= 0x72:
                cnt = x >> 12; rl = [w[pc + 2] & 0xf, (w[pc + 2] >> 4) & 0xf, (w[pc + 2] >> 8) & 0xf, (w[pc + 2] >> 12) & 0xf, A4][:cnt]; kd = o - 0x6e
            else:
                cnt = AA; rl = list(range(w[pc + 2], w[pc + 2] + cnt)); kd = o - 0x74
            i = 0
            if kd != 3:
                if not (kd == 2 and mnm == '<init>') and kd != 4: need(pc, s, rl[0], mcls, 'receiver of ' + mn)
                if kd == 2 and mnm == '<init>':
                    t0 = s[rl[0]]
                    for q in range(regs):
                        if s[q] == t0 and q != rl[0]: pass
                i = 1
            for t in mps:
                if i >= len(rl): break
                if t in 'JD': i += 2; continue
                need(pc, s, rl[i], t, 'arg of ' + mn); i += 1
            if is_ref(mret) and pc + ln < len(w): mres[pc + ln] = mret
        elif 0x7b <= o <= 0xe2:
            nm = NAME[o]
            dst = AA if (0x90 <= o <= 0xaf or 0xd8 <= o <= 0xe2) else A4
            setr(dst, '-')
            if any(t in nm for t in ('-long', '-double')) and not nm.endswith(('to-int', 'to-float')) and 'long-to' not in nm[:0]:
                if dst + 1 < regs: s[dst + 1] = '-'
        for t in nxt: flow(t, s)
    return errs


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    only = None
    if '--only' in sys.argv: only = sys.argv[sys.argv.index('--only') + 1]; args = [a for a in args if a != only]
    target = Dex(args[0]); others = [Dex(p) for p in args[1:]]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from tyck import static_map
    target.static = static_map(target)
    h = Hier([target] + others)
    bad = 0; nm = 0
    for mi in sorted(target.code):
        n = target.mname(mi)
        if only and not n.startswith(only): continue
        nm += 1
        for e in sorted(set(check(target, h, mi))): print(e); bad += 1
    print('refck: checked %d methods, %d problems' % (nm, bad))
    sys.exit(1 if bad else 0)
