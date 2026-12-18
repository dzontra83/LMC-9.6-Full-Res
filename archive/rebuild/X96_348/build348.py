#!/usr/bin/env python3
"""X96_348. Exact parent: X96_347. Only classes5 changes (X96V.pv + marker). Default on, no txt.

Owner 2026-12-13 11:25: main camera DCG overexposes in ZSL and HDR+e (tele DCG fine). Log 771887a2: every main DCG
shot's result carries CONTROL_POST_RAW_SENSITIVITY_BOOST = 200 (X96_162 `refBoost=200`, 11 of 11 low-ISO main DCG
shots); tele DCG and main non-DCG = 100. GCam multiplies its picture by the post-RAW boost (digital gain after RAW),
so the main DCG picture is 1 stop brighter than the RAW it was exposed for.

348: in X96V.pv, every main-camera (X96ID "3") DCG request (carries vivo.control.forceSensorMode) — preview / ZSL
(intent 1, 5) and still / HDR+e (intent 2) — gets `android.control.postRawSensitivityBoost = 100`.
Post-RAW boost does not change the RAW itself. Log once per process:
`X96_348 DCG main: post-RAW boost requested 100 (driver reported 200)`. Check: `X96_162 … refBoost=100` on main DCG.
If the driver ignores it (still 200), the next step is to override the value GCam reads in the results.

Usage: python3 build348.py XENIUS_X96_347_UNSIGNED.apk XENIUS_X96_348_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '92ef0c2e886a90edd10284937c6726289795c5d4e1157a49916eedd79991182e', 'parent is not exact X96_347'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'fc486b5fcf9be63369befe78af511806e80ea4e59d0f51bbababe12fe1830999'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
PV, LG = M('LX96V;', 'pv'), M('Lacquire;', 'lg')
MGET, MPUT, GETP = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/lang/System;', 'getProperties')
EQ = M('Ljava/lang/Object;', 'equals')
IVO = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
TKEY, ITYPE = T('Landroid/hardware/camera2/CaptureRequest$Key;'), F('Ljava/lang/Integer;', 'TYPE')
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_347' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_348 DCG main post-RAW boost 100; NO WARMUP')
KNAME, LOGM, PROP = 'android.control.postRawSensitivityBoost', 'X96_348 DCG main: post-RAW boost requested 100 (driver reported 200)', 'X96L348'
NEWS = [NEWMSG, KNAME, LOGM, PROP]
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
o = dict(d.ins(code_of(PV)))
# block 1 (intent 1 / 5): v1 props, v6 builder, v8 X96ID, v11 forceSensorMode value; 112 if-eqz v11 -> 292, 114 goto 292
assert o[43][1] == GETP and o[47] == [0x021a, S('X96ID')] and o[95] == [0x3070, KEYI, 0x0432] and o[101] == [0x0b0c]
assert o[112] == [0x0b38, 0xb4] and o[114] == [0x0029, 0xb2]
# block 2 (intent 2): v1 props, v6 builder, v8 X96ID, v11; 399 if-eqz v11 -> 707, 401 sget SENSOR_SENSITIVITY -> v5
assert o[340][1] == GETP and o[344] == [0x021a, S('X96ID')] and o[399] == [0x0b38, 0x134] and o[401][0] == 0x0562

def blk(tag):
    a = p.A()                                   # free: v0 v2 v3 v4 (rewritten right after)
    a.cs(2, '3'); a.inv(0x6e, EQ, 2, 8); a.mr(2); a.ifz(2, 'x' + tag)
    a.e(0x22 | 2 << 8, TKEY); a.cs(3, KNAME); a.e(0x62 | 4 << 8, ITYPE); a.inv(0x70, KEYI, 2, 3, 4)
    a.c(3, 100); a.inv(0x71, IVO, 3); a.mr(3, 2); a.inv(0x6e, BSET, 6, 2, 3)
    a.cs(2, PROP); a.inv(0x72, MGET, 1, 2); a.mr(3, 2); a.ifz(3, 'x' + tag, 0x39)
    a.inv(0x72, MPUT, 1, 2, 2); a.cs(2, LOGM); a.inv(0x71, LG, 2)
    a.label('x' + tag)
    return a
p.IN = {PV: {114: blk('a'), 401: blk('b')}}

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
