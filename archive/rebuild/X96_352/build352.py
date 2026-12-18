#!/usr/bin/env python3
"""X96_352 (fix of X96_351: SIGILL). Exact parent: X96_349. Only classes5 changes (X96V.pv + marker). Default on, no txt.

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


351: X96_350's check never matched on the phone (log eede406a: `X96_350 SABRE_BRIGHT not written, unexpected code:
… found:C0305FD630102F1E`). readRegion(addr, 4) returns the 4 bytes BEFORE and the 4 bytes AT the address
(`ret` = C0305FD6, then the patched word). The patched word is `fmov s16,#imm` (30 10 2E 1E = 1.0, 30 10 2F 1E = 1.5),
not s3. Fixes in pv: check found[8..9] == "30" (was found[0..1] == "03") and found[14..15] == "1E" (unchanged offset
relative: +6 after the first), and write byte 0 = 0x30. Everything else as 350.

352: 351 crashed (SIGILL ILL_ILLOPC at libgcastartup file offset 0x3883958, the patched address). The instruction there
is `fmov s3,#1.0` = bytes 03 10 2E 1E (objdump of the APK's libgcastartup). LMC's readRegion prints each byte with %X
padded on the right, so 0x03 shows as "30" and 0xC0 as "C0" — 351's check (rendered "30" at found[8..9], "1E" at
found[14..15]) is right, but it wrote byte 0 = 0x30 (illegal). 352 writes byte 0 = 0x03.

Usage: python3 build352.py XENIUS_X96_351_UNSIGNED.apk XENIUS_X96_352_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'db649a1bf5f289684b58cbb1049b51f069b705261d17fa2a037b89d43120ce32', 'parent is not exact X96_351'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '8c7375ccabab78ee88cf7f85686d6d22d0d2cf511aa9d03de8656c466d299ef0'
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
assert len(OLDMSG) == 1 and 'X96_351' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_352 Sabre brightness byte 0 = 03 (351 SIGILL fix); NO WARMUP')
p.strings = sorted(set(d.strings + [NEWMSG])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
S = d.strings.index
o = dict(d.ins(code_of(PV)))
assert o[1069] == [0x09d8, 0x0e09] and o[1077] == [0x031a, S('30')] and o[1093] == [0x031a, S('1E')]
assert o[1125][0] & 0xff == 0x23 and o[1127] == [0x0513, 0x30] and o[1129] == [0x0912] and o[1130] == [0x054f, 0x0903]
p.REPL = {PV: {1127: [0x3512]}}                   # const/4 v5, 3  -> byte 0 = 0x03 (fmov s3)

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
print('PASS classes5: only pv (+ marker user) changed (352 fix)')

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
