"""X96_405. Opt-in first-shot readiness gate.

fire150 calls gate405() before it arms the RAW50 burst; gate405 waits (bounded,
~400 ms, 20 ms poll) until the CURRENT generation (X96GEN150) has had a result
delivered (X96RDY150 set by result150) before returning, so the first offline
request no longer races a cold, not-yet-streaming session. result150 stamps
X96RDY150 = X96GEN150 on every result. Marker x96_gate405_on.txt, default OFF:
when off, gate405 returns immediately and result150's stamp is harmless, so the
build is behaviourally identical to 404. No new request, no capture change, no
warm-up frame, no native/AF/merge/exposure change.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A as Old, TYPE, method, field, BU, INT, STR, OBJ

V = 'LX96V;'; AC = 'Lacquire;'; MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'
THREAD = 'Ljava/lang/Thread;'
OFFMARK = 'x96_gate405_off.txt'   # default ON; create this blank file to DISABLE
GEN = 'X96GEN150'; RDY = 'X96RDY150'
READY_LOG = 'X96_405 gate ready'
PROCEED_LOG = 'X96_405 gate proceed'
BUDGET = 400   # ms, max wait
STEP = 20      # ms, poll interval
GATE405 = 145  # the inserted method's final index (last LX96V, before Lacquire)


class A(Old):
    # Original methods at/after 145 shift up by one once gate405 is inserted.
    def inv(self, op, m, *rs):
        super().inv(op, m + (m >= GATE405), *rs)


def gate():
    """Body of gate405(Object,Object)V. Args ignored. Whole body in a try that
    returns on any exception (e.g. InterruptedException from sleep)."""
    a = A()
    a.label('try')
    a.skip_if_off(OFFMARK, 'done', 0)              # default ON; off-marker present -> return now
    a.stat(SYS, 'getProperties', 1)                # v1 = System.getProperties()
    a.prop(1, GEN, 2, 0)                           # v2 = props.get(X96GEN150)
    a.ifz(2, 'done')                               # no generation -> nothing to wait on
    a.now(4)                                        # v4:v5 = start ms
    a.label('loop')
    a.prop(1, RDY, 3, 0)                           # v3 = props.get(X96RDY150)
    a.ifz(3, 'notready')                           # if-eqz: RDY null -> not ready, keep waiting
    a.call(OBJ, 'equals', 3, 3, 2, kind=0)         # v3 = RDY.equals(GEN)
    a.ifz(3, 'notready')                           # not equal -> not ready
    a.log(READY_LOG, 0)
    a.go('done')                                   # ready: proceed
    a.label('notready')
    a.now(6)                                        # v6:v7 = now ms
    a.bin(0x9c, 6, 6, 4)                            # v6:v7 = now - start  (sub-long)
    a.wide(8, BUDGET)                              # v8:v9 = 400
    a.bin(0x31, 1, 6, 8)                            # v1 = cmp-long(elapsed, budget)
    a.ifz(1, 'timeout', 0x3b)                      # elapsed >= budget -> proceed
    a.wide(8, STEP)                                # v8:v9 = 20
    a.stat(THREAD, 'sleep', None, 8, 9, sig='(J)V')
    a.go('loop')
    a.label('timeout')
    a.log(PROCEED_LOG, 0)
    a.label('done')
    a.e(0x000e)                                     # return-void
    a.label('catch')
    a.e(0x010d)                                     # move-exception v0 (ignored)
    a.e(0x000e)                                     # return-void
    w = a.done(0, {})
    # tries_size = 1 (one try covering 'try'..'done', catch-all handler)
    out = bytearray(s.pack('<HHHHII', 16, 2, 4, 1, 0, len(w)) + s.pack('<%dH' % len(w), *w))
    if len(w) & 1:
        out += b'\0\0'
    out += s.pack('<IHH', a.labels['try'], a.labels['done'] - a.labels['try'], 1)
    out += p.uleb(1) + (p.sleb(0) + p.uleb(a.labels['catch']))
    return out


def ready_insert():
    """Prepended at result150 entry: stamp X96RDY150 = X96GEN150 for this result.
    Uses only v0..v2 (free at method entry); falls through to the original body."""
    r = A()
    r.stat(SYS, 'getProperties', 0)                # v0 = props
    r.prop(0, GEN, 1, 2)                           # v1 = props.get(GEN)
    r.ifz(1, 'rskip')
    r.cs(2, RDY)
    r.call(MAP, 'put', None, 0, 2, 1, op=0x72)     # props.put(RDY, gen)
    r.label('rskip')
    return r


def fire_insert():
    """Inserted near the top of fire150: invoke-static gate405(v14, v15)."""
    f = A()
    p.A.inv(f, 0x71, GATE405, 14, 15)              # literal 145, no shift (it IS the new method)
    return f


def assemble():
    # Extend the startup marker so builds are listed; nothing else of d.strings changes.
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact')
              and x.endswith('X96_404 opt-in thermal metadata diagnostic')]
    new = old + '; X96_405 opt-in first-shot readiness gate'
    p.strings = sorted(set(d.strings + [new, OFFMARK, RDY, READY_LOG, PROCEED_LOG, 'ztemp405']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    # No new fields: state lives in System.properties string keys only.
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN = {188: {24: fire_insert()}, 27: {0: ready_insert()}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = gate()
    return bytes(p.build()), {188, 27}, (old, new)
