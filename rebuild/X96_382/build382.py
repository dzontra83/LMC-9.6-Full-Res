#!/usr/bin/env python3
"""X96_382. Exact parent: X96_381. classes5 (acquire.apply, acquire.hp278, acquire.rg + marker) + new native
lib/arm64-v8a/libx96hl382.so (native/hl382.c, freestanding, no imports).

Owner 2026-12-16 10:50: pink burnt-out sun / sky in 12 MP (DCG) - "Do option 1 for all lenses, and add option 2 if it can
automatically check at the end". RAW_LEVELS (x96 6d106229): green clips first (~3,700 green samples at 8696 against
180 red / 290 blue); GCam's Sabre green_clipping_point = inf, so clipped areas keep the WB ratio and turn pink.
1. RAW highlight clip, every 12 MP RAW frame GCam receives (hp278, all lenses; 50 MP untouched): native mode 1 finds
   the frame's clip level and makes every clipped 2x2 cell neutral white after the camera's WB gains
   (COLOR_CORRECTION_GAINS of the latest result, stored by apply as X96WB382). Off: x96_hlclip382_off.txt.
2. Final-RGB check (rg, before crg212, 12 MP): native mode 2 counts bright pink / salmon near-neutral pixels and only
   when there are enough lifts their lower channels towards white. Off: x96_hlrgb382_off.txt.
Natives: libx96hl382 JNI_OnLoad registers TemporalBinning$N.c(ByteBuffer,III)I and N.n(II)V (both unused by the app).
The app sets X96HL382 = '-' before System.loadLibrary and '1' only after it returns (JNI_OnLoad returns JNI_ERR when
registration fails -> loadLibrary throws -> natives never called).

Usage: python3 build382.py XENIUS_X96_381_UNSIGNED.apk XENIUS_X96_382_UNSIGNED.apk  (libx96hl382.so next to this script,
built with the clang line in README382.md)
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'dd6b94eecf0ee71adba310b0bd8306b6487354c9f06527dd6bbf64c5ca84d234', 'parent is not exact X96_381'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'c6cbf88079c7278b548f601155a659cda49339091f0d2104c166b8d2044f6707'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_381' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_382 12 MP highlight clip: clipped RAW cells neutral after WB (off: x96_hlclip382_off.txt), final-RGB pink highlight check (off: x96_hlrgb382_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG


OFF1, OFF2 = 'x96_hlclip382_off.txt', 'x96_hlrgb382_off.txt'
LRAW, LRGB = 'X96_382 RAW highlight clip cells=', 'X96_382 RGB highlight check (changed, <0 = found too few)='
NEWS = [NEWMSG, OFF1, OFF2, LRAW, LRGB, 'X96WB382', 'X96HL382', 'X96HLT382', 'x96hl382', 'getRed', 'getGreenEven', 'getBlue',
        ' clip=', ' cam=']
NEW = [k for k in NEWS if k not in d.strings or k == NEWMSG]
for k in NEW: assert k == NEWMSG or k not in d.strings, k
for k in ('X96ID', '1', '-'): assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
def T(t): return d.types.index(t)
APPLY = M('Lacquire;', 'apply'); HP = M('Lacquire;', 'hp278'); RG = M('Lacquire;', 'rg')
FLAG, LG, ON = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'on')
EQ = M('Ljava/lang/Object;', 'equals'); GETCLASS = M('Ljava/lang/Object;', 'getClass')
GETP = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put')
LOADLIB = M('Ljava/lang/System;', 'loadLibrary'); NANO = M('Ljava/lang/System;', 'nanoTime')
GETMETHOD = M('Ljava/lang/Class;', 'getMethod'); INVOKE = M('Ljava/lang/reflect/Method;', 'invoke')
FLOATV = M('Ljava/lang/Float;', 'floatValue'); LONGV = M('Ljava/lang/Long;', 'longValue')
LONGOF = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
PRW_A, PRW_B, PRW_C, PRW_G = M('Lprw;', 'a'), M('Lprw;', 'b'), M('Lprw;', 'c'), M('Lprw;', 'g')
PRV_BUF, PRV_RS = M('Lprv;', 'getBuffer'), M('Lprv;', 'getRowStride')
LGET = M('Ljava/util/List;', 'get'); ISRO = M('Ljava/nio/ByteBuffer;', 'isReadOnly'); PRO_A = M('Lpro;', 'a')
NC = M('LTemporalBinning$N;', 'c', '(Ljava/nio/ByteBuffer;III)I'); NN = M('LTemporalBinning$N;', 'n', '(II)V')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;'); SBT = M('Ljava/lang/StringBuilder;', 'toString', '()Ljava/lang/String;')
SBI_ = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
TSB, TPRW, TPRV, TFLOAT, TLONG = T('Ljava/lang/StringBuilder;'), T('Lprw;'), T('Lprv;'), T('Ljava/lang/Float;'), T('Ljava/lang/Long;')
FG = [i for i, f in enumerate(oldfields) if d.types[f[0]] == 'Landroid/hardware/camera2/CaptureResult;' and f[2] == 'COLOR_CORRECTION_GAINS']
assert len(FG) == 1; FG = FG[0]

# 1. apply: store the latest result's WB gains (viewfinder result branch, v5 = properties, v14 = Lpro result)
o = ops(APPLY)
assert o[3039] == [0x061a, S('X96FD')] and o[3044] == [0x0a22, TSB] and o[3049] == [0x001a, S('X96 zsl exposure ns=')]
assert o[2979][0] & 255 == 0x71 and o[2982] == [0x050c]
t = p.A()
t.e(0x62 | 7 << 8, FG); t.inv(0x72, PRO_A, 14, 7); t.mr(7, 2); t.ifz(7, 'end')
t.cs(6, 'X96WB382'); t.inv(0x72, MPUT, 5, 6, 7)
t.label('end')
p.IN[APPLY] = {3044: t}

# 2. hp278 (every RAW frame GCam receives): RAW highlight clip
o = ops(HP)
assert o[0] == [0x001a, S('x96_hlev332_on.txt')]
r_ = s.unpack_from('<HHH', d.b, d.codes[HP]); assert r_[0] == 16 and r_[1] == 1 and r_[2] >= 4, r_
t = p.A()
t.cs(0, OFF1); t.inv(0x71, FLAG, 0); t.mr(0); t.ifz(0, 'end', 0x39)
t.inv(0x71, ON); t.mr(0); t.ifz(0, 'end', 0x39)
t.iof(0, 15, TPRW); t.ifz(0, 'end')
t.e(0x07 | 9 << 8 | 15 << 12); t.cast(9, TPRW)
t.inv(0x72, PRW_A, 9); t.mr(0); t.e(0x13 | 1 << 8, 32); t.if2(0x33, 0, 1, 'end')
t.inv(0x71, GETP); t.mr(1, 2)
t.cs(2, 'X96HL382'); t.inv(0x72, MGET, 1, 2); t.mr(3, 2); t.ifz(3, 'have', 0x39)
t.cs(4, '-'); t.inv(0x72, MPUT, 1, 2, 4)
t.cs(4, 'x96hl382'); t.inv(0x71, LOADLIB, 4)
t.cs(4, '1'); t.inv(0x72, MPUT, 1, 2, 4); t.e(0x07 | 3 << 8 | 4 << 12)
t.label('have')
t.cs(4, '1'); t.inv(0x6e, EQ, 4, 3); t.mr(4); t.ifz(4, 'end')
t.cs(2, 'X96WB382'); t.inv(0x72, MGET, 1, 2); t.mr(3, 2); t.ifz(3, 'end')
t.inv(0x6e, GETCLASS, 3); t.mr(4, 2); t.e(0x12 | 6 << 8)
for name, reg in (('getRed', 8), ('getGreenEven', 10), ('getBlue', 11)):
    t.cs(5, name); t.inv(0x6e, GETMETHOD, 4, 5, 6); t.mr(7, 2); t.inv(0x6e, INVOKE, 7, 3, 6); t.mr(reg, 2)
    t.cast(reg, TFLOAT); t.inv(0x6e, FLOATV, reg); t.mr(reg)
t.e(0x15 | 12 << 8, 0x4380)                                                      # 256.0f
for reg in (8, 11):
    t.e(0xc8 | reg << 8 | 12 << 12); t.e(0xc9 | reg << 8 | 10 << 12); t.e(0x87 | reg << 8 | reg << 12)   # (int)(g*256/gG)
t.inv(0x72, PRW_G, 9); t.mr(3, 2); t.e(0x12 | 0 << 8); t.inv(0x72, LGET, 3, 0); t.mr(3, 2); t.cast(3, TPRV)
t.inv(0x72, PRV_BUF, 3); t.mr(12, 2); t.inv(0x72, PRV_RS, 3); t.mr(13)
t.inv(0x72, PRW_C, 9); t.mr(6); t.inv(0x72, PRW_B, 9); t.mr(7)
t.ifz(12, 'end'); t.inv(0x6e, ISRO, 12); t.mr(0); t.ifz(0, 'end', 0x39)
t.e(0xe0 | 4 << 8, 7 | 16 << 8); t.e(0xb6 | 4 << 8 | 6 << 12)                     # v4 = w | h << 16
t.e(0xe0 | 5 << 8, 11 | 12 << 8); t.e(0xb6 | 5 << 8 | 8 << 12)                    # v5 = gR | gB << 12
t.e(0x15 | 0 << 8, 0x0100); t.e(0xb6 | 5 << 8 | 0 << 12)                          #      | mode 1 << 24
t.inv(0x71, NC, 12, 4, 13, 5); t.mr(0); t.ifz(0, 'end', 0x3d)
t.inv(0x71, NANO); t.mr(2, 1)                                                     # v2:v3 = now
t.cs(4, 'X96HLT382'); t.inv(0x72, MGET, 1, 4); t.mr(5, 2); t.ifz(5, 'log')
t.cast(5, TLONG); t.inv(0x6e, LONGV, 5); t.mr(6, 1)
t.e(0x9c | 6 << 8, 2 | 6 << 8)                                                     # sub-long v6, v2, v6
t.e(0x17 | 8 << 8, 2000000000 & 0xffff, 2000000000 >> 16)                          # const-wide/32 v8, 2 s
t.e(0x31 | 6 << 8, 6 | 8 << 8); t.ifz(6, 'end', 0x3a)                              # < 2 s since last log
t.label('log')
t.inv(0x71, LONGOF, 2, 3); t.mr(6, 2); t.inv(0x72, MPUT, 1, 4, 6)
t.e(0x12 | 4 << 8); t.e(0x12 | 6 << 8); t.e(0x15 | 8 << 8, 0x0300)
t.inv(0x71, NC, 4, 6, 6, 8); t.mr(6)                                               # mode 3: clip level
t.e(0x22 | 4 << 8, TSB); t.inv(0x70, SBI, 4)
t.cs(5, LRAW); t.inv(0x6e, SBS, 4, 5); t.inv(0x6e, SBI_, 4, 0)
t.cs(5, ' clip='); t.inv(0x6e, SBS, 4, 5); t.inv(0x6e, SBI_, 4, 6)
t.cs(5, ' cam='); t.inv(0x6e, SBS, 4, 5)
t.cs(8, 'X96ID'); t.inv(0x72, MGET, 1, 8); t.mr(8, 2); t.inv(0x6e, SBO, 4, 8)
t.inv(0x6e, SBT, 4); t.mr(5, 2); t.inv(0x71, LG, 5)
t.label('end')
p.IN[HP] = {0: t}

# 3. rg (GCam's final RGB): automatic pink-highlight check, 12 MP only, before crg212
o = ops(RG)
assert o[158] == [0x0877, M('Lacquire;', 'crg212'), 0x0003] and o[161] == [0x0b0a] and o[86][0] & 255 == 0x77
t = p.A()
t.inv(0x71, ON); t.mr(0); t.ifz(0, 'end', 0x39)
t.e(0x12 | 0 << 8 | 3 << 12); t.if2(0x33, 10, 0, 'end')                              # 3 channels
t.cs(0, OFF2); t.inv(0x71, FLAG, 0); t.mr(0); t.ifz(0, 'end', 0x39)
t.inv(0x71, GETP); t.mr(0, 2); t.cs(1, 'X96HL382'); t.inv(0x72, MGET, 0, 1); t.mr(1, 2)
t.cs(2, '1'); t.inv(0x6e, EQ, 2, 1); t.mr(2); t.ifz(2, 'end')
t.e(0x04 | 0 << 8 | 3 << 12); t.e(0x13 | 2 << 8, 32); t.e(0xa5 | 0 << 8, 0 | 2 << 8)    # v0:v1 = addr >>> 32
t.e(0x84 | 1 << 8 | 0 << 12); t.e(0x84 | 0 << 8 | 3 << 12)                          # v1 = hi, v0 = lo
t.inv(0x71, NN, 0, 1)
t.e(0xe0 | 0 << 8, 6 | 16 << 8); t.e(0xb6 | 0 << 8 | 5 << 12)                          # v0 = w | h << 16
t.e(0x15 | 11 << 8, 0x0200); t.e(0xe0 | 1 << 8, 7 | 8 << 8); t.e(0xb6 | 11 << 8 | 1 << 12); t.e(0xb6 | 11 << 8 | 9 << 12)
t.e(0x12 | 2 << 8); t.inv(0x71, NC, 2, 0, 8, 11); t.mr(0)
t.e(0x22 | 1 << 8, TSB); t.inv(0x70, SBI, 1); t.cs(2, LRGB); t.inv(0x6e, SBS, 1, 2); t.inv(0x6e, SBI_, 1, 0)
t.inv(0x6e, SBT, 1); t.mr(1, 2); t.inv(0x71, LG, 1)
t.label('end')
p.IN[RG] = {158: t}
CHANGED = {APPLY, HP, RG}
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
SI = {v: i for i, v in enumerate(hctx['strings'])}
for i, oo in hctx['codes'].items():
    n_ = s.unpack_from('<I', helper, oo + 12)[0]; ww = list(s.unpack_from('<%dH' % n_, helper, oo + 16))
    items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i in CHANGED: continue
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)                                   # every method: old code, remapped (gpu235: + the 4 edits)
print('PASS classes5: only acquire.apply / hp278 / rg changed (+ marker); branches on instructions')


LIBNAME = 'lib/arm64-v8a/libx96hl382.so'
LIB = (D / 'libx96hl382.so').read_bytes()
assert LIB[:4] == b'\x7fELF'
exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename == 'classes5.dex': header(dst, i); dst.writestr(i, helper)
        else: copyraw(dst, src, i, entry)
    li = zipfile.ZipInfo(LIBNAME, date_time=(1980, 1, 1, 0, 0, 0)); li.compress_type = 0; li.external_attr = 0o100644 << 16
    header(dst, li); dst.writestr(li, LIB)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() + [LIBNAME] == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == (helper if i.filename == 'classes5.dex' else LIB if i.filename == LIBNAME else src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
