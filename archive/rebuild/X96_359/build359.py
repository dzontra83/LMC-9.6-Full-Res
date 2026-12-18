#!/usr/bin/env python3
"""X96_359 = X96_358 (capture branch) + X96_357 noise defaults. Exact parent: X96_358 built from X96_356 with build358.py. Was X96_357: Exact parent: X96_356. Only classes5 changes.

Owner 2026-12-14 (colour blotches in dark areas, "insufficient noise model coeff"): make the two noise-model cuts OFF
by default, i.e. what x96_noiseiso267_off.txt and x96_hdrenoise243_off.txt did becomes the default:
- 267: ZSL noise profile no longer scaled by frame ISO / viewfinder ISO (was S x~0.47, O x~0.22 on 50 MP).
  Old behaviour back with Download/x96_noiseiso267_on.txt.
- 243: HDR+e noise model no longer halved in daylight (242's night x0.5 is unchanged).
  Old behaviour back with Download/x96_hdrenoise243_on.txt.
Done by renaming the two marker strings to *_on.txt and flipping the branch after flag154 (if-nez -> if-eqz).
Noise strength itself is tuned by the owner in the LMC XML (Grain Intensity / Shadow Cleanliness / Dynamic ISO).

Usage: python3 build359.py XENIUS_X96_358_UNSIGNED.apk XENIUS_X96_359_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'eb16ba7c64cd072b620292de6d8e81d771eca08157148ca477a0dff66f928b1a', 'parent is not exact X96_358'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'fc2799c520c996505b2ead9acde78a804c5d9ac773e430625f5a2590b1f92174'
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
assert len(OLDMSG) == 1 and 'X96_358' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_359 = 358 + 357 noise model defaults (267 / 243 cuts off); NO WARMUP')
ON267, ON243 = 'x96_noiseiso267_on.txt', 'x96_hdrenoise243_on.txt'
NEW = [NEWMSG, ON267, ON243]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.remap[d.strings.index('x96_noiseiso267_off.txt')] = p.SI[ON267]
p.remap[d.strings.index('x96_hdrenoise243_off.txt')] = p.SI[ON243]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
NZW, APPLY = M('Lacquire;', 'nzw267'), M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;')
FLAG = M('Lacquire;', 'flag154')
def site(mi, name):
    it = list(d.ins(code_of(mi)))
    for k, (pc, x) in enumerate(it):
        if x[0] & 255 == 0x1a and x[1] == S(name):
            (p1, a), (p2, b), (p3, c) = it[k + 1], it[k + 2], it[k + 3]
            assert a[1] == FLAG and b[0] & 255 == 0x0a and c[0] & 255 == 0x39 and (c[0] >> 8) == (b[0] >> 8), (name, a, b, c)
            return p3, c
    raise AssertionError(name)
p267, w267 = site(NZW, 'x96_noiseiso267_off.txt'); p243, w243 = site(APPLY, 'x96_hdrenoise243_off.txt')
print('sites', p267, p243)
for mi in d.codes:   # each marker string used exactly once
    if mi in (NZW, APPLY): continue
    for j, x in d.ins(code_of(mi)):
        assert not (x[0] & 255 == 0x1a and x[1] in (S('x96_noiseiso267_off.txt'), S('x96_hdrenoise243_off.txt'))), mi
p.REPL[NZW] = {p267: [(w267[0] & 0xff00) | 0x38, w267[1]]}; p.REPL[APPLY] = {p243: [(w243[0] & 0xff00) | 0x38, w243[1]]}
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {NZW, APPLY} | users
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
print('PASS classes5: only nzw267, apply (+ startup marker user) changed; branches on instructions')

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
