"""X96_428 = 427 + P2 (DCG) shoots HDR+ Enhanced (fresh frames at GCam's plan); Experimental off switch.

Why (2026-12-19 13:39:59, DCG main 12 MP, bright window): the shot was ZSL. Its frames were viewfinder frames that the
vivo AE exposed for the dark room (10 ms ISO 406), so the sky was clipped in G and B before HDR+ (69 % of the sky at
the clip point; equal G/B = grey). GCam's own plan for the same shot was 2.33 ms ISO 400 (336), 2.1 EV darker - about
what RawR used (3.3 ms ISO 401, sky clean). In 12 MP DCG, GCam cannot steer the viewfinder exposure (libgcam:
"viewfinder_short_tet 0.000 ms"), so ZSL frames never carry its highlight plan. HDR+ Enhanced (pref_camera_hdr_plus_key
'on') takes every frame fresh at the plan, which is how FullRes 50 MP already shoots.

What, inside pf() (try-covered, reflection only - no new method IDs), next to 427's button code:
- P2 selected, 426 on, 428 on, and pref_camera_hdr_plus_key != 'on': remember the old value in x96_p1_hdrplus428,
  set 'on', commit.
- P2 selected but 428 switched off, or not on P2 (or 426 off): if x96_p1_hdrplus428 is not empty, write it back to
  pref_camera_hdr_plus_key, clear it, commit.
The commit re-enters onSharedPreferenceChanged -> chk() -> pf(), which then has nothing to write (no loop). GCam reads
the HDR+ mode itself; no camera restart is needed for it (427's restart on the resolution change stays as it was).
Experimental menu: 8th checkbox 'P2 (DCG) uses HDR+ Enhanced (428 off)' = x96_p2hdre428_off.txt.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; CLS = 'Ljava/lang/Class;'
SP = 'Landroid/content/SharedPreferences;'; ED = 'Landroid/content/SharedPreferences$Editor;'
OFF = 'x96_p2hdre428_off.txt'
LABEL = 'P2 (DCG) uses HDR+ Enhanced (428 off)'
SAVE = 'x96_p1_hdrplus428'; HDR = 'pref_camera_hdr_plus_key'
NEW = [OFF, LABEL, SAVE, HDR, 'on', 'auto', '']


def T(t): return d.types.index(t)


def put(a, k, v=None, vreg=None):    # editor v4: putString(k, v) by reflection (v5..v8); value const or register
    a.cs(5, 'android.content.SharedPreferences$Editor'); a.stat(CLS, 'forName', 5, 5)
    a.c(8, 2); a.e(0x23 | 6 << 8 | 8 << 12, T('[Ljava/lang/Class;'))
    a.e(0x1c | 7 << 8, T(STR)); a.c(8, 0); a.e(0x4d | 7 << 8, 6 | 8 << 8); a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.cs(7, 'putString'); a.call(CLS, 'getMethod', 5, 5, 7, 6)
    a.c(8, 2); a.e(0x23 | 6 << 8 | 8 << 12, T('[Ljava/lang/Object;'))
    a.cs(7, k); a.c(8, 0); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    if vreg is None:
        a.cs(7, v)
    else:
        a.mov(7, vreg)
    a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.call('Ljava/lang/reflect/Method;', 'invoke', None, 5, 4, 6)


def restore(a, done):                # v9 = saved; if not empty -> HDR = saved, SAVE = '', commit
    a.cs(1, SAVE); a.cs(2, ''); a.call(SP, 'getString', 9, 0, 1, 2, op=0x72)
    a.ifz(9, done)
    a.cs(2, ''); a.call(OBJ, 'equals', 1, 2, 9, kind=0); a.ifz(1, 'write', 0x38); a.go(done)
    a.label('write')
    a.call(SP, 'edit', 4, 0, op=0x72); put(a, HDR, vreg=9); put(a, SAVE, ''); a.call(ED, 'commit', None, 4, op=0x72)


def p2():                            # before pc 153 (P2 path, after 427's button code; returns false next)
    a = A()
    a.skip_if_off(OFF, 'rest', 1)
    a.cs(1, HDR); a.cs(2, 'auto'); a.call(SP, 'getString', 9, 0, 1, 2, op=0x72)
    a.cs(2, 'on'); a.call(OBJ, 'equals', 1, 2, 9, kind=0); a.ifz(1, 'done', 0x39)
    a.call(SP, 'edit', 4, 0, op=0x72); put(a, SAVE, vreg=9); put(a, HDR, 'on'); a.call(ED, 'commit', None, 4, op=0x72)
    a.go('done')
    a.label('rest')
    restore(a, 'done')
    a.label('done'); return a


def off_p2():                        # before pc 155 (not P2 / 426 off), then 427's button restore
    a = A(); restore(a, 'done'); a.label('done'); return a


def menu_items():
    u = A(); u.c(6, 7); u.cs(7, LABEL); u.e(0x4d | 7 << 8, 4 | 6 << 8)
    u.cs(7, OFF); u.stat(AC, 'flag154', 7, 7, kind=0); u.e(0x4e | 7 << 8, 5 | 6 << 8)
    v = A(); v.c(2, 7); v.cs(3, OFF); v.e(0x4d | 3 << 8, 1 | 2 << 8)
    return u, v


MI1, MI2 = 223, 39


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_427' in x]
    new = old + '; X96_428 P2 (DCG) uses HDR+ Enhanced, restored after (Experimental off: x96_p2hdre428_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    pf = method(AC, 'pf')
    p.IN = {pf: {153: p2(), 155: off_p2()}}
    m1 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
    m2 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
    u, v = menu_items()
    p.IN[m1] = {MI1: u}; p.IN[m2] = {MI2: v}
    p.REPL = {m1: {126: [0x0313, 8]}, m2: {0: [0x0013, 8]}}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf, m1, m2}, (old, new)
