#!/usr/bin/env python3
"""X96_376. Exact parent: X96_375. Only classes5 changes (X96V.pv + the startup marker text).

Owner 2026-12-15: "main lens is too sharp on DCG main, a tad sharper on tele". Tester's main DCG shot (12 MP HDR+e,
Sabre merge) shows bright halos on leaf edges against the white wall. In 12 MP our app never touched sharpness
(sh219 / sq217 act only in 50 MP GR1), so it is LMC's / the lib's Sabre sharpening table.
Now every 12 MP DCG still request (X96V.pv, before the 350 block, pc 796) scales that table with X96_217's writer
X96Cfa187.t(1, milli): main x0.85, tele / TC x0.93, UW unchanged. The writer rescales from the original values each
time (never compounds) and sq217 puts the originals back at camera open outside GR1; 50 MP GR1 keeps its x1.05 / ...
Off: x96_dcgsharp376_off.txt.

Usage: python3 build376.py XENIUS_X96_375_UNSIGNED.apk XENIUS_X96_376_UNSIGNED.apk
"""



import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '0765402871c3ba383bff5d2e838a1998fc47525aa42e043141b0191c664e06f2', 'parent is not exact X96_375'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402

assert hashlib.sha256(d.b).hexdigest() == '2b8bf25464b2ed0b90077085b20964392f219e88d37b71f26b42192c1903994c'
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def code_of(mi): co = d.codes[mi]; return list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))
def ops(mi): return dict(d.ins(code_of(mi)))
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
OLDMSG = {d.strings[x[1]] for mi in d.codes for j, x in d.ins(code_of(mi))
          if x[0] & 255 == 0x1a and d.strings[x[1]].startswith('X96_305 exact')}
assert len(OLDMSG) == 1 and 'X96_375' in next(iter(OLDMSG)); OLDMSG = OLDMSG.pop()
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_376 DCG 12 MP Sabre sharpness main x0.85 / tele x0.93 (off: x96_dcgsharp376_off.txt); NO WARMUP')
assert NEWMSG != OLDMSG

OFF = 'x96_dcgsharp376_off.txt'
NEW = [NEWMSG, OFF]
for k in NEW: assert k not in d.strings, k
p.strings = sorted(set(d.strings + NEW)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
S = d.strings.index

PV, FLAG, TT = M('LX96V;', 'pv'), M('Lacquire;', 'flag154'), M('LX96Cfa187;', 't')
EQ = M('Ljava/lang/Object;', 'equals')
assert d.methods[TT][2] == '(II)I'
o = ops(PV)
assert o[752] == [0x011a, S('X96_335 HDRE_ISO id=')] and o[757][0] & 255 == 0x6e and o[757][2] == 0x0080   # v8 = camera id
assert o[796][0] & 255 == 0x71 and o[799] == [0x010c] and o[800] == [0x051a, S('X96VISO')]               # v1 / v5 written next
assert o[816] == [0x4312] and o[844] == [0x0412]                                                          # v3 / v4 written later
t = p.A()
t.cs(5, OFF); t.inv(0x71, FLAG, 5); t.mr(5); t.ifz(5, 'skip', 0x39)
t.c(4, 850); t.cs(3, '3'); t.inv(0x6e, EQ, 3, 8); t.mr(3); t.ifz(3, 'go', 0x39)
t.c(4, 930); t.cs(3, '5'); t.inv(0x6e, EQ, 3, 8); t.mr(3); t.ifz(3, 'go', 0x39)
t.cs(3, '9'); t.inv(0x6e, EQ, 3, 8); t.mr(3); t.ifz(3, 'skip')
t.label('go'); t.c(3, 1); t.inv(0x71, TT, 3, 4); t.mr(3)
t.label('skip')
p.IN[PV] = {796: t}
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
