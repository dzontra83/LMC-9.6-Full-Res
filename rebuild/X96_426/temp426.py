"""X96_426 = 425 + LMC profile 2 (renamed 'DCG' in the config) always shoots 12 MP (DCG); Experimental off switch.

pf() (the 50 MP toggle read: pref_capture_resolution == '1') now first checks pref_lib_profile_selection_key: '1' (the
2nd profile) -> 12 MP, unless x96_p2dcg426_off.txt. Xenius latches the resolution in X96RES when GCam builds its static
metadata, and chk() (called from onSharedPreferenceChanged) restarts the camera when pf() no longer matches X96RES - the
same path the 50 MP button uses. So picking P2 restarts into 12 MP, picking P1 restarts into whatever the 50 MP button
says. The 50 MP button keeps its own state (only ignored while P2 is selected).
Experimental menu: 7th checkbox 'P2 (DCG) follows the 50 MP button (426 off)' = x96_p2dcg426_off.txt.
"""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method

p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; SP = 'Landroid/content/SharedPreferences;'
OFF = 'x96_p2dcg426_off.txt'
LABEL = 'P2 (DCG) follows the 50 MP button (426 off)'
NEW = [OFF, LABEL, 'pref_lib_profile_selection_key']


def p2_block():                       # before pc 28 of pf(): v0 = default SharedPreferences; v1..v3 free
    a = A()
    a.cs(1, 'pref_lib_profile_selection_key'); a.cs(2, '0')
    a.call(SP, 'getString', 1, 0, 1, 2, op=0x72)            # v1 = prefs.getString(key, "0")
    a.cs(2, '1'); a.call(OBJ, 'equals', 1, 2, 1, kind=0)     # v1 = "1".equals(v1)  (P2 selected)
    a.ifz(1, 'cont')
    a.skip_if_off(OFF, 'cont', 1)
    a.c(1, 0); a.e(0x0f | 1 << 8)                            # return false -> 12 MP
    a.label('cont')
    return a


def menu_items():
    u = A(); u.c(6, 6); u.cs(7, LABEL); u.e(0x4d | 7 << 8, 4 | 6 << 8)
    u.cs(7, OFF); u.stat(AC, 'flag154', 7, 7, kind=0); u.e(0x4e | 7 << 8, 5 | 6 << 8)
    v = A(); v.c(2, 6); v.cs(3, OFF); v.e(0x4d | 3 << 8, 1 | 2 << 8)
    return u, v


MI1, MI2 = 210, 34


def assemble():
    (old,) = [x for x in d.strings if x.startswith('X96_305 exact') and 'X96_425' in x]
    new = old + '; X96_426 LMC profile 2 (DCG) = 12 MP (Experimental off: x96_p2dcg426_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEW))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    pf = method(AC, 'pf')
    p.IN = {pf: {28: p2_block()}}
    m1 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V')
    m2 = method('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
    u, v = menu_items()
    p.IN[m1] = {MI1: u}; p.IN[m2] = {MI2: v}
    p.REPL = {m1: {126: [0x0313, 7]}, m2: {0: [0x0013, 7]}}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {pf, m1, m2}, (old, new)
