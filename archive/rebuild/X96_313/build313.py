#!/usr/bin/env python3
"""X96_313: resend every failed 50 MP frame of a burst (retry limit 3 -> 12). Parent: exact X96_312.

Old 312 notes follow for the inherited code path (none of it is re-applied: the parent already has it).
X96_312: HDR+e keeps GCam's single-group plan when the RAW50 sensor can deliver it.

Exact parent: X96_311 unsigned APK. Only classes5.dex changes (helper), and in it only
acquire.bracket149 (one block inserted before the old `single_above_max` reject) and the startup marker text.

Before: a valid single-group HDR+e plan whose exposure was > 1.5x the viewfinder's was rejected
(`X96_157 BRACKET fallback reason=single_above_max`) and replaced by cap158 (independent VF policy), which in
practice requested MORE exposure than the rejected plan (day ER: 20.0 ms/ISO 595 instead of 20.1 ms/ISO 462).
After: if the plan's ISO <= 1600 (main RAW50 sensor maximum), the plan is used as is and
`X96_312 HDR+e plan kept (above 1.5x VF, within sensor)` is logged. Plans above ISO 1600 keep the old fallback
(dark scenes: the fallback then does the most the sensor can). All other reject reasons are unchanged.

Usage: python3 build313.py XENIUS_X96_312_UNSIGNED.apk XENIUS_X96_313_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '1c381c50d9d8c954fb4e8b322b186baff39fe790dac6e41bfd658c8c54175d47', 'parent is not exact X96_312'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '77bcf60f6a0584a7a154c6e1b23a7f0e4fda6298b3cf7bedd8722fe7a9c830df'
A = p.A
RETRY = 0xf1
assert d.methods[RETRY][1] == 'retryInner179'
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; NO WARMUP'
NEWMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; NO WARMUP'
OLDLIM = 'X96_185 RETRY limit 3 reached; not resubmitted'
NEWLIM = 'X96_185 RETRY limit 12 reached; not resubmitted (313)'
LIMIT = 12
p.strings = sorted(set(d.strings + [NEWMSG, NEWLIM]))
p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.remap[d.strings.index(OLDLIM)] = p.SI[NEWLIM]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}
# retryInner179: CU 60 `const/4 v5, 3` ; CU 61 `if-ge v4, v5, -> 110` (limit). Counter X96RETRY179 is reset per
# generation in clear150; X96RETRYSEEN179 still stops a frame number being resent twice.
w = list(s.unpack_from('<%dH' % d.u4(d.codes[RETRY] + 12), d.b, d.codes[RETRY] + 16))
ops = dict(d.ins(w))
assert ops[60] == [0x3512] and ops[61][0] == 0x5435 and ops[110] == [0x011a, d.strings.index(OLDLIM)]
p.REPL[RETRY] = {60: [0x0513, LIMIT]}       # const/16 v5, 12
for k, v in [(OLDMSG, None), (OLDLIM, None)]:
    users = set()
    for mi, co in d.codes.items():
        for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
            if x[0] & 255 == 0x1a and d.strings[x[1]] == k: users.add(mi)
    assert len(users) == 1, (k, users)
CHANGED = RETRY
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
    if i != CHANGED:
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
print('PASS classes5: methods equal; only retryInner179 changed; branches land on instructions')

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
