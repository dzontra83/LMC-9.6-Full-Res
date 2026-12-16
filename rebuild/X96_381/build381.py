#!/usr/bin/env python3
"""X96_381. Exact parent: X96_379 (X96_380 dropped). Only classes5 changes (acquire.apply + startup marker).

Owner 2026-12-16 09:07 (log 5d2b8793): 380 "wasn't -0.3 EV". 380 raised the frame gain GCam sees; in daylight GCam
re-meters on the base frame and brightens back to its target, so only a capped (night) shot would get darker.
381 uses GCam's own exposure value instead, the AeShotParams float site in acquire.apply (X96_230 / 281 path, 50 MP
only, on()): in HDR+e GCam's slider value gets ev278 (lamp: -1.0, then -0.3 more = 281's -1.3) and nothing without a
lamp. Before pc 1051 (v9 = ev278(0), v7 = X96ID): main ('3'), no x96_mainev381_off.txt, no lamp (v9 == 0) -> v9 = -0.3
and on to pc 1187 (adds it to GCam's value, logs 'X96_230/231 ZSL EV offset (main 3 / tele 5) x100=-30
viewfinder TET=0 ...' when it changes; TET 0 marks HDR+e). Lamp case unchanged (-1.3). Tele / UW / ZSL / DCG unchanged.

Usage: python3 build381.py XENIUS_X96_379_UNSIGNED.apk XENIUS_X96_381_UNSIGNED.apk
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
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_381 main 50 MP HDR+e -0.3 EV (GCam exposure value, off: x96_mainev381_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG


OFF = 'x96_mainev381_off.txt'
NEW = [NEWMSG, OFF]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index
APPLY = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'apply'][0]
FLAG = M('Lacquire;', 'flag154'); EQ = M('Ljava/lang/Object;', 'equals'); EV278 = M('Lacquire;', 'ev278')
FM03 = s.unpack('<I', s.pack('<f', -0.3))[0]
o = ops(APPLY)
assert o[1010][0] & 255 == 0x71 and o[1014] == [0x0838, (1062 - 1014) & 0xffff]
assert o[1028] == [0x061a, S('3')] and o[1047] == [0x1071, EV278, 0x0009] and o[1050] == [0x090a] and o[1051] == [0x0812]
assert o[1052] == [0x082d, 0x0809] and o[1054][0] == 0x0838 and o[1056] == [0x0814, FM03 & 0xffff, FM03 >> 16] and o[1059] == [0x89c6]
assert o[1187] == [0x0e1f, d.types.index('Ljava/lang/Float;')]
t = p.A()
t.cs(6, '3'); t.inv(0x6e, EQ, 6, 7); t.mr(8); t.ifz(8, 'end')
t.cs(6, OFF); t.inv(0x71, FLAG, 6); t.mr(8); t.ifz(8, 'end', 0x39)
t.e(0x12 | 8 << 8); t.e(0x2d | 8 << 8, 9 | 8 << 8); t.ifz(8, 'end', 0x39)       # lamp offset present -> old path
t.e(0x14 | 9 << 8, FM03 & 0xffff, FM03 >> 16); t.go(1187)
t.label('end')
p.IN[APPLY] = {1051: t}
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
