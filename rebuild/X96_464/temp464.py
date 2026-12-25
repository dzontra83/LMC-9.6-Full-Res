"""X96_464 (classes5 on X96_463): after a segfault the next start writes Android's crash buffer into x96.txt.
exit259, newest exit record (#0) with status=11: dump258(NATIVE, true) = logcat -bcrash of this app, then dump258(LAST, true) = its last lines.
dump258: message NATIVE -> last argument '-bcrash' instead of 'X96:S'. Off: x96_logcat258_off.txt (as before)."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, STR
p.INS = False
AC = 'Lacquire;'
NATIVE, LAST, ARG, ST = 'X96_464 native crash of the previous run, crash buffer', 'X96_464 native crash of the previous run, last lines', '-bcrash', 'status=11'


def after():                                              # v0 = record text (logged), v10 = index, v11 = record; v1-v4 free
    a = A()
    a.ifz(10, 'old', 0x39)
    a.cs(1, ST); a.call(STR, 'contains', 1, 0, 1, kind=0); a.ifz(1, 'old', 0x38)
    a.c(2, 1)
    a.cs(1, NATIVE); a.stat(AC, 'dump258', None, 1, 2)
    a.cs(1, LAST); a.stat(AC, 'dump258', None, 1, 2)
    a.label('old')
    return a


def arg():                                                # old pc 86: const-string v1, 'X96:S'; v14 = message, v0 / v1 free
    a = A()
    a.cs(0, NATIVE); a.call(STR, 'equals', 0, 0, 14, kind=0); a.ifz(0, 'old', 0x38)
    a.cs(1, ARG); a.go(88)
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_463' in old and 'X96_464' not in old, old
    new = old + '; X96_464 the running app keeps the old profile until it is closed; crash buffer after a segfault'
    ren = {old: new}; ex, du = method(AC, 'exit259'), method(AC, 'dump258')
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [NATIVE, LAST, ARG, ST]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o, q = ops(ex), ops(du)
    assert o[78][0] == 0x1071 and o[78][1] == method(AC, 'crash261') and st(q, 86) == 'X96:S' and q[88][0] & 255 == 0x12
    p.IN[ex] = {78: after()}; p.IN[du] = {86: arg()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN) | used[old], (old, new)
