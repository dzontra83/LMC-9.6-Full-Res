#!/usr/bin/env python3
"""refck.py — reference-class flow check (the part of the ART verifier that tyck.py does not model).

Tracks the declared class of every reference register through the code (method return types, check-cast,
new-instance, const-string, parameters, field types). At a merge of two different classes the register becomes
java.lang.Object (ART merges to the common superclass; Object is the safe approximation for unrelated classes).
Reports an invoke-virtual / invoke-interface whose receiver is then only known as java.lang.Object while the method
belongs to another class — the X96_223 rev 1 VerifyError ("'this' argument 'Reference java.lang.Object' not instance
of 'Reference: ...ConcurrentHashMap'").

  python3 refck.py file.dex [name-substring ...]
"""
import re, struct, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dex import Dex, uleb

OBJ = 'Ljava/lang/Object;'; NUL = 'null'

def merge(a, b):
    if a == b: return a
    if a is None or b is None: return None          # non-reference / unknown
    if a == NUL: return b
    if b == NUL: return a
    return OBJ

def regs_of(s): return [int(x) for x in re.findall(r'v(\d+)', s)]

def tries_of(d, mi):
    off = d.code[mi]; regs, ins, outs, ntries, _, ninsn = struct.unpack_from('<HHHHII', d.b, off)
    out = []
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
            out.append((st, st + cnt, hs))
    return out

def check(d, mi):
    text = d.dis(mi).splitlines(); head = text[0]
    regs, ins = map(int, re.search(r'regs=(\d+) ins=(\d+)', head).groups())
    name = d.mname(mi); static = True   # helper methods here are static; instance receivers start as their class
    code = {}
    for l in text[1:]:
        m = re.match(r'\s*(\d+): (\S+)\s*(.*)', l)
        if m: code[int(m.group(1))] = (m.group(2), m.group(3))
    pcs = sorted(code); nxt = {p: pcs[i + 1] for i, p in enumerate(pcs[:-1])}
    ps = re.findall(r'\[*(?:L[^;]+;|[ZBSCIJFD])', name[name.index('(') + 1:name.index(')')])
    st0 = [None] * regs; r = regs - ins
    words = sum(2 if p in ('J', 'D') else 1 for p in ps)
    if words < ins: st0[r] = name.split('->')[0]; r += 1     # instance method: 'this'
    for p in ps:
        if p.startswith('L') or p.startswith('['): st0[r] = p; r += 1
        elif p in 'JD': r += 2
        else: r += 1
    trs = tries_of(d, mi)
    state = {0: st0}; work = [0]; errs = []; last_ret = {}
    def flow(pc, s):
        if pc in state:
            new = [merge(a, b) for a, b in zip(state[pc], s)]
            if new != state[pc]: state[pc] = new; work.append(pc)
        else: state[pc] = list(s); work.append(pc)
    while work:
        pc = work.pop(); s = list(state[pc]); op, a = code[pc]; rr = regs_of(a.split('}')[0] if '{' in a else a.split(',')[0] if op.startswith('move-result') else a)
        for st_, en_, hs in trs:
            if st_ <= pc < en_:
                for h in hs: flow(h, s)
        succ = [nxt.get(pc)]
        if op.startswith('invoke'):
            sig = a.split('}, ')[1]; cls = sig.split('->')[0]; ret = sig[sig.index(')') + 1:]
            if op.startswith(('invoke-virtual', 'invoke-interface')) and rr:
                t = s[rr[0]]
                if t == OBJ and cls != OBJ:
                    errs.append('%s @%d %s: receiver v%d is only %s here (merge), method of %s' % (name, pc, op, rr[0], OBJ, cls))
            last = ret if ret.startswith(('L', '[')) else None
            if nxt.get(pc) is not None: last_ret[nxt[pc]] = last
        elif op == 'move-result-object': s[rr[0]] = last_ret.get(pc, OBJ)
        elif op in ('move-result', 'move-result-wide'): s[rr[0]] = None
        elif op == 'check-cast': s[rr[0]] = a.split(', ')[1]
        elif op == 'new-instance': s[rr[0]] = a.split(', ')[1]
        elif op == 'new-array': s[rr[0]] = a.split(', ')[-1]
        elif op == 'const-string': s[rr[0]] = 'Ljava/lang/String;'
        elif op == 'const-class': s[rr[0]] = 'Ljava/lang/Class;'
        elif op in ('const/4', 'const/16', 'const', 'const/high16'): s[rr[0]] = NUL if a.split(', ')[1] == '0' else None
        elif op.startswith('move-object'): s[rr[0]] = s[rr[1]]
        elif op == 'move-exception': s[rr[0]] = 'Ljava/lang/Throwable;'
        elif op in ('iget-object', 'sget-object'): s[rr[0]] = a.split(':')[-1].strip()
        elif op == 'aget-object':
            at = s[rr[1]] if len(rr) > 1 else None
            s[rr[0]] = at[1:] if isinstance(at, str) and at.startswith('[') else None
        elif op.startswith(('if-',)): succ.append(int(re.search(r'-> (\d+)', a).group(1)))
        elif op.startswith('goto'): succ = [int(re.search(r'-> (\d+)', a).group(1))]
        elif op.startswith(('return', 'throw')): succ = []
        elif op.startswith(('move', 'const-wide')) or re.match(r'(add|sub|mul|div|rem|and|or|xor|shl|shr|ushr|neg|not|int-|long-|float-|double-|cmp|array-length|instance-of|iget|sget|aget)', op):
            if rr: s[rr[0]] = None
            if op.startswith(('move-wide', 'const-wide')) or '-long' in op or '-double' in op or op.endswith(('-to-long', '-to-double')) or op in ('iget-wide', 'sget-wide', 'aget-wide'):
                if rr and rr[0] + 1 < regs: s[rr[0] + 1] = None
        for t in succ:
            if t is not None: flow(t, s)
    return errs

if __name__ == '__main__':
    d = Dex(sys.argv[1]); flt = sys.argv[2:]; bad = []; n = 0
    for mi in d.code:
        nm = d.mname(mi)
        if flt and not any(f in nm for f in flt): continue
        n += 1; bad += check(d, mi)
    bad = list(dict.fromkeys(bad))
    for e in bad: print(e)
    print('refck: %d methods, %d problems' % (n, len(bad))); sys.exit(1 if bad else 0)
