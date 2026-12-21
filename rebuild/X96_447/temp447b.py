"""X96_447b classes5 (on X96_446c, replaces 447): LMC's JPG Uncompressed switch becomes per profile.
LMC's patch (RamPatcher.NoiseModelLock, adr_jpgquality: JPEG quant scale -> 0 = quality 100) reads
pref_jpg_quality_key + profile tag (_p2 = DCG) + lens tag (_2.._5, or _front); the LMC Tweaks switch only writes the
plain key. The patch is one-way until the process restarts.
acquire.pf(), DCG return (pc 861) and common end of every other path (pc 1068):
- x96_jpg447_last = profile seen last ('dcg' / 'main'). Same profile: the switch (plain key) is this profile's value
  -> stored in x96_jpg447_dcg / x96_jpg447_main. Profile changed: the stored value is loaded into the switch.
  Defaults: DCG '1', main '0'.
- That value is written to the profile's keys: DCG _p2, _p2_2.._p2_5; main plain, _2.._5, _front. One commit, only
  when something differs.
- Value '1' with a camera open: System property X96JPG447 = '1' (patch in this process).
  Value '0' with X96JPG447 set (DCG -> main, or switched off): restart the camera app (X96RST, rst()).
- Off: Download/x96_jpg447_off.txt."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops
from temp446 import p_type

p.INS = False
AC = 'Lacquire;'
SP = 'Landroid/content/SharedPreferences;'
ED = 'Landroid/content/SharedPreferences$Editor;'
K = 'pref_jpg_quality_key'
LAST = 'x96_jpg447_last'
STORE = {'dcg': ('x96_jpg447_dcg', '1'), 'main': ('x96_jpg447_main', '0')}
KEYS = {'dcg': [K + '_p2'] + [K + '_p2_' + x for x in '2345'],
        'main': [K] + [K + '_' + x for x in '2345'] + [K + '_front']}
OFF = 'x96_jpg447_off.txt'
FLAG = 'X96JPG447'
OPEN = 'X96OPEN445'
LSET = 'X96_447b JPG uncompressed (per profile) set: '
LRST = 'X96_447b JPG uncompressed now off -> restarting the camera app'
NEWS = [OFF, FLAG, LAST, LSET, LRST, '', '0', '1', 'X96RST', 'dcg', 'main', STORE['dcg'][0], STORE['main'][0],
        LSET + 'dcg', LSET + 'main'] + KEYS['dcg'] + KEYS['main']
V = 9   # the profile's value (String '0' / '1'), kept in v9 for the whole block


def put_reg(a, key, r):
    # editor in v4; value from register r; reflection like 446 put()
    a.cs(5, 'android.content.SharedPreferences$Editor')
    a.stat('Ljava/lang/Class;', 'forName', 5, 5)
    a.c(8, 2); a.e(0x23 | 6 << 8 | 8 << 12, p_type('[Ljava/lang/Class;'))
    a.e(0x1c | 7 << 8, p_type('Ljava/lang/String;'))
    a.c(8, 0); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.cs(7, 'putString')
    a.call('Ljava/lang/Class;', 'getMethod', 5, 5, 7, 6)
    a.c(8, 2); a.e(0x23 | 6 << 8 | 8 << 12, p_type('[Ljava/lang/Object;'))
    a.cs(7, key); a.c(8, 0); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.mov(7, r); a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.call('Ljava/lang/reflect/Method;', 'invoke', None, 5, 4, 6)


def block(prof):
    store, default = STORE[prof]
    a = A()
    a.skip_if_off(OFF, 'end', tmp=1)
    # v9 = value: same profile -> the switch; changed -> stored value for this profile
    a.cs(1, LAST); a.cs(5, '')
    a.call(SP, 'getString', 2, 0, 1, 5, op=0x72)
    a.cs(1, prof); a.call('Ljava/lang/Object;', 'equals', 1, 1, 2, kind=0)
    a.ifz(1, 'changed')
    a.cs(1, K); a.cs(5, '0')
    a.call(SP, 'getString', V, 0, 1, 5, op=0x72)
    a.go('norm')
    a.label('changed')
    a.cs(1, store); a.cs(5, default)
    a.call(SP, 'getString', V, 0, 1, 5, op=0x72)
    a.label('norm')
    # anything but '1' counts as '0'
    a.cs(1, '1'); a.call('Ljava/lang/Object;', 'equals', 1, 1, V, kind=0)
    a.ifz(1, 'zero')
    a.cs(V, '1'); a.go('have')
    a.label('zero')
    a.cs(V, '0')
    a.label('have')
    # differs? the switch, the store, the profile's keys = v9; last = prof
    want = [(K, None), (store, None)] + [(k, None) for k in KEYS[prof] if k != K] + [(LAST, prof)]
    a.c(3, 0)
    for i, (k, const) in enumerate(want):
        a.cs(1, k); a.cs(5, '')
        a.call(SP, 'getString', 2, 0, 1, 5, op=0x72)
        if const is None:
            a.call('Ljava/lang/Object;', 'equals', 1, V, 2, kind=0)
        else:
            a.cs(1, const); a.call('Ljava/lang/Object;', 'equals', 1, 1, 2, kind=0)
        a.ifz(1, 'ok%d' % i, 0x39)
        a.c(3, 1)
        a.label('ok%d' % i)
    a.ifz(3, 'written')
    a.call(SP, 'edit', 4, 0, op=0x72)
    for k, const in want:
        if const is None:
            put_reg(a, k, V)
        else:
            a.cs(2, const); put_reg(a, k, 2)
    a.call(ED, 'commit', None, 4, op=0x72)
    a.log(LSET + prof, tmp=1)
    a.label('written')
    # patch bookkeeping: '1' + camera open -> mark; '0' + marked -> restart
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.cs(2, '1'); a.call('Ljava/lang/Object;', 'equals', 2, 2, V, kind=0)
    a.ifz(2, 'off')
    a.cs(2, OPEN); a.call('Ljava/util/Map;', 'get', 2, 1, 2, op=0x72)
    a.ifz(2, 'end')
    a.cs(2, FLAG); a.cs(3, '1'); a.call('Ljava/util/Map;', 'put', None, 1, 2, 3, op=0x72)
    a.go('end')
    a.label('off')
    a.cs(2, FLAG); a.call('Ljava/util/Map;', 'get', 2, 1, 2, op=0x72)
    a.ifz(2, 'end')
    a.cs(5, 'X96RST'); a.call('Ljava/util/Map;', 'put', None, 1, 5, 5, op=0x72)
    a.log(LRST, tmp=1)
    a.stat(AC, 'rst', None)
    a.label('end')
    return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_446' in old and 'X96_447' not in old, old
    new = old + '; X96_447b JPG uncompressed per profile (DCG on, main off)'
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
    p.IN = {pf: {861: block('dcg'), 1068: block('main')}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf}, (old, new)
