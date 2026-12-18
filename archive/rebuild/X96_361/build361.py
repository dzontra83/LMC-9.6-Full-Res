#!/usr/bin/env python3
"""X96_361. Exact parent: X96_360. Only classes5 changes.

Owner 2026-12-14 (tele GR1 1/116 s ISO 214 vs RawR 1/30 s ISO 50, same light): opt-in longer ZSL shutter on the tele.
283 / 254 (balET254 / balISO254) trade ISO for shutter time in ZSL at the same ET x ISO, ISO floor 50, shutter max
33.3 ms, main ('3') and UW ('4') only. 361 adds the teles ('5', '9') when Download/x96_teleslow361_on.txt (or the pref)
is set, with a shutter cap of 20 ms (1/50 s) against hand shake at long focal lengths. Off = exactly 360.

Usage: python3 build361.py XENIUS_X96_360_UNSIGNED.apk XENIUS_X96_361_UNSIGNED.apk
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'aa1554a77f346d92f709f3b2bfbc4f5b9c4dc1444d6503dd00bb292c9bac3759', 'parent is not exact X96_360'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'b39234ae943444f9b0ae3c4df24849e47b97a920359a478b48e536489ac7f217'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_360' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_361 tele ZSL longer shutter opt-in (x96_teleslow361_on.txt, max 1/50 s); NO WARMUP')
MK = 'x96_teleslow361_on.txt'
NEW = [NEWMSG, MK]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
A = p.A
FLAG = M('Lacquire;', 'flag154'); EQ = M('Ljava/lang/Object;', 'equals', '(Ljava/lang/Object;)Z')
BET, BISO = M('Lacquire;', 'balET254'), M('Lacquire;', 'balISO254')
for mi in (BET, BISO):
    o = ops(mi)
    assert o[14] == [0x041a, S('X96ID')] and o[20] == [0x051a, S('3')] and o[26] == [0x0539, 10]
    assert o[28] == [0x051a, S('4')] and o[34][0] == 0x0538 and o[36] == [0x041a, S('X96MANUALNS')]
    assert o[61] == [0x0a17, 0xa055, 0x01fc] and o[64] == [0x0431, 0x0a08] and o[52] == [0x0413, 50]
    exit_pc = 34 + o[34][1]
    a = A()                                   # before the '4' check: tele ('5' / '9') + opt-in -> v5 = 2, go to 36
    a.cs(5, '5'); a.inv(0x6e, EQ, 5, 4); a.mr(5); a.ifz(5, 't', 0x39)
    a.cs(5, '9'); a.inv(0x6e, EQ, 5, 4); a.mr(5); a.ifz(5, 'end')
    a.label('t'); a.cs(5, MK); a.inv(0x71, FLAG, 5); a.mr(5); a.ifz(5, 'end'); a.c(5, 2); a.go(36)
    a.label('end')
    b = A()                                   # before the 33.3 ms cap compare: tele cap 20 ms
    b.c(4, 2); b.if2(0x33, 5, 4, 'k'); b.e(0x17 | 10 << 8, 0x2d00, 0x0131); b.label('k')
    p.IN[mi] = {28: a, 64: b}
print('ok')
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {BET, BISO} | users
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
print('PASS classes5: only balET254, balISO254 (+ startup marker user) changed; branches on instructions')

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
