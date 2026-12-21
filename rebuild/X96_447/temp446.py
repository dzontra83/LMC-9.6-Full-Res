"""X96_446 classes5 (on X96_445): the front camera always shoots 12 MP on the main profile.
- acquire.apply, camera-open hook (before 'X96_090 open camera'): System property X96OPEN445 = opened camera id, then pf().
- acquire.pf() (reads the LMC profile / GCam resolution, called by chk() on every pref change): new block right after
  the SharedPreferences are fetched.
  Front open (X96OPEN445 == '1', not off by Download/x96_front446_off.txt): profile P2 -> P1 and 50 MP -> 12 MP, each
  remembered (x96_front_prof446 / x96_front_res446 = '1'), one commit; the 426/428 profile logic is skipped while on
  the front. The commit re-enters chk() -> pf(); chk restarts the camera when the resolution changed (as for a
  manual 50 MP toggle), so the front comes back at 12 MP before the first shot.
  Rear open (X96OPEN445 set and != '1'): whatever was remembered is put back (profile P2, 50 MP), flags cleared, one
  commit; then the normal 426/428 logic runs (P2 -> 12 MP button etc.). Restores only on a front -> rear switch in the
  same process (X96PREV446 == '1'), so a restart can not loop. Before any camera opened the block does nothing.
- acquire.rst() (the X96_076 camera restart): when the front is open, the relaunch intent gets
  android.intent.extra.USE_FRONT_CAMERA = true (as LMC's own front restart does), so the app comes back on the front."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops

p.INS = False
AC = 'Lacquire;'
SP = 'Landroid/content/SharedPreferences;'
ED = 'Landroid/content/SharedPreferences$Editor;'
PROP = 'X96OPEN445'
OFF = 'x96_front446_off.txt'
FP, FR = 'x96_front_prof446', 'x96_front_res446'
PROF, RES = 'pref_lib_profile_selection_key', 'pref_capture_resolution'
LF = 'X96_446 front camera: main profile + 12 MP (restored on rear)'
LR = 'X96_446 rear camera: profile / 50 MP from before the front restored'
PREV = 'X96PREV446'
FRONTX = 'android.intent.extra.USE_FRONT_CAMERA'
LRST = 'X96_446 restart stays on the front camera'
NEWS = ['X96_446 profile changed -> restarting the camera app', PROP, OFF, FP, FR, LF, LR, '', PREV, FRONTX, LRST, 'android.content.Intent', 'putExtra']


def put(a, key, val):
    # editor in v4; reflection like 427 (no new method ids)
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
    a.cs(7, val); a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.call('Ljava/lang/reflect/Method;', 'invoke', None, 5, 4, 6)


def restart_if(a, flag, lab):
    # the DCG profile's session state (X96DCG339, 14-bit black 1024, DCG ISO / boost) only resets with a restart;
    # X96RST makes chk() skip its own restart for the same commit
    a.ifz(flag, lab)
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.cs(5, 'X96RST'); a.call('Ljava/util/Map;', 'put', None, 1, 5, 5, op=0x72)
    a.log('X96_446 profile changed -> restarting the camera app', tmp=1)
    a.stat('Lacquire;', 'rst', None)
    a.label(lab)


def p_type(t):
    return d.types.index(t)


def getstr_is1(a, key, default, out):
    a.cs(1, key); a.cs(5, default)
    a.call(SP, 'getString', out, 0, 1, 5, op=0x72)
    a.cs(1, '1'); a.call('Ljava/lang/Object;', 'equals', out, 1, out, kind=0)


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_445' in old and 'X96_446' not in old, old
    new = old + '; X96_446 front = main profile + 12 MP'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    oldf = [(c, t, d.strings[n]) for c, t, n in
            (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    B, C = d.types.index('Ljava/lang/Boolean;'), d.types.index('Ljava/lang/Class;')
    added = [x for x in [(B, C, 'TYPE'), (B, B, 'TRUE')] if x not in oldf]
    p.FIELDS = sorted(oldf + added, key=lambda x: (x[0], x[2], x[1]))
    p.FREMAP = [p.FIELDS.index(x) for x in oldf]
    FTYPE, FTRUE = p.FIELDS.index((B, C, 'TYPE')), p.FIELDS.index((B, B, 'TRUE'))
    p.NEW_BY_CLASS = {}
    pf = method(AC, 'pf')
    po = ops(pf)
    assert po[24][0] & 255 == 0x71 and po[27][0] == 0x000c and po[28][0] & 255 == 0x1a
    assert d.strings[po[28][1]] == PROF
    ret = [pc for pc, x in po.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == RES][-1]   # final resolution read
    assert po[ret + 4][0] & 255 == 0x72
    a = A()
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.cs(2, PROP); a.call('Ljava/util/Map;', 'get', 1, 1, 2, op=0x72)
    a.ifz(1, 'end')                                                  # no camera opened yet
    a.cs(2, '1'); a.call('Ljava/lang/Object;', 'equals', 1, 2, 1, kind=0)
    a.ifz(1, 'rear')
    a.skip_if_off(OFF, 'end', tmp=1)
    getstr_is1(a, PROF, '0', 2)
    getstr_is1(a, RES, '0', 3)
    a.e(0x96 | 1 << 8, 2 | 3 << 8)                                    # or-int v1, v2, v3
    a.ifz(1, ret)
    a.call(SP, 'edit', 4, 0, op=0x72)
    a.ifz(2, 'f_res')
    put(a, FP, '1'); put(a, PROF, '0')
    a.label('f_res')
    a.ifz(3, 'f_commit')
    put(a, FR, '1'); put(a, RES, '0')
    a.label('f_commit')
    a.call(ED, 'commit', None, 4, op=0x72)
    a.log(LF, tmp=1)
    restart_if(a, 2, 'f_done')                                        # profile changed: restart on the front
    a.go(ret)
    a.label('rear')
    a.stat('Ljava/lang/System;', 'getProperties', 1)
    a.cs(2, PREV); a.call('Ljava/util/Map;', 'get', 1, 1, 2, op=0x72)
    a.cs(2, '1'); a.call('Ljava/lang/Object;', 'equals', 1, 2, 1, kind=0)
    a.ifz(1, 'end')                                                  # only a front -> rear switch in this process
    getstr_is1(a, FP, '', 2)
    getstr_is1(a, FR, '', 3)
    a.e(0x96 | 1 << 8, 2 | 3 << 8)
    a.ifz(1, 'end')
    a.call(SP, 'edit', 4, 0, op=0x72)
    a.ifz(2, 'r_res')
    put(a, PROF, '1'); put(a, FP, '')
    a.label('r_res')
    a.ifz(3, 'r_commit')
    put(a, RES, '1'); put(a, FR, '')
    a.label('r_commit')
    a.call(ED, 'commit', None, 4, op=0x72)
    a.log(LR, tmp=1)
    restart_if(a, 2, 'r_done')                                        # profile changed: restart (rear)
    a.label('end')
    # open hook in apply: X96OPEN445 = id (v14), then pf()
    ap = method(AC, 'apply')
    ao = ops(ap)
    (at,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x71 and d.methods[x[1]][1] == 'g' and d.methods[x[1]][0] == 'LX96V;'
             and ao.get(pc + 3, (0,))[0] & 255 == 0x0c and any(d.strings[y[1]] == 'X96_090 open camera ' for q, y in ao.items()
             if pc < q < pc + 20 and y[0] & 255 == 0x1a)]
    b = A()
    # only v1 / v10 are free here; v14 (the id, returned below) is parked in X96OPEN445 and read back
    b.ifz(14, 'skip')
    b.stat('Ljava/lang/System;', 'getProperties', 1)
    b.cs(10, PROP); b.call('Ljava/util/Map;', 'put', 10, 1, 10, 14, op=0x72)   # v10 = previous id
    b.cs(14, PREV)
    b.ifz(10, 'noprev')
    b.call('Ljava/util/Map;', 'put', None, 1, 14, 10, op=0x72)
    b.go('back')
    b.label('noprev')
    b.call('Ljava/util/Map;', 'remove', None, 1, 14, op=0x72)
    b.label('back')
    b.cs(10, PROP); b.call('Ljava/util/Map;', 'get', 14, 1, 10, op=0x72)
    b.stat(AC, 'pf', None)
    b.label('skip')
    rs = method(AC, 'rst')
    ro = ops(rs)
    (sa,) = [pc for pc, x in ro.items() if x[0] & 255 == 0x6e and d.methods[x[1]][1] == 'startActivity']
    r = A()
    r.stat('Ljava/lang/System;', 'getProperties', 2)
    r.cs(3, PROP); r.call('Ljava/util/Map;', 'get', 2, 2, 3, op=0x72)
    r.cs(3, '1'); r.call('Ljava/lang/Object;', 'equals', 2, 3, 2, kind=0)
    r.ifz(2, 'rskip')
    r.cs(4, 'android.content.Intent'); r.stat('Ljava/lang/Class;', 'forName', 4, 4)
    r.c(6, 2); r.e(0x23 | 5 << 8 | 6 << 12, p_type('[Ljava/lang/Class;'))
    r.e(0x1c | 7 << 8, p_type('Ljava/lang/String;')); r.c(6, 0); r.e(0x4d | 7 << 8, 5 | 6 << 8)
    r.e(0x62 | 7 << 8, FTYPE); r.c(6, 1); r.e(0x4d | 7 << 8, 5 | 6 << 8)
    r.cs(7, 'putExtra'); r.call('Ljava/lang/Class;', 'getMethod', 4, 4, 7, 5)
    r.c(6, 2); r.e(0x23 | 5 << 8 | 6 << 12, p_type('[Ljava/lang/Object;'))
    r.cs(7, FRONTX); r.c(6, 0); r.e(0x4d | 7 << 8, 5 | 6 << 8)
    r.e(0x62 | 7 << 8, FTRUE); r.c(6, 1); r.e(0x4d | 7 << 8, 5 | 6 << 8)
    r.call('Ljava/lang/reflect/Method;', 'invoke', None, 4, 1, 5)
    r.log(LRST, tmp=2)
    r.label('rskip')
    p.IN = {pf: {28: a}, ap: {at: b}, rs: {sa: r}}
    p.REPL = {}
    p.REGS, p.OUTS = {rs: 8}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf, ap}, (old, new)
