"""X96_463 (classes5 on X96_462): every System.exit of the app ends the process at once (SIGKILL), without the native clean-up.

Owner 2026-12-24 13:36:58: "85mm dcg crashed upon switching profile". P1 -> P2 starts two restarts: ours (chk -> rst: 300 ms, new activity,
killProcess) and LMC's (mod.add.onRestart: new activity, System.exit(0)). 16 of 18 logged switches ended by our kill (status 9). When another
thread runs chk first, LMC's exit wins: exit() runs the C++ static destructors while GCam's threads still process the viewfinder. This time
that ended in SIGSEGV (reason SIGNALED, status 11, ~0.1 s after the switch). Lens, front, XML-load and reset buttons use the same exit.

install258 (first configured session, once per process): Runtime.addShutdownHook(new Thread(new acquire())), thread kept as X96EXIT463.
run(), first instruction: when the current thread is that thread -> log, Process.killProcess(myPid()).
Runtime.exit starts the hooks before it calls the native exit, so the destructors never run. Off: x96_exit463_off.txt (read at the first session)."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC, THREAD, RT, MAP, CLASS = 'Lacquire;', 'Ljava/lang/Thread;', 'Ljava/lang/Runtime;', 'Ljava/util/Map;', 'Ljava/lang/Class;'
OFF, HOOK, ADD = 'x96_exit463_off.txt', 'X96EXIT463', 'addShutdownHook'
LOG1 = 'X96_463 exit hook installed (System.exit closes the app at once, no native clean-up; off: x96_exit463_off.txt)'
LOG2 = 'X96_463 System.exit called: closing the process at once'


def install():                                            # v0-v3 are free here; v4, v5 are new
    a = A()
    a.skip_if_off(OFF, 'old', tmp=0)
    a.e(0x22 | 0 << 8, TYPE(AC)); a.call(AC, '<init>', None, 0, op=0x70)
    a.e(0x22 | 1 << 8, TYPE(THREAD)); a.call(THREAD, '<init>', None, 1, 0, op=0x70)
    a.stat('Ljava/lang/System;', 'getProperties', 2)
    a.cs(3, HOOK); a.call(MAP, 'put', None, 2, 3, 1, op=0x72)
    a.c(4, 0); a.c(5, 1)
    a.e(0x1c | 0 << 8, TYPE(RT))                                      # const-class v0, Runtime
    a.e(0x23 | 2 << 8 | 5 << 12, TYPE('[Ljava/lang/Class;')); a.e(0x1c | 3 << 8, TYPE(THREAD)); a.bin(0x4d, 3, 2, 4)
    a.cs(3, ADD); a.call(CLASS, 'getMethod', 0, 0, 3, 2)
    a.e(0x23 | 2 << 8 | 5 << 12, TYPE('[Ljava/lang/Object;')); a.bin(0x4d, 1, 2, 4)
    a.stat(RT, 'getRuntime', 3)
    a.call('Ljava/lang/reflect/Method;', 'invoke', None, 0, 3, 2)
    a.cs(0, LOG1); a.stat(AC, 'lg', None, 0)
    a.label('old')
    return a


def run():                                                # v0-v14 are free at the first instruction; v15 = this
    a = A()
    a.stat(THREAD, 'currentThread', 0)
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.cs(2, HOOK); a.call(MAP, 'get', 1, 1, 2, op=0x72)
    a.if2(0x33, 0, 1, 'old')                                          # if-ne
    a.cs(0, LOG2); a.stat(AC, 'lg', None, 0)
    a.stat('Landroid/os/Process;', 'myPid', 0, kind=0); a.stat('Landroid/os/Process;', 'killProcess', None, 0)
    a.label('old')
    return a


def st(o, pc): return d.strings[o[pc][1]] if o[pc][0] & 255 == 0x1a else None


def assemble():
    used = {}
    for mi in d.codes:
        for x in ops(mi).values():
            if x[0] & 255 == 0x1a: used.setdefault(d.strings[x[1]], set()).add(mi)
    (old,) = [t for t in used if t.startswith('X96_305 exact')]
    assert 'X96_462' in old and 'X96_463' not in old, old
    new = old + '; X96_463 System.exit closes the app at once (off: x96_exit463_off.txt)'
    ren = {old: new}; ins, rn = method(AC, 'install258'), method(AC, 'run')
    p.strings = sorted(set([ren.get(x, x) for x in d.strings] + [OFF, HOOK, ADD, LOG1, LOG2]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[ren.get(x, x)] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    p.IN, p.REPL = {}, {}
    o, r = ops(ins), ops(rn)
    assert st(o, 16).startswith('X96_258 crash handler installed') and o[6] == [0x0139, 15] and r[0][0] == 0x54 | 2 << 8 | 15 << 12
    p.IN[ins] = {16: install()}; p.IN[rn] = {0: run()}
    p.REGS, p.OUTS = {ins: 6}, {ins: 3}
    p.HELPER = b''
    return bytes(p.build()), set(p.IN) | used[old], (old, new)
