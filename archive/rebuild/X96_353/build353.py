#!/usr/bin/env python3
"""X96_353. Exact parent: X96_352. Only classes5 changes (acquire.rg + marker). Default on for DCG, no txt.

Owner 2026-12-13 11:23 / 12:07: magenta fringes on main DCG next to bright windows; "Just do it for DCG".
acquire.rg (GCam 9.6's final RGB image, X96_122/123) already calls libtbin rgb_run via N.y with strength 0 (defringe
off since X96_245; only the highlight stretch / 268 tint). 353: when the session is DCG (System property X96DCG339,
set by pv from the request's vivo.control.forceSensorMode, is a camera id, not "-"), strength |= 2 = X96_117
defringe: inside the edge band next to highlights, chroma pulled to its 5x5 median, purple / green pulled to grey.
Non-DCG 12 MP and 50 MP unchanged. Log: `X96_353 DCG defringe s=2 camera <id>`; the X96_123 line shows cells > 0.

Usage: python3 build353.py XENIUS_X96_352_UNSIGNED.apk XENIUS_X96_353_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'a5c568010f4b148e6e256de7ab7e3a690e948cc41d41b49e492de114e111cd4f', 'parent is not exact X96_352'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '9815c796e70c668fb40c172a4a4a1b89ffd661b9252f6e8a15ffc1e8b2d9c519'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
PV, LG = M('Lacquire;', 'rg'), M('Lacquire;', 'lg')
MGET, MPUT, GETP = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/lang/System;', 'getProperties')
EQ = M('Ljava/lang/Object;', 'equals')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
TKEY, ITYPE = T('Landroid/hardware/camera2/CaptureRequest$Key;'), F('Ljava/lang/Integer;', 'TYPE')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_352' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_353 DCG defringe s=2; NO WARMUP')
p.strings = sorted(set(d.strings + [NEWMSG, 'X96DCG339', '-', 'X96_353 DCG defringe s=2 camera '])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
S = d.strings.index
o = dict(d.ins(code_of(PV)))                     # PV = acquire.rg here
assert o[41] == [0x0b13, 0] and o[43] == [0x021a, S('x96_tint268_on.txt')] and o[53][0] == 0x0977
CONCAT = M('Ljava/lang/String;', 'concat')
a = p.A()                                        # v0-v2 free (read-view pointers done at 37), v11 = strength
a.inv(0x71, GETP); a.mr(0, 2); a.cs(1, 'X96DCG339'); a.inv(0x72, MGET, 0, 1); a.mr(1, 2); a.ifz(1, 'x')
a.cs(2, '-'); a.inv(0x6e, EQ, 2, 1); a.mr(2); a.ifz(2, 'x', 0x39)
a.e(0xde | 11 << 8, 11 | 2 << 8)                 # or-int/lit8 v11, v11, 2
a.cast(1, d.types.index('Ljava/lang/String;')); a.cs(2, 'X96_353 DCG defringe s=2 camera '); a.inv(0x6e, CONCAT, 2, 1); a.mr(2, 2); a.inv(0x71, LG, 2)
a.label('x')
p.IN = {PV: {43: a}}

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
print('PASS classes5: only rg (+ marker user) changed')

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
