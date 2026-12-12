#!/usr/bin/env python3
"""X96_334: X96_333 with the lamp plateau detector widened. Exact parent: X96_333.
Owner 2026-12-12 19:51: 333 fixed main ZSL, main HDR+e and tele HDR+e (spots 254/254/254, 18-21 ms on the phone) but
logged changed=0 on tele ZSL: a small clipped core (0.5 %) on a big halo failed the bump test (band >= 2.5x the 10 levels
below). 334 accepts either the bump or a spike: mean of the 4 top levels >= 1.5x the mean of the 8 levels below them
(tele ZSL 1.90, storage-room wall 1.28 = still untouched). Only the native region (same place, same entry) and the startup
marker change; the crg212 hook and the switch (Download/x96_lamp333_on.txt) are the 333 ones.

Usage: python3 build334.py XENIUS_X96_333_UNSIGNED.apk XENIUS_X96_334_UNSIGNED.apk   (clang, ld.lld, llvm-objcopy, readelf)
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '82381f3e2749a618c8fd103377f400f4326f33d455d7444cb5edf5dcda1befd7', 'parent is not exact X96_333'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '87c517ddb1e902473a5422351c84c569b6968bf4dd1e8d7b8b24bc3160307e40'

# ---------- 1. native ----------
import subprocess
LIBN = 'lib/arm64-v8a/libx96cfa187.so'
LIBOLD = z.read(LIBN)
assert hashlib.sha256(LIBOLD).hexdigest() == 'cd234ac44cf199ab24ff2536d48f2c2d098954b134fec7de3fcf8e9d8df8e5f3', 'library is not the 333 one'
OLD333 = 1276
CUT, VA, LIMIT = 0x237d0, 0x277d0, 0x28000 - 0x277d0
CFLAGS = ['--target=aarch64-linux-android29', '-Os', '-fno-unroll-loops', '-fPIC', '-ffreestanding', '-fno-builtin',
          '-fno-stack-protector', '-nostdlib', '-fno-vectorize', '-fno-slp-vectorize']
N = D / 'native'
o, elf, binf = N / 'c333.o', N / 'c333.elf', N / 'c333.bin'
subprocess.run(['clang', *CFLAGS, '-c', str(N / 'c333.c'), '-o', str(o)], check=True)
subprocess.run(['ld.lld', '-T', str(N / 'c333.ld'), '--no-undefined', '-e', 'wrap333', '-o', str(elf), str(o)], check=True)
subprocess.run(['llvm-objcopy', '-O', 'binary', '--only-section=.text', str(elf), str(binf)], check=True)
code = binf.read_bytes()
assert 0 < len(code) <= LIMIT, (len(code), LIMIT)
sym = subprocess.check_output(['readelf', '-sW', str(elf)], text=True)
ent = [l.split() for l in sym.splitlines() if l.endswith(' wrap333')][0]
assert int(ent[1], 16) == VA, 'wrap333 must be first'
WSIZE = int(ent[2])
assert 'There are no relocations' in subprocess.check_output(['readelf', '-r', str(elf)], text=True)
assert not [l for l in sym.splitlines() if ' UND ' in l and l.split()[-1] != 'UND'], 'undefined symbols'
dis = subprocess.check_output(['llvm-objdump', '-d', '--no-show-raw-insn', str(elf)], text=True)
calls = [l for l in dis.splitlines() if '\tbl\t' in l or '\tb\t' in l and '<old_c>' in l or 'blr' in l or 'br\t' in l]
assert all('<old_c>' in l or '<x333_run>' in l or '<wrap333' in l for l in calls if '\tbl\t' in l or '\tb\t' in l), calls
assert not [l for l in calls if 'blr' in l or '\tbr\t' in l], calls
lib = bytearray(LIBOLD)
assert set(LIBOLD[CUT + OLD333:CUT + LIMIT]) == {0}
lib[CUT:CUT + LIMIT] = code + b'\0' * (LIMIT - len(code))
ph = s.unpack_from('<Q', lib, 32)[0]; sh = s.unpack_from('<Q', lib, 40)[0]
seen = 0
for k in range(s.unpack_from('<H', lib, 56)[0]):
    q = ph + k * 56
    t_, fl, off, v, pa, fs, ms, al = s.unpack_from('<IIQQQQQQ', lib, q)
    if t_ == 1 and fl == 5 and off == 0x8838:
        assert off + fs == CUT + OLD333 and v + ms == VA + OLD333
        s.pack_into('<QQ', lib, q + 32, fs - OLD333 + len(code), ms - OLD333 + len(code)); seen += 1
assert seen == 1
q = sh + 18 * 64
assert s.unpack_from('<QQQ', lib, q + 16) == (0x25cf0, 0x21cf0, 0x1ae0 + OLD333)
s.pack_into('<Q', lib, q + 32, 0x1ae0 + len(code))
SYM = 0x28ea0 + 8 * 24
dynstr = 0x290e0
nm = s.unpack_from('<I', lib, SYM)[0]
assert LIBOLD[dynstr + nm:dynstr + nm + 17] == b'Java_X96Cfa187_c\0', LIBOLD[dynstr + nm:dynstr + nm + 20]
assert s.unpack_from('<QQ', lib, SYM + 8) == (VA, OLD333) and s.unpack_from('<H', lib, SYM + 6)[0] == 18
s.pack_into('<QQ', lib, SYM + 8, VA, WSIZE)
diff = [i for i in range(len(lib)) if lib[i] != LIBOLD[i] and not (CUT <= i < CUT + LIMIT)]
allowed = set(range(ph + 2 * 56 + 32, ph + 2 * 56 + 48)) | set(range(sh + 18 * 64 + 32, sh + 18 * 64 + 40)) | set(range(SYM + 6, SYM + 24))
assert set(diff) <= allowed, [hex(x) for x in diff if x not in allowed]
LIBNEW = bytes(lib)
(N / 'libx96cfa187_334.so').write_bytes(LIBNEW)
print('native: code', len(code), 'bytes of', LIMIT, '; wrap333 size', WSIZE)

A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
CRG = M('Lacquire;', 'crg212'); LG, FLAG, ON = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'on')
MGET, GETP, EQ = M('Ljava/util/Map;', 'get'), M('Ljava/lang/System;', 'getProperties'), M('Ljava/lang/Object;', 'equals')
NANO, CFA = M('Ljava/lang/System;', 'nanoTime'), M('LX96Cfa187;', 'c')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString'); TSB = T('Ljava/lang/StringBuilder;')
OLD333 = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); NO WARMUP'
OLDMSG = OLD333
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_334 lamp detector: bump or spike; NO WARMUP')
SW = 'x96_lamp333_on.txt'
NEWS = [NEWMSG]
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
p.IN = {}


users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = tuple(mi for mi, _ in users)
mo = d.u4(52); maps = [s.unpack_from('<HHII', d.b, mo + 4 + i * 12) for i in range(d.u4(mo))]
assert next(x[2] for x in maps if x[0] == 0x1001) == 198
helper = bytes(p.build())
NEWF = {'classes5.dex': helper, LIBN: LIBNEW}
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

# Validate: same methods, only bracket149 code changed, branch targets on instruction starts.
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    r, ni, no, nt, dbg, n = s.unpack_from('<HHHHII', helper, o)
    ww = list(s.unpack_from('<%dH' % n, helper, o + 16)); items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:                                       # ART: invoke argument count must fit outs
        op = x[0] & 255
        if 0x6e <= op <= 0x72: assert (x[0] >> 12) <= no, ('outs', hex(i), j, x[0] >> 12, no)
        elif 0x74 <= op <= 0x78: assert (x[0] >> 8) <= no, ('outs/range', hex(i), j)
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i not in CHANGED:
        oo = d.codes[i]; on = d.u4(oo + 12)
        old = list(s.unpack_from('<%dH' % on, d.b, oo + 16))
        # string indices shift (two new strings); compare after mapping old string ids
        mapped = []
        for j, x in d.ins(old):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only the marker string user changed (334); branches land on instructions')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0])
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEWF: header(dst, i); dst.writestr(i, NEWF[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEWF.get(i.filename, None) or (i.filename not in NEWF and dst.read(i.filename) == src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('lib SHA256', hashlib.sha256(LIBNEW).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
