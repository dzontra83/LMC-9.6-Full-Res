#!/usr/bin/env python3
"""X200U V2.3 = V2.2 + correct tele RAW geometry.
V2 inherited 281's StaticMetadata override, which reports 8192x6144 (pixel array, active area, raw max) for every
50 MP camera (log: `X96 static metadata main -> 8192x6144` for cameras 3, 4 and 5). Main and UW (LYT-818) really are
8192x6144, but the tele (HP9, 50 MP binned mode 1) delivers 8160x6144; V2's copy pads each row to the 8192 stride, so
GCam treated 32 padding columns as image. Now camera 5 reports 8160x6144 (same three values); main/UW unchanged.
Parent: exact X200U V2.2 unsigned APK. Only classes5.dex changes.
Usage: python3 build_x200u_v23.py XENIUS_X200U_V22_UNSIGNED.apk XENIUS_X200U_V23_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'ffd1c9789569bc80bf23bb5c099b093d5be419ef3970bad0519bd6c57b759cf0', 'parent is not exact X200U V2.2'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402
assert hashlib.sha256(d.b).hexdigest() == '47fb604d3276ae4d84642ae896cc63d3aa98f1fb17059fbfb5f8b4a229fad9a6'
APPLY = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'apply' and m[2].startswith('(Ljava/lang/Object;Ljava/lang/Object;)')]
assert len(APPLY) == 1; APPLY = APPLY[0]
EQ = [i for i, m in enumerate(d.methods) if m[0] == 'Ljava/lang/Object;' and m[1] == 'equals'][0]
OLDLOG = 'X96 static metadata main -> 8192x6144 (pixel array, active area, raw max), black regions cleared'
NEWLOG = 'X200U static metadata -> main/UW 8192x6144, tele 8160x6144 (pixel array, active area, raw max), black regions cleared'
p.strings = sorted(set(d.strings + [NEWLOG])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDLOG)] = p.SI[NEWLOG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
ops = dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[APPLY] + 12), d.b, d.codes[APPLY] + 16))))
assert ops[1642] == [0x061a, d.strings.index('X96SM')] and ops[1647] == [0x070c]          # v7 = camera id string
assert ops[1678] == [0x0213, 8192] and ops[1680] == [0x0313, 6144] and ops[1682] == [0x0412]
assert ops[1729] == [0x001a, d.strings.index(OLDLOG)]
a = p.A(); a.cs(1, '5'); a.inv(0x6e, EQ, 1, 7); a.mr(1); a.br(0x38 | 1 << 8, 'main'); a.c(2, 8160); a.label('main')
p.IN[APPLY] = {1682: a}
CHANGED = (APPLY,)
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    if i not in CHANGED:
        oo = d.codes[i]; n = d.u4(oo + 12); mapped = []
        for j, x in d.ins(list(s.unpack_from('<%dH' % n, d.b, oo + 16))):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert list(s.unpack_from('<%dH' % s.unpack_from('<I', helper, o + 12)[0], helper, o + 16)) == mapped, hex(i)
print('PASS classes5: methods equal; only acquire.apply changed (tele geometry)')

exec('def header(z,i):' + (D / 'build_x96_284.py').read_text().split('def header(z,i):', 1)[1].split('with zipfile.ZipFile(BASE) as a:', 1)[0]
     .replace('assert entry.flag_bits==0 and i.flag_bits==0', 'assert entry.flag_bits & ~0x800 == 0 and i.flag_bits & ~0x800 == 0'))
NEWDATA = {'classes5.dex': helper}
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT, 'w', allowZip64=False, compresslevel=6) as dst:
    for entry in src.infolist():
        i = copy.copy(entry); i._compresslevel = 6
        if i.filename in NEWDATA: header(dst, i); dst.writestr(i, NEWDATA[i.filename])
        else: copyraw(dst, src, i, entry)
with zipfile.ZipFile(BASE) as src, zipfile.ZipFile(OUT) as dst, OUT.open('rb') as f:
    assert dst.testzip() is None and src.namelist() == dst.namelist()
    for i in dst.infolist():
        assert dst.read(i.filename) == NEWDATA.get(i.filename, None) or (i.filename not in NEWDATA and dst.read(i.filename) == src.read(i.filename)), i.filename
        if i.compress_type == 0:
            f.seek(i.header_offset + 26); nn, e = s.unpack('<HH', f.read(4))
            assert (i.header_offset + 30 + nn + e) % (16384 if i.filename.startswith('lib/') else 4) == 0, i.filename
    print('APK CRC, byte equality, alignment PASS', len(dst.infolist()))
(D / 'base.dex').unlink()
print('classes5 SHA256', hashlib.sha256(helper).hexdigest())
print('APK SHA256', hashlib.file_digest(OUT.open('rb'), 'sha256').hexdigest())
