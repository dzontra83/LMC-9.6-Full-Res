"""X96_461 (classes5 on X96_460): a normal (not HDR+ Enhanced) 50 MP shot no longer waits for its first frame.

Owner 2026-12-24: "shutter button is slow" in the 50 MP main profile. Seven 35 mm logs: the frame GCam uses as base came 1.45-1.70 s after
the press; GCam drops frame 0 and frame 1 came 0.54-0.65 s later, because 329 / 358 sent the first request alone. With
`x96_gentle329_off.txt` (5 cold shots): 0.95-1.02 s, 17/17 frames each, no failure. Owner: 418 stays, first shot after opening only.

fire150, old pc 3592 (cold session, reached when 411's proof is absent):
  not HDR+E and no `x96_wait461_on.txt` -> log, X96C461 = pending, on to 3752 = the whole burst at once (path of 411 warm shots / the marker)
  otherwise the old wait.
result150, old pc 48 (after 329's block): X96C461 pending -> remove it, X96W411 = this session, exactly when 329's block sets the proof
  (first full-size result of a cold shot). Without it 418's decision frame would go out before every 35 / 85 mm shot.
Back to 460: x96_wait461_on.txt. 418, 411 and the wait of HDR+E are unchanged."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops
p.INS = False
AC, CB, MAP = 'Lacquire;', 'LX96C;', 'Ljava/util/Map;'
ON, PEND, PROOF = 'x96_wait461_on.txt', 'X96C461', 'X96W411'
LOG = 'X96_461 normal 50 MP shot: first-frame wait skipped, whole burst sent (first shot of this session)'
GO = 3752


def fire():                                               # v9 = props; v3, v4 are overwritten next on both ways out
    a = A()
    a.stat(AC, 'he', 3, kind=0); a.ifz(3, 'old', 0x39)     # HDR+ Enhanced: keep the wait
    a.skip_if_off(ON, 'old', tmp=3)
    a.cs(3, LOG); a.stat(AC, 'lg', None, 3)
    a.cs(3, PEND); a.call(MAP, 'put', None, 9, 3, 3, op=0x72)
    a.go(GO)
    a.label('old')
    return a


def result():                                             # v0 = props, v7 = session; v1, v2 are overwritten next
    a = A()
    a.cs(1, PEND); a.call(MAP, 'remove', 2, 0, 1, op=0x72)
    a.ifz(2, 'old', 0x38)
    a.cs(1, PROOF); a.call(MAP, 'put', None, 0, 1, 7, op=0x72)
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_460' in old and 'X96_461' not in old, old
    new = old + '; X96_461 normal 50 MP shots skip the first-frame wait (wait back: x96_wait461_on.txt), HDR+e keeps it'
    fi, re = method(AC, 'fire150'), method(CB, 'result150'); ren = {old: new}
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [ON, PEND, LOG]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o = ops(fi)
    assert st(o, 3569) == 'x96_warm411_off.txt' and st(o, 3577) == PROOF and o[3592] == [0x1312] and st(o, 3593) == 'X96G329', o[3592]
    assert o[3598] == [0x0338, 3752 - 3598] and o[GO][0] & 255 == 0x71 and o[GO][1] == method(AC, 'he') and o[3590] == [0x0029, GO - 3590]
    q = ops(re)
    assert st(q, 12) == 'X96R329' and q[18] == [0x0238, 30] and st(q, 38) == PROOF and q[48][0] == 0x0162 and q[53][0] == 0x020c
    p.IN[fi] = {3592: fire()}; p.IN[re] = {48: result()}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN), (old, new)
