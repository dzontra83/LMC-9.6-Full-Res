"""X96_448b stage 1 (classes5 on X96_446c, replaces 447/447b): LMC's JPG Uncompressed always off.
LMC's switch patches GCam's JPEG ConfigureCompression to scale 0 (0x554C4F0, `mov w21, #0`) -> pink highlights
(windows, lamps) on every lens where it is on (owner 2026-12-21). JPEG quality is set with LMC HEX Manual instead
(scale 1 `35008052` at 0x554C4F0, 4:4:4 `2004000F` at 0x5DE3938).
acquire.pf(), DCG return (pc 861) and common end of every other path (pc 1068):
- every pref_jpg_quality_key variant (plain, _2.._5, _front, _p2, _p2_2.._p2_5, _p2_front) = '0', one commit, only
  when one differs; log 'X96_448b LMC JPG uncompressed switched off (scale 0 = pink highlights)'.
- if one was not '0' and a camera is open, LMC's scale-0 patch may already be in memory (it is one-way): restart the
  camera app (X96RST, rst()); log 'X96_448b restart to clear LMC's JPG patch'.
- Off: Download/x96_jpg448b_off.txt (switch back to LMC)."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops
from temp446 import put

p.INS = False
AC = 'Lacquire;'
SP = 'Landroid/content/SharedPreferences;'
ED = 'Landroid/content/SharedPreferences$Editor;'
K = 'pref_jpg_quality_key'
KEYS = [K] + [K + '_' + x for x in '2345'] + [K + '_front', K + '_p2'] + [K + '_p2_' + x for x in '2345'] + [K + '_p2_front']
OFF = 'x96_jpg448b_off.txt'
OPEN = 'X96OPEN445'
LSET = 'X96_448b LMC JPG uncompressed switched off (scale 0 = pink highlights)'
LRST = "X96_448b restart to clear LMC's JPG patch"
NEWS = [OFF, LSET, LRST, '', '0', 'X96RST', OPEN] + KEYS


def block():
    a = A()
    a.skip_if_off(OFF, 'end', tmp=1)
    a.c(3, 0)
    for i, k in enumerate(KEYS):
        a.cs(1, k); a.cs(5, '0')
        a.call(SP, 'getString', 2, 0, 1, 5, op=0x72)
        a.cs(1, '0'); a.call('Ljava/lang/Object;', 'equals', 1, 1, 2, kind=0)
        a.ifz(1, 'ok%d' % i, 0x39)
        a.c(3, 1)
        a.label('ok%d' % i)
    a.ifz(3, 'end')
    a.call(SP, 'edit', 4, 0, op=0x72)
    for k in KEYS:
        put(a, k, '0')
    a.call(ED, 'commit', None, 4, op=0x72)
    a.log(LSET, tmp=1)
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.cs(2, OPEN); a.call('Ljava/util/Map;', 'get', 2, 1, 2, op=0x72)
    a.ifz(2, 'end')
    a.cs(5, 'X96RST'); a.call('Ljava/util/Map;', 'put', None, 1, 5, 5, op=0x72)
    a.log(LRST, tmp=1)
    a.stat(AC, 'rst', None)
    a.label('end')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_446' in old and 'X96_447' not in old and 'X96_448' not in old, old
    new = old + '; X96_448b LMC JPG switch always off (scale 0 = pink; quality via HEX)'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    pf = method(AC, 'pf')
    po = ops(pf)
    assert po[861][0] == 0x0112 and po[862][0] == 0x010f, (hex(po[861][0]), hex(po[862][0]))
    assert po[1068][0] & 255 == 0x1a and d.strings[po[1068][1]] == 'pref_capture_resolution'
    p.IN = {pf: {861: block(), 1068: block()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf}, (old, new)
