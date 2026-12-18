#!/usr/bin/env python3
"""X96_314: opt-in long HDR+e frames for a still phone (Download/x96_long314_on.txt): the ISO-cap balancer may
lengthen HDR+e frames to 500 ms instead of 200 ms. Parent: exact X96_313.

Inherited notes:
X96_313: resend every failed 50 MP frame of a burst (retry limit 3 -> 12).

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

Usage: python3 build314.py XENIUS_X96_313_UNSIGNED.apk XENIUS_X96_314_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '96b11ac48e274c37f8dc662867637069d51b611a1a281c1c6bb4699a37e6a329', 'parent is not exact X96_313'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'dcde095e0c9d7c4b9963186156c046d1e40b6c95e88719ca916bf656e4c858e6'
A = p.A
BALET, BALISO, FLAG = 0x94, 0x97, None
assert d.methods[BALET][1] == 'balET209' and d.methods[BALISO][1] == 'balISO209'
FLAG = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'flag154']
assert len(FLAG) == 1; FLAG = FLAG[0]
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; NO WARMUP'
NEWMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; NO WARMUP'
MARK = 'x96_long314_on.txt'
MAX_NS = 500_000_000
p.strings = sorted(set(d.strings + [NEWMSG, MARK]))
p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]
p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}
# balET209 / balISO209 (identical prologue): v12 = requested ISO, v13 = HDR+E flag, v4:v5 = max ET.
# CU 32 if-eqz v13 -> 39 ; CU 34 const-wide/32 v4, 200000000 (HDR+E) ; CU 37 goto/16 -> 49.
# Insert before CU 37: if the marker is set, v4 = 500 ms. v0 is free here (rewritten at CU 51 before use).
for mi in (BALET, BALISO):
    w = list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))
    ops = dict(d.ins(w))
    assert ops[32] == [0x0d38, 7] and ops[34] == [0x0417, 200000000 & 65535, 200000000 >> 16] and ops[37][0] == 0x0029
    a = A()
    a.cs(0, MARK); a.inv(0x71, FLAG, 0); a.mr(0)
    a.br(0x38 | 0 << 8, 'skip')                  # if-eqz v0, skip
    a.e(0x0417, MAX_NS & 65535, MAX_NS >> 16)     # const-wide/32 v4, 500000000
    a.label('skip')
    p.IN[mi] = {37: a}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] == OLDMSG: users.add(mi)
assert len(users) == 1
CHANGED = (BALET, BALISO)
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
    if i not in CHANGED:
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
print('PASS classes5: methods equal; only balET209/balISO209 changed; branches land on instructions')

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
