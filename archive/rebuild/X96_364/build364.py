#!/usr/bin/env python3
"""X96_364. Exact parent: X96_363. Only classes5 changes.

Owner 2026-12-14 14:52 ("revert sabre sharp to 1.05 for all lenses equal"): GR1 Sabre sharpness the same on every lens,
the main-camera ladder of 346: x1.05 below ISO 800, x1.025 for 800-1599, x1.00 from 1600 (sh219), x1.05 from open (sq217).
Before: tele x1.10 / x1.05 / x1.00, UW x1.00 always, main as above.
 - sh219 pc 52 (UW -> x1.00) and pc 92 (only main gets the 346 step down): nop.
 - sq217 pc 54 (only main gets x1.05 from open): nop; pc 76 (UW -> x1.00): goto 80.
x96_gr1sharp346_off.txt: every lens back to x1.10 / x1.05 / x1.00 (UW included); x96_sabresharp217_off.txt: x1.00 as before.

Usage: python3 build364.py XENIUS_X96_363_UNSIGNED.apk XENIUS_X96_364_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '5f8cc7cd1299cad92c5ded8119db8dd42bf51e8070bb1b077fb3d4d1c3470b50', 'parent is not exact X96_363'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '962c3cab8079276bc599eb93e03c24349898da6ac6de3360bd87bc84da2ff4a9'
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
assert len(OLDMSG) == 1 and 'X96_363' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_364 GR1 Sabre sharpness equal on all lenses: x1.05 / x1.025 / x1.00 by ISO (old: x96_gr1sharp346_off.txt); NO WARMUP')
NEW = [NEWMSG]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
SH, SQ = M('Lacquire;', 'sh219'), M('Lacquire;', 'sq217')
o = ops(SH)
assert o[40] == [0x011a, S('X96ID')] and o[46] == [0x011a, S('4')] and o[52] == [0x0039, 14] and o[66] == [0x0213, 1000]
assert o[54] == [0x0213, 1100] and o[60] == [0x0213, 1050] and o[86] == [0x011a, S('3')] and o[92] == [0x0038, 16]
assert o[94] == [0x0113, 1100] and o[98] == [0x0213, 1050] and o[106] == [0x0213, 1025]
p.REPL[SH] = {52: [0x0000, 0x0000], 92: [0x0000, 0x0000]}
o = ops(SQ)
assert o[28] == [0x0413, 1100] and o[48] == [0x031a, S('3')] and o[54] == [0x0038, 4] and o[56] == [0x0413, 1050]
assert o[70] == [0x031a, S('4')] and o[76] == [0x0038, 4] and o[78] == [0x0413, 1000]
p.REPL[SQ] = {54: [0x0000, 0x0000], 76: [0x0029, 4]}
users = {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(OLDMSG)}
assert len(users) == 1
CHANGED = {SH, SQ} | users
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
print('PASS classes5: only sh219, sq217 (+ startup marker user) changed; branches on instructions')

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
