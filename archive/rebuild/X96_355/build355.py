#!/usr/bin/env python3
"""X96_355. Exact parent: X96_354. Only classes5 changes (acquire.apply + marker).

Owner 2026-12-13 16:37 (log d9e130e7): after 354 DCG HDR+e plans only 11 frames (`max payload frames = -1`,
PLAN_VECTOR 11) — with -1 GCam uses its own count, not LMC's HDR+e frames; "disable the limit for 12mp, everywhere".
355: at GCam's max_hdr_plus_burst_frame_count read, 12 MP (on() false) + HDR+e (he()): return LMC's HDR+e frame
count (mod.add.setHDRFcount) with no cap (no 25/30, no 260 memory cut, no 6) and skip 339.
Log: `max payload frames = -1 -> 12 MP HDR+e: N (LMC HDR+e frames, no limit)`. 12 MP ZSL and 50 MP unchanged.

Usage: python3 build355.py XENIUS_X96_354_UNSIGNED.apk XENIUS_X96_355_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '92661dadc17d3dcd3cd0c400ddb492b23b0798e63a1d187f3cb214fb81fdcbb7', 'parent is not exact X96_354'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '8538706bb9cc9e32ea6b817eff949c109e984b4e5f723c05ddc4e0552ab177dd'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
PV, LG = M('Lacquire;', 'apply'), M('Lacquire;', 'lg')
MGET, MPUT, GETP = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/lang/System;', 'getProperties')
EQ = M('Ljava/lang/Object;', 'equals')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
TKEY, ITYPE = T('Landroid/hardware/camera2/CaptureRequest$Key;'), F('Ljava/lang/Integer;', 'TYPE')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_354' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_355 12 MP HDR+e = LMC frames, no limit; NO WARMUP')
p.strings = sorted(set(d.strings + [NEWMSG, ' -> 12 MP HDR+e: ', ' (LMC HDR+e frames, no limit)'])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
S = d.strings.index
o = dict(d.ins(code_of(PV)))                     # PV = acquire.apply
ON, HE, SETF = M('Lacquire;', 'on'), M('Lacquire;', 'he'), M('Lmod/add;', 'setHDRFcount')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
assert o[1890] == [0x011a, S('max_hdr_plus_burst_frame_count')] and o[1938] == [0x0071, SETF, 0]
assert o[2021] == [0x0071, ON, 0] and o[2025] == [0x0039, 0x4d] and o[2102][1] == M('Ljava/lang/StringBuilder;', 'toString')
a = p.A()                                        # live: v10 log builder, v14 GCam's value; v0-v2 free
a.inv(0x71, ON); a.mr(0); a.ifz(0, 'x', 0x39)
a.inv(0x71, HE); a.mr(0); a.ifz(0, 'x')
a.inv(0x71, SETF); a.mr(2); a.ifz(2, 'x', 0x3d)
a.inv(0x71, IVO, 2); a.mr(14, 2)
a.cs(0, ' -> 12 MP HDR+e: '); a.inv(0x6e, SBS, 10, 0); a.inv(0x6e, SBO, 10, 14)
a.cs(0, ' (LMC HDR+e frames, no limit)'); a.inv(0x6e, SBS, 10, 0)
a.go(2102)
a.label('x')
p.IN = {PV: {2021: a}}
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
print('PASS classes5: only apply (+ marker user) changed')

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
