"""X96_448d (classes5 on X96_448b): GCam's static metadata for every lens gets that lens's LMC state.

GCam builds the static metadata of all cameras once, at app start (tbt.x, 'sensor' hooks in acquire.apply). LMC's
UpdateGawbData there reads white level, Google AWB table and GR/GB with LensValue.GetCurrentLens(), i.e. the lens
the app started on. With the soft lens switch (430-442) the app never rebuilds it, so main / UW / tele shot after a
switch used the start lens's white level and AWB data (pink highlights). Here the pnu 'sensor' hook sets
LensValue.suffix_back to the lens being built (3 '', 4 '_2', 5 '_3', 9 '_4', as LMC's aux buttons) and the
StaticMetadata 'sensor' hook restores the start lens. Off: x96_sm448d_off.txt."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; STR = 'Ljava/lang/String;'; CLS = 'Ljava/lang/Class;'
FLD = 'Ljava/lang/reflect/Field;'; MTH = 'Ljava/lang/reflect/Method;'; MAP = 'Ljava/util/Map;'; SYS = 'Ljava/lang/System;'
OFF = 'x96_sm448d_off.txt'; KEY = 'X96SB448D'; NUL = 'X96NULL448D'
LENS = (('3', ''), ('4', '_2'), ('5', '_3'), ('9', '_4'))
L1 = 'X96_448d static metadata for camera '; L2 = " built with LMC lens suffix '"
NEWS = [OFF, KEY, NUL, 'mod.lens.LensValue', 'suffix_back', 'set', L1, L2, "' (white level, AWB)"] + [x for _, x in LENS] + [i for i, _ in LENS]


def field(a, out):            # v{out} = LensValue.suffix_back Field (accessible); uses v0, v3
    a.cs(0, 'mod.lens.LensValue'); a.stat(CLS, 'forName', 0, 0)
    a.cs(out, 'suffix_back'); a.call(CLS, 'getDeclaredField', out, 0, out)
    a.c(3, 1); a.call(FLD, 'setAccessible', None, out, 3)


def setf(a, f, val):          # f.set(null, v{val}) through Method.invoke; uses v3, v9, v10
    a.c(3, 2); a.e(0x23 | 9 << 8 | 3 << 12, TYPE('[Ljava/lang/Class;'))
    a.e(0x1c | 10 << 8, TYPE(OBJ))
    a.c(3, 0); a.e(0x4d | 10 << 8, 9 | 3 << 8)
    a.c(3, 1); a.e(0x4d | 10 << 8, 9 | 3 << 8)
    a.e(0x1c | 10 << 8, TYPE(FLD)); a.cs(3, 'set'); a.call(CLS, 'getMethod', 10, 10, 3, 9)
    a.c(3, 2); a.e(0x23 | 9 << 8 | 3 << 12, TYPE('[Ljava/lang/Object;'))
    a.c(3, 1); a.e(0x4d | val << 8, 9 | 3 << 8)
    a.call(MTH, 'invoke', None, 10, f, 9)


def pick():                   # pnu branch: v2 = camera id; never touches v11 (catch handler's StringBuilder) or v14
    a = A(); a.skip_if_off(OFF, 'end', tmp=0)
    for i, (cid, suf) in enumerate(LENS):
        a.cs(0, cid); a.call(OBJ, 'equals', 0, 0, 2, kind=0); a.ifz(0, 'n%d' % i)
        a.cs(4, suf); a.go('set'); a.label('n%d' % i)
    a.go('end')
    a.label('set')
    field(a, 1)
    a.stat(SYS, 'getProperties', 6); a.cs(7, KEY); a.call(MAP, 'get', 8, 6, 7, op=0x72); a.ifz(8, 'saved', 0x39)
    a.c(3, 0); a.call(FLD, 'get', 8, 1, 3); a.ifz(8, 'keep', 0x39)
    a.cs(8, NUL)                                                  # start lens suffix not set yet: restore null
    a.label('keep')
    a.call(MAP, 'put', None, 6, 7, 8, op=0x72)
    a.label('saved')
    setf(a, 1, 4)
    a.msg(10, 0, L1, (STR, 2), L2, (STR, 4), "' (white level, AWB)")
    a.label('end'); return a


def back():                   # StaticMetadata branch: put the start lens back
    a = A(); a.skip_if_off(OFF, 'end', tmp=0)
    a.stat(SYS, 'getProperties', 6); a.cs(7, KEY); a.call(MAP, 'remove', 8, 6, 7, op=0x72); a.ifz(8, 'end')
    a.cs(7, NUL); a.call(OBJ, 'equals', 7, 7, 8, kind=0); a.ifz(7, 'val')
    a.c(8, 0)
    a.label('val')
    field(a, 1); setf(a, 1, 8)
    a.label('end'); return a


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert '339 off on tele' in old and 'X96_448d' not in old, old
    new = old + '; X96_448d per-lens LMC white level / AWB in static metadata (off: x96_sm448d_off.txt)'
    p.strings = sorted(set(d.strings + [new] + NEWS))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    (ms,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == 'X96 static metadata for camera ']
    at1 = ms - 5                                                  # new-instance v10, StringBuilder
    assert ao[at1][0] == 0x0a22, hex(ao[at1][0])
    assert ao[at1 - 3][0] & 255 == 0x72 and d.methods[ao[at1 - 3][1]][1] == 'put'
    (sm,) = [pc for pc, x in ao.items() if x[0] & 255 == 0x1a and d.strings[x[1]] == 'X96RES']
    at2 = sm - 4                                                  # invoke-static getProperties after instance-of StaticMetadata
    assert ao[at2][0] & 255 == 0x71 and d.methods[ao[at2][1]][1] == 'getProperties'
    assert ao[at2 - 2][0] & 255 == 0x38 and ao[at2 - 4][0] & 255 == 0x20
    p.IN = {ap: {at1: pick(), at2: back()}}
    p.REPL = {}
    p.REGS, p.OUTS = {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
