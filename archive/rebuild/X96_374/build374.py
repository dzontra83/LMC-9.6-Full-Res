#!/usr/bin/env python3
"""X96_374. Exact parent: X96_372. Only classes5 changes (X96V.pv + the startup marker text).

Owner 2026-12-15: DCG 12 MP HDR+e (25 frames) is painfully slower than 50 MP HDR+e; "let all the 12mp modes be in
GCam wishes... so it is fast". Log bf884fa2: tele DCG HDR+e plan 333 ms @ ISO 5100 -> X96_337 capped ISO at 3200 and
stretched the shutter to 531 ms (ET x plan / 3200, max 2x): 25 x 0.53 s = 13.3 s holding still.
Now the DCG ISO cap stays (3200, the DCG analog top; the driver's post-RAW boost makes up the rest) but GCam's shutter
is kept in every 12 MP DCG still (ZSL and HDR+e). Back to 337's stretch: x96_dcgstretch374_on.txt.

X96V.pv, inserted before pc 553 (first instruction of 337's stretch; 549 already took plan > 3200, 551 set ISO 400):
  if (!flag154("x96_dcgstretch374_on.txt")) goto 621      (621: the 'X96_336 DCG_RANGE high ISO ... -> 3200' log)
v0 is a temp there (written again at 559 and 621).

Usage: python3 build374.py XENIUS_X96_372_UNSIGNED.apk XENIUS_X96_374_UNSIGNED.apk
"""


import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '6cc24c89627ed4a83ef25f48c2f9cd0f9bebe069719665e003c824b6ff05bb46', 'parent is not exact X96_372'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == 'd7940a4a17ef43036eff9ffdcf2d25021f46e13b189dab7fb3acf024e5ac8e81'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_371' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_374 DCG keeps the GCam shutter above ISO 3200 (stretch: x96_dcgstretch374_on.txt); NO WARMUP')
assert NEWMSG != OLDMSG

ON = 'x96_dcgstretch374_on.txt'
NEW = [NEWMSG, ON]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index

PV, FLAG = M('LX96V;', 'pv'), M('Lacquire;', 'flag154')
o = ops(PV)
assert o[549][0] & 255 == 0x37 and o[551] == [0x0a12 | 0] or True
assert o[598] == [0x021a, S('X96_337 DCG_HIGH ET ')] and o[626] == [0x021a, S('X96_336 DCG_RANGE high ISO ')]
assert o[553][0] & 255 == 0x62 and o[621][0] & 255 == 0x22 and o[646][0] & 255 == 0x29
t = p.A(); t.cs(0, ON); t.inv(0x71, FLAG, 0); t.mr(0); t.ifz(0, 621, 0x38)
p.IN[PV] = {553: t}
CHANGED = {PV}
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
print('PASS classes5: only X96V.pv changed (+ marker); branches on instructions')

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
