"""X96_445 classes5: acquire.rg (GCam's final RGB of every photo, 12 MP / DCG and 50 MP) corrects the ultra-wide lens
distortion in place, before crg212 / JPEG. Only when the open camera is the ultra-wide (System property X96ID == '4'),
the buffer is 3-channel and the long side is 8192 (50 MP) or 4096 (12 MP), and libx96hl382 registered its natives
(X96HL382 == '1'; loaded here if no one loaded it yet). Native: TemporalBinning$N.n(lo, hi) passes the address, N.c(null, h<<16|w, y_stride,
4<<24 | x_stride<<8 | c_stride) runs mode 4 (native/ldc445.h). Off: Download/x96_uwldc445_off.txt.
Log per corrected photo: 'X96_445 UW lens correction rows (<0 = refused)=N'."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops

p.INS = False
AC = 'Lacquire;'
N = 'LTemporalBinning$N;'
OFF = 'x96_uwldc445_off.txt'
LOG = 'X96_445 UW lens correction rows (<0 = refused)='


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_442' in old and 'X96_445' not in old, old
    new = old + '; X96_445 UW lens correction'
    p.strings = sorted(set(d.strings + [new, OFF, LOG]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    rg = method(AC, 'rg')
    o = ops(rg)
    # insertion point: invoke-static/range {v3 .. v10}, acquire.crg212 (after the 12 MP highlight check)
    (at,) = [pc for pc, x in o.items() if x[0] == (0x77 | 8 << 8) and x[1] == method(AC, 'crg212') and x[2] == 3]
    a = A()
    a.skip_if_off(OFF, 'end', tmp=0)
    a.c(0, 3); a.if2(0x33, 10, 0, 'end')                              # 3 channels
    a.c(0, 8192); a.if2(0x32, 5, 0, 'sz'); a.c(0, 4096); a.if2(0x32, 5, 0, 'sz')
    a.c(0, 8192); a.if2(0x32, 6, 0, 'sz'); a.c(0, 4096); a.if2(0x33, 6, 0, 'end')
    a.label('sz')
    a.stat('Ljava/lang/System;', 'getProperties', 0)
    a.cs(1, 'X96ID'); a.call('Ljava/util/Map;', 'get', 1, 0, 1, op=0x72)
    a.eqstr(1, '4', 'end', tmp=2)                                    # ultra-wide open
    # libx96hl382 is loaded lazily by hp278 only for the 382 RAW clip, which 423 pinned off: load it here
    # (same pattern: '-' before, '1' after loadLibrary returns, never retried after a failure).
    a.cs(1, 'X96HL382'); a.call('Ljava/util/Map;', 'get', 2, 0, 1, op=0x72)
    a.ifz(2, 'load')
    a.go('check')
    a.label('load')
    a.cs(2, '-'); a.call('Ljava/util/Map;', 'put', None, 0, 1, 2, op=0x72)
    a.cs(2, 'x96hl382'); a.stat('Ljava/lang/System;', 'loadLibrary', None, 2)
    a.cs(2, '1'); a.call('Ljava/util/Map;', 'put', None, 0, 1, 2, op=0x72)
    a.label('check')
    a.cs(1, 'X96HL382'); a.call('Ljava/util/Map;', 'get', 1, 0, 1, op=0x72)
    a.eqstr(1, '1', 'end', tmp=2)                                    # natives registered
    a.e(0x04 | 0 << 8 | 3 << 12)                                     # move-wide v0, v3 (data address)
    a.c(2, 32); a.e(0xa5 | 0 << 8, 0 | 2 << 8)                       # ushr-long v0, v0, v2
    a.e(0x84 | 1 << 8 | 0 << 12)                                     # long-to-int v1, v0 (hi)
    a.e(0x84 | 0 << 8 | 3 << 12)                                     # long-to-int v0, v3 (lo)
    a.stat(N, 'n', None, 0, 1)
    a.e(0xe0 | 0 << 8, 6 | 16 << 8)                                  # v0 = h << 16
    a.e(0xb6 | 0 << 8 | 5 << 12)                                     # v0 |= w
    a.e(0x15 | 11 << 8, 0x0400)                                      # v11 = mode 4 << 24
    a.e(0xe0 | 1 << 8, 7 | 8 << 8)                                   # v1 = x_stride << 8
    a.e(0xb6 | 11 << 8 | 1 << 12)
    a.e(0xb6 | 11 << 8 | 9 << 12)                                    # | c_stride
    a.c(2, 0)
    a.stat(N, 'c', 0, 2, 0, 8, 11, kind=0)
    a.msg(1, 2, LOG, ('I', 0))
    a.label('end')
    p.IN = {rg: {at: a}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {rg}, (old, new)
