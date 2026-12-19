"""X96_427 = 426 + the 50 MP button follows the DCG profile too (viewfinder icon shows 12 MP on P2).

426 made P2 shoot 12 MP but left pref_capture_resolution at '1', so GCam's own button still showed 50 MP.
427, inside pf() (try-covered, reflection only - no new method IDs):
- P2 selected (and 426 not switched off) and pref_capture_resolution == '1':
  remember it (x96_p1_capres426 = '1'), set pref_capture_resolution = '0', commit.
- not on P2 (or 426 switched off) and x96_p1_capres426 == '1':
  pref_capture_resolution = '1', x96_p1_capres426 = '0', commit.
Writes go through SharedPreferences.Editor (putString via reflection, commit directly). The commit re-enters
onSharedPreferenceChanged -> chk() -> pf(), which then has nothing left to write (no loop). chk() restarts the camera
on the resolution change exactly as before, so the icon and the session agree. pf() registers 4 -> 10.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; CLS = 'Ljava/lang/Class;'
SP = 'Landroid/content/SharedPreferences;'; ED = 'Landroid/content/SharedPreferences$Editor;'
SAVE = 'x96_p1_capres426'; CAP = 'pref_capture_resolution'
NEW = [SAVE, 'android.content.SharedPreferences$Editor', 'putString']


def T(t): return d.types.index(t)


def put(a, k, v):                    # editor v4: putString(k, v) by reflection (v5..v8)
    a.cs(5, 'android.content.SharedPreferences$Editor'); a.stat(CLS, 'forName', 5, 5)
    a.c(8, 2); a.e(0x23 | 6 << 8 | 8 << 12, T('[Ljava/lang/Class;'))
    a.e(0x1c | 7 << 8, T(STR)); a.c(8, 0); a.e(0x4d | 7 << 8, 6 | 8 << 8); a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.cs(7, 'putString'); a.call(CLS, 'getMethod', 5, 5, 7, 6)
    a.c(8, 2); a.e(0x23 | 6 << 8 | 8 << 12, T('[Ljava/lang/Object;'))
    a.cs(7, k); a.c(8, 0); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.cs(7, v); a.c(8, 1); a.e(0x4d | 7 << 8, 6 | 8 << 8)
    a.call('Ljava/lang/reflect/Method;', 'invoke', None, 5, 4, 6)


def is_one(a, key, skip):            # v1 = "1".equals(prefs.getString(key, "0")); if not -> skip
    a.cs(1, key); a.cs(2, '0'); a.call(SP, 'getString', 1, 0, 1, 2, op=0x72)
    a.cs(2, '1'); a.call(OBJ, 'equals', 1, 2, 1, kind=0); a.ifz(1, skip)


def to12():                          # before pc 52 (P2 path, returns false)
    a = A(); is_one(a, CAP, 'done')
    a.call(SP, 'edit', 4, 0, op=0x72); put(a, SAVE, '1'); put(a, CAP, '0'); a.call(ED, 'commit', None, 4, op=0x72)
    a.label('done'); return a


def back50():                        # before pc 54 (not P2 / 426 off)
    a = A(); is_one(a, SAVE, 'done')
    a.call(SP, 'edit', 4, 0, op=0x72); put(a, CAP, '1'); put(a, SAVE, '0'); a.call(ED, 'commit', None, 4, op=0x72)
    a.label('done'); return a


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_426' in x]
    new = old + '; X96_427 50 MP button set to 12 MP while P2 (DCG) is selected, restored after'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    pf = method(AC, 'pf')
    p.IN = {pf: {52: to12(), 54: back50()}}
    p.REPL = {}
    p.REGS, p.OUTS = {pf: 10}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf}, (old, new)
