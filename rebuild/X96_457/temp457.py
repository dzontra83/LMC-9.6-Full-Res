"""X96_457 (classes5 on X96_455; replaces 456): tele AND 200 mm 50 MP noise model follows the sensor gain.
457 = 456 + the 200 mm (X96ID 9: the same S5KHPE tele sensor behind the extender, owner 2026-12-23 07:44).
UW dark frame (07:43, 50 MP, vivo ISO 1600, 17 frames): model O 4.4e-5, merged 8.9e-7 (49x, like the main) -> unchanged.
X96_456 notes:

Evidence (owner's covered-lens 50 MP night shots, 2026-12-23 07:34, X96_455):
- The tele's noise profile from the vivo HAL (SENSOR_NOISE_PROFILE, logged by X96_266) is FROZEN: S 2.97e-3,
  O 1.05e-5 at requested ISO null (viewfinder) and 3200 alike. Per unit of gain that equals the main's model at about
  16x (vivo ISO 800): main S/g 1.8e-4, O/g^2 4.3e-8 -> the tele profile matches g = 16.4 (S) / 17.8 (O).
- The tele frames were vivo ISO 3200 (64x; GCam books it as 16x analog x 4 digital), so GCam's model was 4x too low in
  S and 16x in O. Dark frame: 17 frames cut the tele's noise only 6.4x vs the model (main: 59x); boosted JPEG shows
  magenta chroma blotches, blacks R 4.8 / G 3.9 / B 5.6.
Fix, in the 'noise' hook just before it returns the (possibly scaled) Pair[] (pc 4892, every path):
  X96ID '5' (tele), 50 MP GR1 (quick_save == 3), requested ISO X96RISO > 800:
  k = min(X96RISO / 800, 4)   (4 = the vivo HAL's 50 MP tele ceiling, ISO 3200, X96_421b)
  S x k, O x k^2 per CFA channel. Logged once per ISO. Off: x96_telenoise456_off.txt.
Main (its profile follows the gain), 12 MP DCG tele (its dark frame merged fine, 140x), UW, 200 mm: unchanged."""
import struct as s
import dexinfo as d
import reloc306 as p
from af383 import A, method, ops, TYPE
p.INS = False
AC = 'Lacquire;'; OBJ = 'Ljava/lang/Object;'; INT = 'Ljava/lang/Integer;'; DBL = 'Ljava/lang/Double;'
PAIR = 'Landroid/util/Pair;'; SB = 'Ljava/lang/StringBuilder;'
OFF = 'x96_telenoise456_off.txt'; LK = 'X96NZ456'
LOG = 'X96_457 tele / 200 mm 50 MP noise model x gain (frozen vivo tele profile = 16x): S x k, O x k^2, k = ISO / 800 (max 4), ISO '


def assemble():
    (old,) = {d.strings[x[1]] for mi in d.codes for x in ops(mi).values()
              if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
    assert 'X96_455' in old and 'X96_456' not in old and 'X96_457' not in old, old
    new = old + '; X96_457 tele + 200 mm 50 MP noise model follows the gain (S x k, O x k^2, k = ISO / 800 max 4; off: x96_telenoise456_off.txt)'
    p.strings = sorted(set(d.strings + [new, OFF, LK, LOG]))
    p.SI = {x: i for i, x in enumerate(p.strings)}
    p.remap = [p.SI[new if x == old else x] for x in d.strings]
    p.FIELDS = [(c, t, d.strings[n]) for c, t, n in
                (s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80)))]
    p.FREMAP = list(range(len(p.FIELDS)))
    p.NEW_BY_CLASS = {}
    ap = method(AC, 'apply'); ao = ops(ap)
    # the 'noise' hook (GCam's per-frame SENSOR_NOISE_PROFILE, Pair<Double S, Double O>[] per CFA channel)
    assert ao[4282][0] == 0x011a and d.strings[ao[4282][1]] == 'noise'
    assert ao[4892] == [0x0311] and ao[4964] == [0x0e11]                 # return-object v3 / v14
    for pc in (4518, 4623, 4737, 4832):                                    # 'already logged' paths -> 4892
        assert ao[pc][0] & 255 == 0x39 and pc + ao[pc][1] == 4892, pc
    assert ao[4849][0] & 255 == 0x38 and 4849 + ao[4849][1] == 4892
    FF, FS = ao[4765][1], ao[4790][1]                                      # Pair.first / Pair.second
    assert ao[4765][0] == 0x6754 and ao[4790][0] == 0x6a54
    assert p.FIELDS[FF][2] == 'first' and p.FIELDS[FS][2] == 'second' and d.types[p.FIELDS[FF][0]] == PAIR
    a = A()
    a.skip_if_off(OFF, 'end', tmp=6)
    a.prop(5, 'X96ID', 7, 6); a.cs(6, '5'); a.call(OBJ, 'equals', 6, 6, 7, kind=0); a.ifz(6, 'tele', 0x39)
    a.cs(6, '9'); a.call(OBJ, 'equals', 6, 6, 7, kind=0); a.ifz(6, 'end')                    # 200 mm (457)
    a.label('tele')
    a.cs(6, 'quick_save'); a.stat('Lmod/Fix/Pref;', 'MenuValue', 7, 6, kind=0)
    a.c(6, 3); a.if2(0x33, 7, 6, 'end')                                    # if-ne quick_save, 3 -> end (not GR1)
    a.prop(5, 'X96RISO', 7, 6); a.iof(6, 7, TYPE(INT)); a.ifz(6, 'end')
    a.cast(7, TYPE(INT)); a.call(INT, 'intValue', 2, 7, kind=0)            # v2 = requested ISO
    a.e(0x13 | 6 << 8, 800); a.if2(0x37, 2, 6, 'end')                      # if-le ISO, 800 -> end
    a.e(0x83 | 0 << 8 | 2 << 12)                                           # int-to-double v0, v2
    a.e(0x19 | 8 << 8, 0x4089)                                             # v8 = 800.0
    a.e(0xce | 0 << 8 | 8 << 12)                                           # k = ISO / 800
    a.e(0x19 | 8 << 8, 0x4010)                                             # v8 = 4.0
    a.e(0x2f | 6 << 8, 0 | 8 << 8); a.ifz(6, 'kok', 0x3d)                  # cmpl-double; k <= 4 -> keep
    a.e(0x04 | 0 << 8 | 8 << 12)                                           # k = 4.0
    a.label('kok')
    a.e(0xad | 8 << 8, 0 | 0 << 8)                                         # v8 = k * k
    # log once per requested ISO (v7 = Integer ISO)
    a.prop(5, LK, 10, 6); a.call(OBJ, 'equals', 6, 7, 10, kind=0); a.ifz(6, 'lg'); a.go('scale')
    a.label('lg')
    a.cs(6, LK); a.call('Ljava/util/Map;', 'put', None, 5, 6, 7, op=0x72)
    a.e(0x22 | 6 << 8, TYPE(SB)); a.call(SB, '<init>', None, 6, op=0x70, sig='()V')
    a.cs(10, LOG); a.call(SB, 'append', None, 6, 10, sig='(Ljava/lang/String;)' + SB)
    a.call(SB, 'append', None, 6, 2, sig='(I)' + SB)
    a.call(SB, 'toString', 10, 6); a.stat(AC, 'lg', None, 10)
    a.label('scale')
    a.e(0x21 | 2 << 8 | 3 << 12)                                           # array-length v2, v3
    a.c(4, 0)
    a.label('loop')
    a.if2(0x35, 4, 2, 'end')                                               # if-ge i, n -> end
    a.e(0x46 | 6 << 8, 3 | 4 << 8)                                         # aget-object v6, v3, v4
    a.ifz(6, 'next')
    a.e(0x54 | 7 << 8 | 6 << 12, FF); a.cast(7, TYPE(DBL))
    a.call(DBL, 'doubleValue', 12, 7, kind=1)                              # v12 = S
    a.e(0xcd | 12 << 8 | 0 << 12)                                          # S *= k
    a.stat(DBL, 'valueOf', 7, 12, 13, sig='(D)' + DBL)
    a.e(0x54 | 10 << 8 | 6 << 12, FS); a.cast(10, TYPE(DBL))
    a.call(DBL, 'doubleValue', 12, 10, kind=1)                             # v12 = O
    a.e(0xcd | 12 << 8 | 8 << 12)                                          # O *= k^2
    a.stat(DBL, 'valueOf', 10, 12, 13, sig='(D)' + DBL)
    a.e(0x22 | 6 << 8, TYPE(PAIR)); a.call(PAIR, '<init>', None, 6, 7, 10, op=0x70)
    a.e(0x4d | 6 << 8, 3 | 4 << 8)                                         # aput-object v6, v3, v4
    a.label('next')
    a.e(0xd8 | 4 << 8, 4 | 1 << 8)                                         # add-int/lit8 v4, v4, 1
    a.go('loop')
    a.label('end')
    p.IN = {ap: {4892: a}}
    p.REPL, p.REGS, p.OUTS = {}, {}, {}
    p.HELPER = b''
    return bytes(p.build()), {ap}, (old, new)
