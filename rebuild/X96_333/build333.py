#!/usr/bin/env python3
"""X96_333: opt-in lamp plateau fix on GCam's final RGB in 12 MP (Download/x96_lamp333_on.txt). Exact parent: X96_332.
Problem (owner 2026-12-12): clipped wall-lamp spots come out as one flat patch below white with a lavender cast
(HDR+e: 86k px at 216/204/221), DCG and normal 12 MP alike; the RAW is clipped there, GCam's tone map does the rest.
1. lib/arm64-v8a/libx96cfa187.so, patched in place like X96_311: wrap333 + x333_run (native/c333.c) appended after the
   311 region at VA 0x277d0 (file 0x237d0; must end before VA 0x28000); .dynsym Java_X96Cfa187_c -> wrap333.
   flags bit 24 runs x333_run (find the clipped plateau as a cliff in the luma histogram of near-neutral / lavender pixels,
   then neutralise and lift it and a 56-level ramp below it to white); other flags go unchanged to the old 212 code
   (old_c = 0x100e4), so 50 MP NIGHT_RGB is untouched.
2. classes5: acquire.crg212 gets a 12 MP branch at its start: switch on + rear camera (3/4/5/9) + >= 3 channels ->
   X96Cfa187.c(image, strength 0, flags 1 << 24), log `X96_333 LAMP_RGB changed=<px> ms=<ms>`, return 0.
   50 MP and the switch-off path run the old code unchanged.
Host evidence: native/test333.c (same source, X333_HOST) bit-exact with ref333.py on 59 owner JPEGs.

Usage: python3 build333.py XENIUS_X96_332_UNSIGNED.apk XENIUS_X96_333_UNSIGNED.apk   (clang, ld.lld, llvm-objcopy, readelf)
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '34b8a73a515ef4497d215855dbf8fa1f051f8ab660f22bf6efaf4cbde04f15b4', 'parent is not exact X96_332'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '5017ac8084f8ce7bfcaab525556bf056c6da325249dad7fe967d7e52dfe314c0'

# ---------- 1. native ----------
import subprocess
LIBN = 'lib/arm64-v8a/libx96cfa187.so'
LIBOLD = z.read(LIBN)
assert hashlib.sha256(LIBOLD).hexdigest() == '356a1fc9a503cfb6149cb82984648af824c095ceb644acfc8c0aab89c9bf503f', 'library is not the 311 / 329 one'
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
assert set(LIBOLD[CUT:CUT + LIMIT]) == {0}
lib[CUT:CUT + len(code)] = code
ph = s.unpack_from('<Q', lib, 32)[0]; sh = s.unpack_from('<Q', lib, 40)[0]
seen = 0
for k in range(s.unpack_from('<H', lib, 56)[0]):
    q = ph + k * 56
    t_, fl, off, v, pa, fs, ms, al = s.unpack_from('<IIQQQQQQ', lib, q)
    if t_ == 1 and fl == 5 and off == 0x8838:
        assert off + fs == CUT and v + ms == VA
        s.pack_into('<QQ', lib, q + 32, fs + len(code), ms + len(code)); seen += 1
assert seen == 1
q = sh + 18 * 64
assert s.unpack_from('<QQQ', lib, q + 16) == (0x25cf0, 0x21cf0, 0x1ae0)
s.pack_into('<Q', lib, q + 32, 0x1ae0 + len(code))
SYM = 0x28ea0 + 8 * 24
dynstr = 0x290e0
nm = s.unpack_from('<I', lib, SYM)[0]
assert LIBOLD[dynstr + nm:dynstr + nm + 17] == b'Java_X96Cfa187_c\0', LIBOLD[dynstr + nm:dynstr + nm + 20]
assert s.unpack_from('<QQ', lib, SYM + 8) == (0x100e4, 44)
assert s.unpack_from('<H', lib, SYM + 6)[0] == 8
s.pack_into('<H', lib, SYM + 6, 18)          # st_shndx -> the .text that holds the code
s.pack_into('<QQ', lib, SYM + 8, VA, WSIZE)
diff = [i for i in range(len(lib)) if lib[i] != LIBOLD[i] and not (CUT <= i < CUT + len(code))]
allowed = set(range(ph + 2 * 56 + 32, ph + 2 * 56 + 48)) | set(range(sh + 18 * 64 + 32, sh + 18 * 64 + 40)) | set(range(SYM + 6, SYM + 24))
assert set(diff) <= allowed, [hex(x) for x in diff if x not in allowed]
LIBNEW = bytes(lib)
(N / 'libx96cfa187_333.so').write_bytes(LIBNEW)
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
OLD332 = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); NO WARMUP'
OLDMSG = OLD332
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); NO WARMUP')
SW = 'x96_lamp333_on.txt'
NEWS = [NEWMSG, SW, 'X96ID', '3', '4', '5', '9', 'X96_333 LAMP_RGB changed=', ' ms=']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
o = ops_of(CRG)
assert o[0] == [0x0071, ON, 0x0000] and o[3] == [0x090a] and o[4][0] == 0x0938          # on(); move-result v9; if-eqz v9 -> 452
assert o[337] == [0x0977, CFA, 0x0000] and o[333] == [0x0071, NANO, 0x0000]               # the 212 native call
r = A()
r.inv(0x71, ON); r.mr(9); r.ifz(9, 'end', 0x39)                       # 50 MP: old path
r.cs(9, SW); r.inv(0x71, FLAG, 9); r.mr(9); r.ifz(9, 'end')
r.inv(0x71, GETP); r.mr(10, 2); r.cs(11, 'X96ID'); r.inv(0x72, MGET, 10, 11); r.mr(11, 2); r.ifz(11, 'end')
for k in ['3', '4', '5', '9']:
    r.cs(12, k); r.inv(0x6e, EQ, 12, 11); r.mr(12); r.ifz(12, 'rear', 0x39)
r.go('end')
r.label('rear'); r.e(0x0902, 21); r.c(12, 3); r.if2(0x34, 9, 12, 'end')   # move/from16 v9, v21 (channels) ; < 3 -> old path
r.e(0x0005, 14); r.e(0x0202, 16); r.e(0x0302, 17); r.e(0x0402, 18); r.e(0x0502, 19); r.e(0x0602, 20)
r.c(7, 0); r.c(8, 1 << 24)
r.inv(0x71, NANO); r.mr(10, 1)
r.e(0x0977, CFA, 0x0000); r.mr(9)
r.inv(0x71, NANO); r.mr(0, 1); r.e(0xa0bc); r.e(0x0217, 1000000 & 65535, 1000000 >> 16); r.e(0x20be); r.e(0x0284)   # (t1 - t0) / 1e6 -> v2
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(1, 'X96_333 LAMP_RGB changed='); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBII, 0, 9)
r.cs(1, ' ms='); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBII, 0, 2)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.c(13, 0); r.e(0x0d0f)                                               # return 0
r.label('end')
p.IN = {CRG: {0: r}}

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (CRG,) + tuple(mi for mi, _ in users if mi != CRG)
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
print('PASS classes5: methods equal; only acquire.crg212 (+ marker string user) changed (333); branches land on instructions')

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
