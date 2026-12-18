#!/usr/bin/env python3
"""X96_322: opt-in session.uiSwitch_state = 0 (stock Photo value) instead of 2 (landscape AF test).
Owner test of 320/321: item 8 alone (no scenery.subfunction) best — one spike; 9 (stock-like AF) alone terrible;
8+9 spiky. So the Landscape-mode key mattered and our dark AF machinery helps. Next non-Photo key we send:
vivo.control.session.uiSwitch_state = 2. In VivoCamera.apk mUiSwitchState is a bit mask that starts 0 and is changed
only by video modules (ld/g, pa/k); c5/h.m always sends it, so Photo sends 0. Our 2 comes from RawR's copy of the
stock Pro/scenery-pro ProRAW session. echo.mode 2 matches Photo (isSupportPreviewReference); is_ProRaw_on 2 is
Pro/RAW-only but likely needed for full-size RAW, left alone.

Experimental item 10 / Download/x96_ui0322_on.txt: acquire.apply sends uiSwitch_state 0 (session + preview requests).
Stills (fire150/warmInner282) unchanged. Menu item 10 + marker153 entry.
Parent: exact X96_321. Only classes5.dex changes.

Usage: python3 build322.py XENIUS_X96_321_UNSIGNED.apk XENIUS_X96_322_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'e8c5d0264bfd4e85b01518a1074adfefaf8d41fb64e75ce7442c3c7ef027d435', 'parent is not exact X96_321'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '4a969222e9a2527f3f2346e4f7a1bbe10891003488a387c9dc5f718c59653c58'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
APPLY, MK153 = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'), M('Lacquire;', 'marker153')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
FLAG = M('Lacquire;', 'flag154')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; X96_318 preview orientation opt-in; X96_319 gyroID opt-in; X96_320 no-scenery opt-in; X96_321 stock-like AF opt-in; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_322 uiSwitch0 opt-in; NO WARMUP')
MK = 'x96_ui0322_on.txt'
LAB = 'vivo uiSwitch_state 0 like stock Photo (322, AF test)'
p.strings = sorted(set(d.strings + [NEWMSG, MK, LAB])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
oa = ops_of(APPLY)
U = [j for j, x in oa.items() if x == [0x031a, d.strings.index('vivo.control.session.uiSwitch_state')]]; assert len(U) == 1; U = U[0]
CV = U + 7
assert oa[CV] == [0x2312] and oa[CV + 1][0] == 0x1071 and oa[CV + 5][0] & 0xff == 0x6e
b = A(); b.cs(3, MK); b.inv(0x71, FLAG, 3); b.mr(3); b.br(0x38 | 3 << 8, 'two'); b.c(3, 0); b.go(CV + 1); b.label('two')
p.IN[APPLY] = {CV: b}
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 9] and all(od[j] == [0] for j in range(175, 188))
assert ot[0] == [0x0013, 9] and all(ot[j] == [0] for j in range(50, 55))
assert ok[105] == [0x0029, 15] and ok[97] == [0x011a, d.strings.index('x96_stockaf321_on.txt')]
EQS = ok[99][1]
u = A(); u.c(6, 9); u.cs(7, LAB); u.e(0x074d, 0x0604); u.cs(7, MK); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A(); v.c(2, 9); v.cs(3, MK); v.e(0x034d, 0x0201)
w = A(); w.cs(1, MK); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 107)
p.REPL[DLG] = {51: [0x0313, 10]}; p.REPL[TOG] = {0: [0x0013, 10]}
p.IN[DLG] = {175: u}; p.IN[TOG] = {50: v}; p.IN[MK153] = {105: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (APPLY, DLG, TOG, MK153)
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
print('PASS classes5: methods equal; only apply, the two X96E onClick methods and marker153 changed; branches land on instructions')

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
