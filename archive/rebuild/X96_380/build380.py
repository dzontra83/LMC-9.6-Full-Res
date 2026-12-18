#!/usr/bin/env python3
"""X96_380. Exact parent: X96_379. Only classes5 changes (acquire.apply + startup marker).

Owner 2026-12-16 09:04: "set also -EV 0.3 to HDR+e on main" (main 50 MP HDR+e brighter than DCG main).
acquire.apply, FM_MATCH branch (50 MP frames only), before 379's old pc 2103 (= the original ratio check, reached by
every path out of the 379 block): HDR+e (he()), X96ID '3' (main), no x96_mainev380_off.txt -> ratio (v6) x 1.2311
(2^0.3). GCam sees 1.23x the gain: about -0.3 EV in its output (less brightening; it also rates the scene darker).
RAW and capture unchanged. Log 'X96_380 MAIN50 HDR+e -0.3 EV: frame gain x1.2311 for GCam, ratio -> ..'.

Usage: python3 build380.py XENIUS_X96_379_UNSIGNED.apk XENIUS_X96_380_UNSIGNED.apk
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'dca0d85b30c91aa0eaa8d48be4716224c98443fc16f76101a00f10a8c313f488', 'parent is not exact X96_379'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '35edf25481f62f6f5cec45bd8921f6a18ca7c8b38f059869d01be65c4184db43'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_379' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_380 main 50 MP HDR+e -0.3 EV (frame gain x1.2311 for GCam, off: x96_mainev380_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG


OFF = 'x96_mainev380_off.txt'
L1 = 'X96_380 MAIN50 HDR+e -0.3 EV: frame gain x1.2311 for GCam, ratio -> '
NEW = [NEWMSG, OFF, L1]
for k in NEW: assert k not in d.strings, k
for k in ('X96ID', '3'): assert k in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
def T(t): return d.types.index(t)
APPLY = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'apply'][0]
FLAG, LG, HE = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg'), M('Lacquire;', 'he')
EQ = M('Ljava/lang/Object;', 'equals')
GETP = M('Ljava/lang/System;', 'getProperties'); MGET = M('Ljava/util/Map;', 'get')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V'); SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBF = M('Ljava/lang/StringBuilder;', 'append', '(F)Ljava/lang/StringBuilder;'); SBT = M('Ljava/lang/StringBuilder;', 'toString', '()Ljava/lang/String;')
TSB = T('Ljava/lang/StringBuilder;')
FEV = s.unpack('<I', s.pack('<f', 1.2311))[0]
o = ops(APPLY)
assert o[2100] == [0x1071, LG, 0x0001] and o[2103] == [0x0714, 1064849900 & 0xffff, 1064849900 >> 16], (o.get(2100), o.get(2103))
assert o[2088] == [0x011a, S('X96_379 TELE50 low light: frame gain x0.55 for GCam (brightening limit), ratio -> ')]
t = p.A()
t.inv(0x71, HE); t.mr(0); t.ifz(0, 'end')
t.inv(0x71, GETP); t.mr(2, 2); t.cs(1, 'X96ID'); t.inv(0x72, MGET, 2, 1); t.mr(2, 2)
t.cs(1, '3'); t.inv(0x6e, EQ, 1, 2); t.mr(1); t.ifz(1, 'end')
t.cs(1, OFF); t.inv(0x71, FLAG, 1); t.mr(1); t.ifz(1, 'end', 0x39)
t.e(0x14 | 0 << 8, FEV & 0xffff, FEV >> 16); t.e(0xc8 | 6 << 8 | 0 << 12)                  # v6 *= 1.2311f
t.e(0x22 | 3 << 8, TSB); t.inv(0x70, SBI, 3)
t.cs(1, L1); t.inv(0x6e, SBS, 3, 1); t.inv(0x6e, SBF, 3, 6)
t.inv(0x6e, SBT, 3); t.mr(1, 2); t.inv(0x71, LG, 1)
t.label('end')
p.IN[APPLY] = {2103: t}
CHANGED = {APPLY}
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
print('PASS classes5: only acquire.apply changed (+ marker); branches on instructions')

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
