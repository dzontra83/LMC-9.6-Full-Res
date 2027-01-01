"""accck.py - access rights for hand-assembled Dalvik (complements tyck.py, refck.py, outsck.py, dexlayck.py).

ART checks at the first call whether a class may use a method or field of another one: private ones only the class itself, those without public or protected only classes of the same package, protected ones also classes below. Otherwise
it throws IllegalAccessError, when the line runs, not when the class is loaded: nothing else here sees it. X96_530 had one (a private method of X96Base529 called from X96Bright530), caught by its own try, so the step never ran.
Also: a static method called as if it were not (and the other way round), a private one with invoke-virtual.

  python3 accck.py target.dex [other.dex ...]      target: whose code is looked at; others: where the members are. Prints problems, exit 1 if any
"""
import os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dex import Dex, uleb
PUBLIC, PRIVATE, PROTECTED, STATIC = 1, 2, 4, 8


class Members:
    """of all dex files: flags of every class, method and field that is in them, and who is above whom"""
    def __init__(s, dexes):
        s.cls, s.sup, s.m, s.f = {}, {}, {}, {}
        for d in dexes:
            b = d.b; n, off = struct.unpack_from('<II', b, 0x60)
            for i in range(n):
                c, acc, sup, _, _, _, data, _ = struct.unpack_from('<8I', b, off + 32 * i); t = d.types[c]; s.cls[t] = acc; s.sup[t] = d.types[sup] if sup != 0xffffffff else None
                if not data: continue
                p = data; k = []
                for _ in range(4): v, p = uleb(b, p); k.append(v)
                for part in range(4):
                    at = 0
                    for _ in range(k[part]):
                        v, p = uleb(b, p); at += v; a, p = uleb(b, p)
                        if part < 2: s.f[d.fname(at)] = a
                        else: _, p = uleb(b, p); s.m[d.mname(at)] = a
    def find(s, table, name):
        """-> the class that has it, its flags; None: not in these files"""
        c, rest = name.split('->', 1)
        while c in s.cls:
            if c + '->' + rest in table: return c, table[c + '->' + rest]
            c = s.sup[c]
        return None
    def above(s, c, t):
        while c: 
            if c == t: return True
            c = s.sup.get(c)
        return False


pack = lambda t: t.rsplit('/', 1)[0] if '/' in t else ''
def may(M, who, has, acc):
    if acc & PUBLIC or who == has: return True
    if acc & PRIVATE: return False
    return pack(who) == pack(has) or bool(acc & PROTECTED and M.above(who, has))
def check(target, others=()):
    """-> what ART would refuse in the code of target"""
    M = Members([target, *others]); bad = []
    for mi in target.code:
        me = target.mname(mi); who = me.split('->')[0]
        for pc, name, ref in refs(target, mi):
            field = name[1:4] in ('get', 'put'); q = M.find(M.f if field else M.m, ref)
            if not q: continue
            has, acc = q; where = '%s @%d %s %s: ' % (me, pc, name, ref)
            if not may(M, who, has, acc): bad.append(where + 'not allowed for this class')
            elif ref[0] == 'L' and not may(M, who, ref.split('->')[0], M.cls.get(ref.split('->')[0], PUBLIC)): bad.append(where + 'its class is not for this one')
            static = name[0] == 's' if field else name.startswith('invoke-static')
            if static != bool(acc & STATIC): bad.append(where + ('is not static' if static else 'is static'))
            if name.startswith('invoke-virtual') and acc & PRIVATE: bad.append(where + 'private, needs invoke-direct')
    return bad
def refs(d, mi):
    for pc, name, x in walk(d, mi):
        if name.startswith('invoke-') and not name.startswith(('invoke-polymorphic', 'invoke-custom')): yield pc, name, d.mname(x)
        elif name[1:4] in ('get', 'put') and name[0] in 'is': yield pc, name, d.fname(x)
def walk(d, mi):
    from dex import FMT, LEN, NAME
    u, pc = d.insns(mi)[1], 0
    while pc < len(u):
        o = u[pc] & 0xff
        if o == 0 and u[pc] in (0x100, 0x200, 0x300):
            n = u[pc + 1]; pc += {0x100: 4 + 2 * n, 0x200: 2 + 4 * n}.get(u[pc]) or 4 + (u[pc + 1] * (u[pc + 2] | u[pc + 3] << 16) + 1) // 2; continue
        yield pc, NAME[o], u[pc + 1] if pc + 1 < len(u) else 0
        pc += LEN[FMT[o]]


if __name__ == '__main__':
    D = [Dex(p) for p in sys.argv[1:]]; bad = check(D[0], D[1:]); print('\n'.join(bad)); print('accck: checked %d methods, %d problems' % (len(D[0].code), len(bad))); sys.exit(bool(bad))
