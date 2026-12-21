"""X96_447 classes5 (on X96_446c): JPG Uncompressed on for the DCG profile, off for the main profile.
LMC's JPG Uncompressed is a RAM patch (RamPatcher.NoiseModelLock, adr_jpgquality: JPEG quant scale -> 0 = quality 100),
applied at every camera open from the key pref_jpg_quality_key + profile tag (_p2 = DCG) + lens tag (_2.._5).
The LMC Tweaks switch only writes the plain key (main profile, main lens). The patch is one-way: once applied it stays
until the process restarts.
- acquire.pf(), DCG return (pc 861) and common end (pc 1068): keys DCG (_p2, _p2_2.._p2_5) = '1', main (plain, _2.._5)
  = '0'; written only when different, one commit.
- DCG with a camera open: System property X96JPG447 = '1' (the patch is in this process).
- Main / front end with X96JPG447 set (DCG -> main without a process restart): restart the camera app (X96RST, rst())
  so the main profile saves normal JPEGs again.
- Off: Download/x96_jpg447_off.txt (switch and keys left to LMC)."""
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
KEYS = [(K + '_p2', '1')] + [(K + '_p2_' + x, '1') for x in '2345'] + [(K, '0')] + [(K + '_' + x, '0') for x in '2345']
OFF = 'x96_jpg447_off.txt'
FLAG = 'X96JPG447'
OPEN = 'X96OPEN445'
LSET = 'X96_447 JPG uncompressed: DCG on, main off (keys set)'
LRST = 'X96_447 DCG -> main: restarting so the main profile saves normal JPEG'
NEWS = [OFF, FLAG, LSET, LRST, '', '0', '1', 'X96RST'] + [k for k, _ in KEYS]


def ensure(a):
    a.c(3, 0)
    for i, (k, v) in enumerate(KEYS):
        a.cs(1, k); a.cs(5, '')
        a.call(SP, 'getString', 2, 0, 1, 5, op=0x72)
        a.cs(1, v); a.call('Ljava/lang/Object;', 'equals', 1, 1, 2, kind=0)
        a.ifz(1, 'ok%d' % i, 0x39)
        a.c(3, 1)
        a.label('ok%d' % i)
    a.ifz(3, 'set_done')
    a.call(SP, 'edit', 4, 0, op=0x72)
    for k, v in KEYS:
        put(a, k, v)
    a.call(ED, 'commit', None, 4, op=0x72)
    a.log(LSET, tmp=1)
    a.label('set_done')


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_446' in old and 'X96_447' not in old, old
    new = old + '; X96_447 JPG uncompressed DCG only'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    pf = method(AC, 'pf')
    po = ops(pf)
    # 446c layout: DCG path returns at 861 (const/4 v1, 0; return v1), every other path meets at 1068
    assert po[861][0] == 0x0112 and po[862][0] == 0x010f, (hex(po[861][0]), hex(po[862][0]))
    assert po[1068][0] & 255 == 0x1a and d.strings[po[1068][1]] == 'pref_capture_resolution'
    assert po[522][0] & 255 == 0x1a and d.strings[po[522][1]] == 'pref_lib_profile_selection_key'
    # DCG: keys, then mark the patch as applied in this process once a camera is open
    g = A()
    g.skip_if_off(OFF, 'end', tmp=1)
    ensure(g)
    g.stat('Ljava/lang/System;', 'getProperties', 1)
    g.cs(2, OPEN); g.call('Ljava/util/Map;', 'get', 2, 1, 2, op=0x72)
    g.ifz(2, 'end')
    g.cs(2, FLAG); g.cs(3, '1'); g.call('Ljava/util/Map;', 'put', None, 1, 2, 3, op=0x72)
    g.label('end')
    # main / front: keys, then restart if the DCG patch is still in this process
    m = A()
    m.skip_if_off(OFF, 'end', tmp=1)
    ensure(m)
    m.stat('Ljava/lang/System;', 'getProperties', 1)
    m.cs(2, FLAG); m.call('Ljava/util/Map;', 'get', 2, 1, 2, op=0x72)
    m.ifz(2, 'end')
    m.cs(5, 'X96RST'); m.call('Ljava/util/Map;', 'put', None, 1, 5, 5, op=0x72)
    m.log(LRST, tmp=1)
    m.stat(AC, 'rst', None)
    m.label('end')
    p.IN = {pf: {861: g, 1068: m}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf}, (old, new)
