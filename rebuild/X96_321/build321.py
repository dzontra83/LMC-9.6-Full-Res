#!/usr/bin/env python3
"""X96_321: opt-in stock-like preview AF on the main camera — none of our AF/AE tricks (landscape AF test).
dumpsys media.camera (owner, 2026-12-11): stock preview runs CONTINUOUS_PICTURE with AF/AE regions weight 0 the whole
time (AF state never changed in the captured window, HAL-tracked region only). GCam's preview AF is driven by our own
machinery: X96_152 picture->video override (ov), X96_136/225/227 dark-scene state machine (sm: centre AF/AE regions
weight 1000, AUTO "hold" + AE lock, expiry, re-sends). Each switch re-sends the repeating request and restarts AF
(event log: PASSIVE_FOCUSED -> PASSIVE_SCAN -> AUTO/INACTIVE within 0.8 s).

Experimental item 9 / Download/x96_stockaf321_on.txt:
- LX96V.ov: return before any override (GCam's own AF mode/regions/AE lock stay as GCam set them). 318 block still runs.
- LX96V.sm: after the 318 block, set m = 0 and return (no dark/hold state machine, no re-sends; AF_FRAME trace still
  logs from vf). Tap AF stays GCam's own.
Parent: exact X96_320. Only classes5.dex changes.

Usage: python3 build321.py XENIUS_X96_320_UNSIGNED.apk XENIUS_X96_321_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'c4a0bbae55a0b5a9d92275c99d9243f027c996053f58be21b8880ff38eba0f67', 'parent is not exact X96_320'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '5b29bf94673c6077a4d1d267fd7e8b082acbe81a7e23ff1dd5e0813c37f731dd'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
SM, OV, MK153 = M('LX96V;', 'sm'), M('LX96V;', 'ov'), M('Lacquire;', 'marker153')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
FLAG, LG = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; X96_318 preview orientation opt-in; X96_319 gyroID opt-in; X96_320 no-scenery opt-in; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_321 stock-like AF opt-in; NO WARMUP')
MK = 'x96_stockaf321_on.txt'
LAB = 'Stock-like preview AF, no dark-scene AF tricks, main (321)'
p.strings = sorted(set(d.strings + [NEWMSG, MK, LAB])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
oo, osm = ops_of(OV), ops_of(SM)
FM = [i for i, (c, t, n) in enumerate(oldfields) if c == d.types.index('LX96V;') and n == 'm']; assert len(FM) == 1; FM = FM[0]
FCF = [i for i, (c, t, n) in enumerate(oldfields) if c == d.types.index('LX96V;') and n == 'cf']; assert len(FCF) == 1; FCF = FCF[0]
assert oo[103] == [0xd052, FM] and oo[100][1] == LG          # iget v0, v13, m  (first original instruction)
assert osm[325] == [0xf152, FCF] and osm[322][1] == M('LX96V;', 'ri')   # iget v1, v15, cf (first original instruction)
a = A(); a.cs(0, MK); a.inv(0x71, FLAG, 0); a.mr(0); a.br(0x38, 'go'); a.e(0x000e); a.label('go')
p.IN[OV] = {103: a}
b = A(); b.cs(0, MK); b.inv(0x71, FLAG, 0); b.mr(0); b.br(0x38, 'go'); b.c(0, 0); b.e(0x59 | 0 << 8 | 15 << 12, FM); b.e(0x000e); b.label('go')
p.IN[SM] = {325: b}
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 8] and all(od[j] == [0] for j in range(161, 174)) and od[148] == [0x7612]
assert ot[0] == [0x0013, 8] and all(ot[j] == [0] for j in range(44, 49)) and ot[39] == [0x7212]
assert ok[97] == [0x0029, 15] and ok[89] == [0x011a, d.strings.index('x96_noscen320_on.txt')]
EQS = ok[91][1]
u = A(); u.c(6, 8); u.cs(7, LAB); u.e(0x074d, 0x0604); u.cs(7, MK); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A(); v.c(2, 8); v.cs(3, MK); v.e(0x034d, 0x0201)
w = A(); w.cs(1, MK); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 99)
p.REPL[DLG] = {51: [0x0313, 9]}; p.REPL[TOG] = {0: [0x0013, 9]}
p.IN[DLG] = {161: u}; p.IN[TOG] = {44: v}; p.IN[MK153] = {97: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (SM, OV, DLG, TOG, MK153)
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
print('PASS classes5: methods equal; only sm, ov, the two X96E onClick methods and marker153 changed; branches land on instructions')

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
