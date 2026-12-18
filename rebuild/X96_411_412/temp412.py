"""X96_412 (= 411, default ON; disable with x96_warm411_off.txt). Was opt-in in 411: skip the 329 first-frame wait on a proven warm same session.

410 behaviour (verified in bytecode): on ID3, flag154('x96_gfirst358_on.txt') is
hard-wired false (406), so set_progress.put('burst') returns null, fire150 falls
to 3354 (v3=1; remove X96G329) and the 329 same-session sentinel can never match:
every ID3 shot waits for its first frame (~0.55-0.6 s).

412: active unless /sdcard/Download/x96_warm411_off.txt exists (then = 410):
  result150   : after the 329 first frame arrived and the rest of the burst was
                submitted, store X96W411 = that session.
  fire150 3354: if marker AND X96W411 is the same session object -> log and take
                the existing 329 bypass (goto 3514). Otherwise original 3354.
  onCaptureFailed / onCaptureBufferLost / onCaptureSequenceAborted and the 366
  stall soft-reset / restart paths: remove X96W411 (next shot is protected).
Cold start, lens change and reopen create a new session object -> never match.
No new fields, no new types; state is one System.properties key.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A as Old

MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'; AC = 'Lacquire;'
MARK = 'x96_warm411_off.txt'
KEY = 'X96W411'
SKIP_LOG = 'X96_411 warm same-session: 329 first-frame wait skipped'
NEWM = 145   # inserted (unused, return-void) helper ztemp411 shifts methods >=145


class A(Old):
    def inv(self, op, m, *rs):
        super().inv(op, m + (m >= NEWM), *rs)


def fire_insert():
    """Before fire150 3354. Temps v3/v4 (both overwritten by the original 3354/3355);
    v9 = System.getProperties(), v10 = capture session."""
    a = A()
    a.cs(3, MARK)
    a.stat(AC, 'flag154', 3, 3, kind=0)
    a.ifz(3, 'cold', 0x39)                         # off-marker present -> exact 410 path
    a.prop(9, KEY, 3, 4)                           # v3 = props.get(X96W411)
    a.if2(0x33, 3, 10, 'cold')                     # if-ne: not this session -> 410 path
    a.log(SKIP_LOG, 3)
    a.go(3514)                                     # existing 329 same-session bypass target
    a.label('cold')
    return a


def mark_insert():
    """result150 before 38 (inside the 'rest of burst submitted' block).
    v0 = props, v1 free (overwritten at 38), v7 = session."""
    a = A()
    a.cs(1, KEY)
    a.call(MAP, 'put', None, 0, 1, 7, op=0x72)
    return a


def clear_insert(props, tmp, load=False):
    a = A()
    if load:
        a.stat(SYS, 'getProperties', props)
    a.cs(tmp, KEY)
    a.call(MAP, 'remove', None, props, tmp, op=0x72)
    return a


def helper():
    # ztemp411(Object,Object)V: unused placeholder required by the relocator.
    return bytearray(s.pack('<HHHHII', 2, 2, 0, 0, 0, 1) + s.pack('<H', 0x000e))


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact')
              and x.endswith('; X96_406 thermal default; ID3 GCamfirst OFF')]
    new = old + '; X96_412 warm same-session 329 skip ON by default (off: x96_warm411_off.txt)'
    p.strings = sorted(set(d.strings + [new, MARK, KEY, SKIP_LOG, 'ztemp411']))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN = {188: {3354: fire_insert()},
            27: {38: mark_insert()},
            24: {9: clear_insert(0, 1)},
            22: {9: clear_insert(0, 1)},
            25: {0: clear_insert(0, 1, load=True)},
            245: {764: clear_insert(0, 1), 794: clear_insert(0, 1)}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = helper()
    return bytes(p.build()), {188, 27, 24, 22, 25, 245}, (old, new)
