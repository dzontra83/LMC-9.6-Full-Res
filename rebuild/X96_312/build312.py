#!/usr/bin/env python3
"""X96_312: HDR+e keeps GCam's single-group plan when the RAW50 sensor can deliver it.

Exact parent: X96_311 unsigned APK. Only classes5.dex changes (helper), and in it only
acquire.bracket149 (one block inserted before the old `single_above_max` reject) and the startup marker text.

Before: a valid single-group HDR+e plan whose exposure was > 1.5x the viewfinder's was rejected
(`X96_157 BRACKET fallback reason=single_above_max`) and replaced by cap158 (independent VF policy), which in
practice requested MORE exposure than the rejected plan (day ER: 20.0 ms/ISO 595 instead of 20.1 ms/ISO 462).
After: if the plan's ISO <= 1600 (main RAW50 sensor maximum), the plan is used as is and
`X96_312 HDR+e plan kept (above 1.5x VF, within sensor)` is logged. Plans above ISO 1600 keep the old fallback
(dark scenes: the fallback then does the most the sensor can). All other reject reasons are unchanged.

Usage: python3 build312.py XENIUS_X96_311_UNSIGNED.apk XENIUS_X96_312_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '4c9ee8563c678efa5c051837b1e74d7f4bd87640b16574d445c3d8a69f07c861', 'parent is not exact X96_311'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '4a42663a7716b7ccb93d26692088ff9805d894a843a9f7131750f21ea32dd5bb'
A = p.A
BRACKET, LOG, IVAL = 0x9e, 0xcd, 0x1bb
assert d.methods[BRACKET][1] == 'bracket149' and d.methods[LOG][1] == 'lg' and d.methods[IVAL] == ('Ljava/lang/Integer;', 'intValue', '()I')
INT = d.types.index('Ljava/lang/Integer;')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; NO WARMUP'
NEWMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; NO WARMUP'
LOG312 = 'X96_312 HDR+e plan kept (above 1.5x VF, within sensor)'
ISO_MAX = 1600

p.strings = sorted(set(d.strings + [NEWMSG, LOG312]))
p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]        # old string kept, its only use now shows 312
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}

# Old code (bracket149, single-group path): v4:v5 = plan ET*ISO, v2:v3 = VF ET*ISO, v6 = plan ET (Long),
# v7 = plan ISO (Integer, valid149 > 0 already proved both types and ranges), v13 = builder, v0 = properties.
# CU 363: if (2*plan > 3*VF) goto 602 (reject single_above_max). CU 409: build request from v6/v7 (accept).
# The block below is inserted in front of CU 602, so the old branch at 363 now reaches it first.
w = list(s.unpack_from('<%dH' % d.u4(d.codes[BRACKET] + 12), d.b, d.codes[BRACKET] + 16))
ops = dict(d.ins(w))
assert ops[602] == [0x011a, d.strings.index('X96_157 BRACKET fallback reason=single_above_max')]
assert ops[363][0] == 0x013c and 363 + s.unpack('<h', s.pack('<H', ops[363][1]))[0] == 602
assert ops[409][0] == 0x0162          # sget-object v1, SENSOR_EXPOSURE_TIME (accept path)
assert [i for i, x in ops.items() if (x[0] & 255 in (0x29,) or 0x32 <= x[0] & 255 <= 0x3d)
        and i + s.unpack('<h', s.pack('<H', x[1]))[0] == 602] == [363], 'only one branch may reach 602'
a = A()
a.cast(7, INT)                        # check-cast v7, Integer (always true here)
a.inv(0x6e, IVAL, 7); a.mr(1)         # v1 = plan ISO
a.c(10, ISO_MAX)
a.if2(0x36, 1, 10, 'old')             # if-gt v1, v10 -> original reject/fallback
a.cs(1, LOG312); a.inv(0x71, LOG, 1)
a.go(409)                             # accept GCam's plan
a.label('old')
p.IN[BRACKET] = {602: a}

mo = d.u4(52); maps = [s.unpack_from('<HHII', d.b, mo + 4 + i * 12) for i in range(d.u4(mo))]
assert next(x[2] for x in maps if x[0] == 0x1001) == 198
helper = bytes(p.build())
assert helper[12:32] == hashlib.sha1(helper[32:]).digest() and s.unpack_from('<I', helper, 8)[0] == zlib.adler32(helper[12:]) & 0xffffffff
(D / 'classes5.dex').write_bytes(helper)

# Validate: same methods, only bracket149 code changed, branch targets on instruction starts.
hctx = {'data': helper, '__name__': 'scan'}
exec((D / 'dexinfo.py').read_text().replace("Path(__file__).resolve().with_name('base.dex').read_bytes()", 'data')
     .split("if __name__=='__main__':")[0], hctx)
assert hctx['methods'] == d.methods
for i, o in hctx['codes'].items():
    r, ni, no, nt, dbg, n = s.unpack_from('<HHHHII', helper, o)
    ww = list(s.unpack_from('<%dH' % n, helper, o + 16)); items = list(hctx['ins'](ww)); starts = {j for j, x in items}
    for j, x in items:
        op = x[0] & 255
        if op == 0x28: off = s.unpack('b', bytes([x[0] >> 8]))[0]
        elif op == 0x29 or 0x32 <= op <= 0x3d: off = s.unpack('<h', s.pack('<H', x[1]))[0]
        elif op == 0x2a: off = s.unpack('<i', s.pack('<HH', *x[1:]))[0]
        else: off = None
        if off is not None: assert j + off in starts, (hex(i), j, off)
    if i != BRACKET:
        oo = d.codes[i]; on = d.u4(oo + 12)
        old = list(s.unpack_from('<%dH' % on, d.b, oo + 16))
        # string indices shift (two new strings); compare after mapping old string ids
        mapped = []
        for j, x in d.ins(old):
            x = list(x)
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only bracket149 changed; branches land on instructions')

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
