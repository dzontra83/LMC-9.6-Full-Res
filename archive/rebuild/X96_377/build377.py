#!/usr/bin/env python3
"""X96_377. Exact parent: X96_375 (376 withdrawn). Only classes5 changes (X96V.pv + the startup marker text).
LOGGING ONLY - nothing in the picture changes.

Owner 2026-12-15: patcher changes on DCG main (Sabre Sharp Tuning x0.8, Sabre Luma L3/L4 back to stock) and our 376
barely change the photo. Do the patcher values reach the library that runs (J0qZ96x)?
Each 12 MP DCG still request (X96V.pv before pc 1232, after the 350 block; at most once per 2 s) reads the RUNNING
libgcastartup.so (base from /proc/self/maps, sun.misc.Unsafe.getInt through reflection) and logs, as hex int bits:
  Sabre sharpening table L1-L18 (0xbc680c + 12 k), Sabre Luma Denoise Low / Med / High L1-L5,
  Sharp L1 GID14 Very Low .. Very High, Sabre Sharp 2 and Sabre Contrast Sharp (instructions).
Line: 'X96_377 LIBDUMP cam N base=... SL1=40200000 ...'. pv's own try (catch-all -> return) covers it: a failure only
drops the X96_335 line of that request. Off: x96_libdump377_off.txt.

Usage: python3 build377.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_377_UNSIGNED.apk
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '0765402871c3ba383bff5d2e838a1998fc47525aa42e043141b0191c664e06f2', 'parent is not exact X96_375'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '2b8bf25464b2ed0b90077085b20964392f219e88d37b71f26b42192c1903994c'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_375' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_377 DCG lib value log (off: x96_libdump377_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG

OFF = 'x96_libdump377_off.txt'; KEY = 'X96LD377'
ADDRS = [('SL1', 12347404), ('SL2', 12347416), ('SL3', 12347428), ('SL4', 12347440), ('SL5', 12347452), ('SL6', 12347464), ('SL7', 12347476), ('SL8', 12347488), ('SL9', 12347500), ('SL10', 12347512), ('SL11', 12347524), ('SL12', 12347536), ('SL13', 12347548), ('SL14', 12347560), ('SL15', 12347572), ('SL16', 12347584), ('SL17', 12347596), ('SL18', 12347608), ('LumLoL1', 12737589), ('LumLoL2', 12737606), ('LumLoL3', 12737623), ('LumLoL4', 12737640), ('LumLoL5', 12737657), ('LumMedL1', 12737678), ('LumMedL2', 12737695), ('LumMedL3', 12737712), ('LumMedL4', 12737729), ('LumMedL5', 12737746), ('LumHiL1', 12737767), ('LumHiL2', 12737784), ('LumHiL3', 12737801), ('LumHiL4', 12737818), ('LumHiL5', 12737835), ('ShVL', 17466133), ('ShL', 17466208), ('ShM', 17466283), ('ShH', 17466358), ('ShVH', 17466433), ('SabreSharp2', 53374116), ('SabreContrast', 59254176)]
NAMES = [' %s=' % n for n, _ in ADDRS]
FIXED = ['/proc/self/maps', 'libgcastartup.so', ' 00000000 ', '-', 'sun.misc.Unsafe', 'theUnsafe', 'getInt', 'X96_377 LIBDUMP cam ', ' base=']
NEW = [NEWMSG, OFF, KEY] + [x for x in NAMES + ['getInt', 'X96_377 LIBDUMP cam ', ' base='] if x not in d.strings]
NEW = list(dict.fromkeys(NEW))
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
def T(t): r = d.types.index(t); return r
PV, FLAG, LG = M('LX96V;', 'pv'), M('Lacquire;', 'flag154'), M('Lacquire;', 'lg')
GETP = M('Ljava/lang/System;', 'getProperties'); CTM = M('Ljava/lang/System;', 'currentTimeMillis')
MGET = M('Ljava/util/Map;', 'get'); MPUT = M('Ljava/util/Map;', 'put')
LVAL, LOF = M('Ljava/lang/Long;', 'longValue'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
LHEX, PARSEL = M('Ljava/lang/Long;', 'toHexString'), M('Ljava/lang/Long;', 'parseLong', '(Ljava/lang/String;I)J')
FRI = M('Ljava/io/FileReader;', '<init>', '(Ljava/lang/String;)V'); BRI = M('Ljava/io/BufferedReader;', '<init>', '(Ljava/io/Reader;)V')
RL, BRC = M('Ljava/io/BufferedReader;', 'readLine'), M('Ljava/io/BufferedReader;', 'close')
CONT = M('Ljava/lang/String;', 'contains'); IDX = M('Ljava/lang/String;', 'indexOf', '(Ljava/lang/String;)I')
SUB = M('Ljava/lang/String;', 'substring', '(II)Ljava/lang/String;')
FORN = M('Ljava/lang/Class;', 'forName', '(Ljava/lang/String;)Ljava/lang/Class;')
GDF, GDM = M('Ljava/lang/Class;', 'getDeclaredField'), M('Ljava/lang/Class;', 'getDeclaredMethod')
FSA, FGET = M('Ljava/lang/reflect/Field;', 'setAccessible'), M('Ljava/lang/reflect/Field;', 'get')
MSA = M('Ljava/lang/reflect/Method;', 'setAccessible'); MINV = M('Ljava/lang/reflect/Method;', 'invoke')
IVAL, IHEX = M('Ljava/lang/Integer;', 'intValue'), M('Ljava/lang/Integer;', 'toHexString')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;'); SBT = M('Ljava/lang/StringBuilder;', 'toString', '()Ljava/lang/String;')
TLONG, TINT, TSB = T('Ljava/lang/Long;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;')
TFR, TBR, TCA, TOA = T('Ljava/io/FileReader;'), T('Ljava/io/BufferedReader;'), T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;')
FLT = [i for i, f in enumerate(oldfields) if d.types[f[0]] == 'Ljava/lang/Long;' and f[2] == 'TYPE']; assert len(FLT) == 1; FLT = FLT[0]
o = ops(PV)
assert o[1232] == [0x1071, LG, 0x0000] and o[1235][0] & 255 == 0x71 and o[1388] == [0x000e]
t = p.A()
t.cs(1, OFF); t.inv(0x71, FLAG, 1); t.mr(1); t.ifz(1, 'end', 0x39)
t.inv(0x71, GETP); t.mr(1, 2); t.cs(2, KEY); t.inv(0x72, MGET, 1, 2); t.mr(3, 2)
t.inv(0x71, CTM); t.mr(9, 1)
t.ifz(3, 'go'); t.iof(4, 3, TLONG); t.ifz(4, 'go'); t.cast(3, TLONG)
t.inv(0x6e, LVAL, 3); t.mr(4, 1); t.e(0x9c | 4 << 8, 9 | 4 << 8)
t.e(0x16 | 11 << 8, 2000); t.e(0x31 | 3 << 8, 4 | 11 << 8); t.ifz(3, 'end', 0x3a)
t.label('go'); t.inv(0x71, LOF, 9, 10); t.mr(3, 2); t.inv(0x72, MPUT, 1, 2, 3)
t.e(0x22 | 7 << 8, TFR); t.cs(2, '/proc/self/maps'); t.inv(0x70, FRI, 7, 2)
t.e(0x22 | 12 << 8, TBR); t.inv(0x70, BRI, 12, 7)
t.e(0x16 | 9 << 8, 0)
t.label('rl'); t.inv(0x6e, RL, 12); t.mr(7, 2); t.ifz(7, 'rdone')
t.cs(2, 'libgcastartup.so'); t.inv(0x6e, CONT, 7, 2); t.mr(3); t.ifz(3, 'rl')
t.cs(2, ' 00000000 '); t.inv(0x6e, CONT, 7, 2); t.mr(3); t.ifz(3, 'rl')
t.cs(2, '-'); t.inv(0x6e, IDX, 7, 2); t.mr(3); t.c(2, 0); t.inv(0x6e, SUB, 7, 2, 3); t.mr(7, 2)
t.c(2, 16); t.inv(0x71, PARSEL, 7, 2); t.mr(9, 1)
t.label('rdone'); t.inv(0x6e, BRC, 12)
t.e(0x16 | 2 << 8, 0); t.e(0x31 | 4 << 8, 9 | 2 << 8); t.ifz(4, 'end')
t.cs(2, 'sun.misc.Unsafe'); t.inv(0x71, FORN, 2); t.mr(7, 2)
t.cs(2, 'theUnsafe'); t.inv(0x6e, GDF, 7, 2); t.mr(11, 2)
t.c(2, 1); t.inv(0x6e, FSA, 11, 2); t.c(2, 0); t.inv(0x6e, FGET, 11, 2); t.mr(11, 2)
t.c(2, 1); t.e(0x23 | 3 << 8 | 2 << 12, TCA); t.e(0x62 | 4 << 8, FLT); t.c(2, 0); t.e(0x4d | 4 << 8, 3 | 2 << 8)
t.cs(2, 'getInt'); t.inv(0x6e, GDM, 7, 2, 3); t.mr(7, 2); t.c(2, 1); t.inv(0x6e, MSA, 7, 2)
t.e(0x22 | 12 << 8, TSB); t.inv(0x70, SBI, 12)
t.cs(2, 'X96_377 LIBDUMP cam '); t.inv(0x6e, SBS, 12, 2); t.inv(0x6e, SBO, 12, 8)
t.cs(2, ' base='); t.inv(0x6e, SBS, 12, 2); t.inv(0x71, LHEX, 9, 10); t.mr(2, 2); t.inv(0x6e, SBS, 12, 2)
for (nm, off), lab in zip(ADDRS, NAMES):
    t.cs(2, lab); t.inv(0x6e, SBS, 12, 2)
    t.c(2, off); t.e(0x81 | 4 << 8 | 2 << 12); t.e(0xbb | 4 << 8 | 9 << 12)          # v4:v5 = base + off
    t.inv(0x71, LOF, 4, 5); t.mr(4, 2)
    t.c(2, 1); t.e(0x23 | 5 << 8 | 2 << 12, TOA); t.c(2, 0); t.e(0x4d | 4 << 8, 5 | 2 << 8)
    t.inv(0x6e, MINV, 7, 11, 5); t.mr(4, 2); t.cast(4, TINT); t.inv(0x6e, IVAL, 4); t.mr(4)
    t.inv(0x71, IHEX, 4); t.mr(4, 2); t.inv(0x6e, SBS, 12, 4)
t.inv(0x6e, SBT, 12); t.mr(2, 2); t.inv(0x71, LG, 2)
t.label('end')
p.IN[PV] = {1232: t}
CHANGED = {PV}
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
print('PASS classes5: only X96V.pv changed (+ marker); branches on instructions')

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
