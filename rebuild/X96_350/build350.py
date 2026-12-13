#!/usr/bin/env python3
"""X96_350. Exact parent: X96_349. Only classes5 changes (X96V.pv + marker). Default on, no txt.

Owner 2026-12-13 11:20 / 11:42: Sabre Brightness only for DCG, only in low light: main up to 1.25, tele (and TC) up
to 1.5. LMC's `lib_SabreBrightness_key` is one instruction in libgcastartup (`fmov s3,#imm`, stock #1.0 = 0x1E2E1003)
written once by RamPatcher; the DCG XML should keep it at 1.0.

At every DCG still request (pv block 2, after the 335 ISO fix, before its log line):
- light = viewfinder result ISO (System property X96VISO, delivered sensor ISO; DCG ×8 included)
- n (1/16 steps over 1.0) = 0 up to ISO 1600, then max · (ISO − 1600) / 1600, full from ISO 3200;
  max = 4 (1.25) on main (X96ID 3), 8 (1.5) on tele 5 / TC 9, 0 elsewhere (UW stays 1.0).
- only when n changed (System property X96SB350 = last n, set before the write so a failure is not retried):
  lib base from /proc/self/maps (as X96_076 dg), address = base + RamPatcher$1.adr_SabreBrightness,
  a blank RamPatcher (Unsafe.allocateInstance, as dg) → readRegion(addr, 4) must show an `fmov s3` (byte 0 = 03,
  byte 3 = 1E), then RamPatcher.setBytes(addr, {03, 10|(n&7)<<5, 2E+(n>>3), 1E}) — LMC's own writer.
- log `X96_350 SABRE_BRIGHT id=<cam> +<n>/16 was <readRegion>` or `... not written, unexpected code: …`.
Not DCG / 50 MP: untouched (LMC sets its XML value again when the lens or XML changes).

Usage: python3 build350.py XENIUS_X96_349_UNSIGNED.apk XENIUS_X96_350_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'b01a5101428fad8948a18256810fe76c446aa74d3c32a319333df3c2e58285d4', 'parent is not exact X96_349'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'e9cf7099c5cc5550a5d47914ab9e0061e6454b401ffbcdd70f0644729f65f1ec'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
PV, LG = M('LX96V;', 'pv'), M('Lacquire;', 'lg')
GETP, MGET, MPUT = M('Ljava/lang/System;', 'getProperties'), M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put')
EQ = M('Ljava/lang/Object;', 'equals')
IVO, IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
LVO = M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;'); PLONG = M('Ljava/lang/Long;', 'parseLong', '(Ljava/lang/String;I)J')
FRI = M('Ljava/io/FileReader;', '<init>', '(Ljava/lang/String;)V'); BRI = M('Ljava/io/BufferedReader;', '<init>', '(Ljava/io/Reader;)V')
RL, BRC = M('Ljava/io/BufferedReader;', 'readLine'), M('Ljava/io/BufferedReader;', 'close')
CONT, IDX, SUB = M('Ljava/lang/String;', 'contains'), M('Ljava/lang/String;', 'indexOf', '(Ljava/lang/String;)I'), M('Ljava/lang/String;', 'substring', '(II)Ljava/lang/String;')
FORN = M('Ljava/lang/Class;', 'forName', '(Ljava/lang/String;)Ljava/lang/Class;')
GDF, GM, GDM = M('Ljava/lang/Class;', 'getDeclaredField'), M('Ljava/lang/Class;', 'getMethod'), M('Ljava/lang/Class;', 'getDeclaredMethod')
FSA, FGET, FGI = M('Ljava/lang/reflect/Field;', 'setAccessible'), M('Ljava/lang/reflect/Field;', 'get'), M('Ljava/lang/reflect/Field;', 'getInt')
MSA, MINV = M('Ljava/lang/reflect/Method;', 'setAccessible'), M('Ljava/lang/reflect/Method;', 'invoke')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
TINT, TSTR, TFR, TBR, TSB = T('Ljava/lang/Integer;'), T('Ljava/lang/String;'), T('Ljava/io/FileReader;'), T('Ljava/io/BufferedReader;'), T('Ljava/lang/StringBuilder;')
TCLS, TCA, TOA, TBA = T('Ljava/lang/Class;'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;'), T('[B')
LTYPE, ITYPE = F('Ljava/lang/Long;', 'TYPE'), F('Ljava/lang/Integer;', 'TYPE')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_348' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_350 DCG low-light Sabre brightness main 1.25 / tele 1.5; NO WARMUP')
NEWS = [NEWMSG, 'X96VISO', 'X96SB350', '/proc/self/maps', 'libgcastartup.so', ' 00000000 ', '-', 'sun.misc.Unsafe', 'theUnsafe',
        'allocateInstance', 'com.RamPatcher', 'com.RamPatcher$1', 'adr_SabreBrightness', 'readRegion', 'found:', '03', '1E',
        'setBytes', 'X96_350 SABRE_BRIGHT id=', ' +', '/16 was ', 'X96_350 SABRE_BRIGHT not written, unexpected code: ', '3', '5', '9']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
o = dict(d.ins(code_of(PV)))
assert o[744] == [0x011a, S('X96_335 HDRE_ISO id=')] and o[784][1] == SBT and o[787] == [0x000c] and o[788] == [0x1071, LG, 0]
assert o[791][1] == M('LX96V;', 'rr')

a = p.A()          # at 788: keep v0 (log string), v8 = X96ID, v13-v15 params. Free: v1-v7, v9-v12.
def lit(op, A_, B_, C_): a.e(op | A_ << 8, B_ | (C_ & 255) << 8)        # 22b
a.inv(0x71, GETP); a.mr(1, 2)
a.cs(5, 'X96VISO'); a.inv(0x72, MGET, 1, 5); a.mr(2, 2); a.iof(5, 2, TINT); a.ifz(5, 'x')
a.cast(2, TINT); a.inv(0x6e, IVAL, 2); a.mr(2)                           # v2 = viewfinder ISO
a.c(3, 4); a.cs(5, '3'); a.inv(0x6e, EQ, 5, 8); a.mr(5); a.ifz(5, 'mx', 0x39)
a.c(3, 8); a.cs(5, '5'); a.inv(0x6e, EQ, 5, 8); a.mr(5); a.ifz(5, 'mx', 0x39)
a.cs(5, '9'); a.inv(0x6e, EQ, 5, 8); a.mr(5); a.ifz(5, 'mx', 0x39)
a.c(3, 0)
a.label('mx')                                                            # v3 = max n
a.c(4, 0); a.c(5, 1600); a.if2(0x37, 2, 5, 'nd')                         # iso <= 1600 -> 0
a.e(0xd0 | 4 << 8 | 2 << 12, (-1600) & 0xffff); a.e(0xb2 | 4 << 8 | 3 << 12); a.e(0xd3 | 4 << 8 | 4 << 12, 1600)
a.if2(0x37, 4, 3, 'nd'); a.e(0x01 | 4 << 8 | 3 << 12)
a.label('nd')                                                            # v4 = n
a.cs(5, 'X96SB350'); a.inv(0x72, MGET, 1, 5); a.mr(7, 2); a.iof(12, 7, TINT); a.ifz(12, 'do')
a.cast(7, TINT); a.inv(0x6e, IVAL, 7); a.mr(7); a.if2(0x32, 7, 4, 'x')
a.label('do')
a.inv(0x71, IVO, 4); a.mr(7, 2); a.inv(0x72, MPUT, 1, 5, 7)
# lib base -> (v9, v10)
a.e(0x22 | 7 << 8, TFR); a.cs(5, '/proc/self/maps'); a.inv(0x70, FRI, 7, 5)
a.e(0x22 | 12 << 8, TBR); a.inv(0x70, BRI, 12, 7); a.e(0x16 | 9 << 8, 0)
a.label('rl'); a.inv(0x6e, RL, 12); a.mr(7, 2); a.ifz(7, 'cl')
a.cs(5, 'libgcastartup.so'); a.inv(0x6e, CONT, 7, 5); a.mr(11); a.ifz(11, 'rl')
a.cs(5, ' 00000000 '); a.inv(0x6e, CONT, 7, 5); a.mr(11); a.ifz(11, 'rl')
a.cs(5, '-'); a.inv(0x6e, IDX, 7, 5); a.mr(11); a.c(5, 0); a.inv(0x6e, SUB, 7, 5, 11); a.mr(7, 2)
a.c(5, 16); a.inv(0x71, PLONG, 7, 5); a.mr(9, 1)
a.label('cl'); a.inv(0x6e, BRC, 12)
a.e(0x16 | 11 << 8, 0); a.e(0x31 | 5 << 8, 9 | 11 << 8); a.ifz(5, 'x')  # base == 0 -> stop
# blank RamPatcher via Unsafe.allocateInstance -> v11; its class -> v12
a.cs(5, 'sun.misc.Unsafe'); a.inv(0x71, FORN, 5); a.mr(7, 2)
a.cs(5, 'theUnsafe'); a.inv(0x6e, GDF, 7, 5); a.mr(11, 2); a.c(12, 1); a.inv(0x6e, FSA, 11, 12)
a.c(12, 0); a.inv(0x6e, FGET, 11, 12); a.mr(11, 2)
a.c(5, 1); a.e(0x23 | 12 << 8 | 5 << 12, TCA); a.e(0x1c | 5 << 8, TCLS); a.c(3, 0); a.e(0x4d | 5 << 8, 12 | 3 << 8)
a.cs(5, 'allocateInstance'); a.inv(0x6e, GM, 7, 5, 12); a.mr(7, 2)
a.cs(5, 'com.RamPatcher'); a.inv(0x71, FORN, 5); a.mr(12, 2)
a.c(3, 1); a.e(0x23 | 5 << 8 | 3 << 12, TOA); a.c(3, 0); a.e(0x4d | 12 << 8, 5 | 3 << 8)
a.inv(0x6e, MINV, 7, 11, 5); a.mr(11, 2)
# address = base + adr_SabreBrightness -> boxed v2
a.cs(5, 'com.RamPatcher$1'); a.inv(0x71, FORN, 5); a.mr(7, 2)
a.cs(5, 'adr_SabreBrightness'); a.inv(0x6e, GDF, 7, 5); a.mr(7, 2); a.c(5, 1); a.inv(0x6e, FSA, 7, 5)
a.c(5, 0); a.inv(0x6e, FGI, 7, 5); a.mr(5)
a.e(0x81 | 2 << 8 | 5 << 12); a.e(0xbb | 9 << 8 | 2 << 12)               # v9:v10 += (long) adr
a.inv(0x71, LVO, 9, 10); a.mr(2, 2)
# readRegion(addr, 4) -> v7 (String)
a.c(5, 2); a.e(0x23 | 3 << 8 | 5 << 12, TCA); a.e(0x62 | 5 << 8, LTYPE); a.c(7, 0); a.e(0x4d | 5 << 8, 3 | 7 << 8)
a.e(0x62 | 5 << 8, ITYPE); a.c(7, 1); a.e(0x4d | 5 << 8, 3 | 7 << 8)
a.cs(5, 'readRegion'); a.inv(0x6e, GDM, 12, 5, 3); a.mr(7, 2); a.c(5, 1); a.inv(0x6e, MSA, 7, 5)
a.c(5, 2); a.e(0x23 | 3 << 8 | 5 << 12, TOA); a.c(5, 0); a.e(0x4d | 2 << 8, 3 | 5 << 8)
a.c(5, 4); a.inv(0x71, IVO, 5); a.mr(5, 2); a.c(9, 1); a.e(0x4d | 5 << 8, 3 | 9 << 8)
a.inv(0x6e, MINV, 7, 11, 3); a.mr(7, 2); a.iof(5, 7, TSTR); a.ifz(5, 'x'); a.cast(7, TSTR)
# must be an fmov s3: found:03....1E
a.cs(5, 'found:'); a.inv(0x6e, IDX, 7, 5); a.mr(9); a.ifz(9, 'bad', 0x3a)
lit(0xd8, 9, 9, 6); lit(0xd8, 10, 9, 2); a.inv(0x6e, SUB, 7, 9, 10); a.mr(5, 2)
a.cs(3, '03'); a.inv(0x6e, EQ, 3, 5); a.mr(3); a.ifz(3, 'bad')
lit(0xd8, 9, 9, 6); lit(0xd8, 10, 9, 2); a.inv(0x6e, SUB, 7, 9, 10); a.mr(5, 2)
a.cs(3, '1E'); a.inv(0x6e, EQ, 3, 5); a.mr(3); a.ifz(3, 'bad')
# setBytes(addr, {03, 10|(n&7)<<5, 2E+(n>>3), 1E})
a.c(5, 2); a.e(0x23 | 3 << 8 | 5 << 12, TCA); a.e(0x62 | 5 << 8, LTYPE); a.c(9, 0); a.e(0x4d | 5 << 8, 3 | 9 << 8)
a.e(0x1c | 5 << 8, TBA); a.c(9, 1); a.e(0x4d | 5 << 8, 3 | 9 << 8)
a.cs(5, 'setBytes'); a.inv(0x6e, GDM, 12, 5, 3); a.mr(12, 2); a.c(5, 1); a.inv(0x6e, MSA, 12, 5)
a.c(5, 4); a.e(0x23 | 3 << 8 | 5 << 12, TBA)
a.c(5, 3); a.c(9, 0); a.e(0x4f | 5 << 8, 3 | 9 << 8)
lit(0xdd, 5, 4, 7); lit(0xe0, 5, 5, 5); lit(0xde, 5, 5, 0x10); a.e(0x8d | 5 << 8 | 5 << 12); a.c(9, 1); a.e(0x4f | 5 << 8, 3 | 9 << 8)
lit(0xe1, 5, 4, 3); lit(0xd8, 5, 5, 0x2e); a.e(0x8d | 5 << 8 | 5 << 12); a.c(9, 2); a.e(0x4f | 5 << 8, 3 | 9 << 8)
a.c(5, 0x1e); a.c(9, 3); a.e(0x4f | 5 << 8, 3 | 9 << 8)
a.c(5, 2); a.e(0x23 | 9 << 8 | 5 << 12, TOA); a.c(5, 0); a.e(0x4d | 2 << 8, 9 | 5 << 8); a.c(5, 1); a.e(0x4d | 3 << 8, 9 | 5 << 8)
a.inv(0x6e, MINV, 12, 11, 9)
a.e(0x22 | 3 << 8, TSB); a.inv(0x70, SBI, 3)
a.cs(5, 'X96_350 SABRE_BRIGHT id='); a.inv(0x6e, SBS, 3, 5); a.inv(0x6e, SBO, 3, 8)
a.cs(5, ' +'); a.inv(0x6e, SBS, 3, 5); a.inv(0x6e, SBII, 3, 4); a.cs(5, '/16 was '); a.inv(0x6e, SBS, 3, 5); a.inv(0x6e, SBS, 3, 7)
a.inv(0x6e, SBT, 3); a.mr(3, 2); a.inv(0x71, LG, 3); a.go('x')
a.label('bad')
a.e(0x22 | 3 << 8, TSB); a.inv(0x70, SBI, 3)
a.cs(5, 'X96_350 SABRE_BRIGHT not written, unexpected code: '); a.inv(0x6e, SBS, 3, 5); a.inv(0x6e, SBS, 3, 7)
a.inv(0x6e, SBT, 3); a.mr(3, 2); a.inv(0x71, LG, 3)
a.label('x')
p.IN = {PV: {788: a}}
p.REGS = {}

users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {PV} | users
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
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
    assert ww == mapped, hex(i)
print('PASS classes5: only pv (+ marker user) changed')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename == 'classes5.dex': header(dst, i); dst.writestr(i, helper)
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == (helper if i.filename == 'classes5.dex' else src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
