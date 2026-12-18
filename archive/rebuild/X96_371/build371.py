#!/usr/bin/env python3
"""X96_371. Exact parent: X96_370. Only classes5 changes (acquire.gpu235 + the startup marker text).

GR1 viewfinder smooth again while a photo processes: X96_235 (GCam's GL processing contexts at LOW GPU priority) and
X96_239 (GCam's large off-screen draws split into short GPU jobs) are on by default again, as they were from 235 / 239
up to 342. X96_343 had made both opt-in (x96_gpulow235_on.txt / x96_gpusplit239_on.txt) after one tele GR1 timing.

Owner 2026-12-15: "after a shot is fired, viewfinder is choppy". Screen video 14:01: 13-15 display holes of 125-159 ms
every ~235 ms while GCam processes a GR1 shot (the 235 signature: GCam's Sabre draws on 50 MP targets, one GPU job each).
Owner's A/B log 14:24-14:26 (X96_370, same room, GR1 main): with both on 6 GCam contexts lowered, 70 / 152 large draws
split into 762 / 1650 strips; all frames in -> JPEG 8.9 s (17 frames) and 11.7 s (20 frames); with both off 10.5 s and
11.0 s. No consistent speed difference (X96_253 measured 11.8 s on vs 12.5 s off).

acquire.gpu235, same length, same registers:
  pc 1  const-string 'x96_gpulow235_on.txt'    -> 'x96_gpulow235_off.txt'   (string already in classes5, unused)
  pc 7  if-nez v0 (keep 1 when the file exists) -> if-eqz v0 (keep 1 unless the off file exists)
  pc 10 const-string 'x96_gpusplit239_on.txt'  -> 'x96_gpusplit239_off.txt' (string already in classes5, unused)
  pc 16 if-eqz v0 (no split without the file)  -> if-nez v0 (no split only with the off file)
Default mode 7 (1 low priority, 2 split, 4 X96_240 Sabre capture) instead of 4. The old *_on.txt files are ignored.

Usage: python3 build371.py XENIUS_X96_370_UNSIGNED.apk XENIUS_X96_371_UNSIGNED.apk
"""

import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '6c6d8c0d760a3f802ab0903be841514de6f4106075547fb6f8cb29fde7f2731f', 'parent is not exact X96_370'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'cf70e7bc37ded40ca5b774125ebc57001313bb0a7871e26f8ff461b260687d44'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_370' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_371 GR1 viewfinder smooth while processing: 235 / 239 on by default '
                        '(off: x96_gpulow235_off.txt, x96_gpusplit239_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG

NEW = [NEWMSG]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index

GPU, FLAG = M('Lacquire;', 'gpu235'), M('Lacquire;', 'flag154')
LOW_ON, LOW_OFF = 'x96_gpulow235_on.txt', 'x96_gpulow235_off.txt'
SPLIT_ON, SPLIT_OFF = 'x96_gpusplit239_on.txt', 'x96_gpusplit239_off.txt'
# the *_off strings survive from 235 / 239 (343 only stopped using them); nothing else uses either pair
users = lambda st: {mi for mi in d.codes for j, x in d.ins(code_of(mi)) if x[0] & 255 == 0x1a and x[1] == S(st)}
assert users(LOW_ON) == {GPU} and users(SPLIT_ON) == {GPU} and users(LOW_OFF) == set() and users(SPLIT_OFF) == set()
o = ops(GPU)
assert o[0] == [0x1112]                                           # const/4 v1, 1
assert o[1] == [0x001a, S(LOW_ON)] and o[3] == [0x1071, FLAG, 0] and o[6] == [0x000a]
assert o[7] == [0x0039, 3] and o[9] == [0x0112]                   # if-nez v0 -> 10 ; const/4 v1, 0
assert o[10] == [0x001a, S(SPLIT_ON)] and o[12] == [0x1071, FLAG, 0] and o[15] == [0x000a]
assert o[16] == [0x0038, 8]                                       # if-eqz v0 -> 24 (skip the split bit)
assert o[18] == [0x0138, 5] and o[20] == [0x3112] and o[21] == [0x0029, 3] and o[23] == [0x2112]
assert o[24] == [0x001a, S('x96_sabrecap240_off.txt')]
p.REPL[GPU] = {1: [0x001a, S(LOW_OFF)], 7: [0x0038, 3], 10: [0x001a, S(SPLIT_OFF)], 16: [0x0039, 8]}

CHANGED = {GPU}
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
    mapped = []
    for j, x in d.ins(code_of(i)):
        x = list(x)
        if i in CHANGED and j in p.REPL[i]: x = list(p.REPL[i][j])
        if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
        elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
        mapped += x
    assert ww == mapped, hex(i)                                   # every method: old code, remapped (gpu235: + the 4 edits)
n_ = s.unpack_from('<I', helper, hctx['codes'][GPU] + 12)[0]
g = dict(hctx['ins'](list(s.unpack_from('<%dH' % n_, helper, hctx['codes'][GPU] + 16))))
assert g[1] == [0x001a, SI[LOW_OFF]] and g[7] == [0x0038, 3] and g[10] == [0x001a, SI[SPLIT_OFF]] and g[16] == [0x0039, 8]
assert len(code_of(GPU)) == n_
print('PASS classes5: only gpu235 changed (4 instructions, same length) and the marker text')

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
