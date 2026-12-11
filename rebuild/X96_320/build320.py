#!/usr/bin/env python3
"""X96_320: opt-in — do not send vivo.control.scenery.subfunction = 5 in the session (landscape AF test).
The key set (ai_highresolution 1, is_ProRaw_on 2, scenery.subfunction 5, echo.mode 2, session.uiSwitch_state 2) was
copied by RawR from vivo's stock camera in its Pro/"scenery pro" (Landscape mode) ProRAW session. In VivoCamera.apk
scenerySubFunction = 5 is set only by the Landscape module (yb/l.c6, high-res path) and the AI agent; normal Photo
mode leaves it 0 and never sends the key (c5/h.m sends it only when == 5). So every third-party 50 MP app tells the
HAL it is vivo's Landscape mode; its AF tuning (RawR: "night AF stayed at infinity") is the suspect.
319's vivo.control.gyroID does not exist in this HAL (IllegalArgumentException: Could not find tag) — keep item 7 off.

- acquire.apply session-key block: if Experimental item 8 / Download/x96_noscen320_on.txt, skip the scenery key
  and log `X96_320 session without vivo.control.scenery.subfunction`. Stills (fire150) are unchanged.
- Menu item 8 + marker153 list entry.
Parent: exact X96_319. Only classes5.dex changes.

Usage: python3 build320.py XENIUS_X96_319_UNSIGNED.apk XENIUS_X96_320_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '0e4f9bf2fe3da748b38a023cdc66a9aa36f47ea1062f2636ef8cf6d9d13bdf9f', 'parent is not exact X96_319'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '2eebca4ae035d044b342c0dec105a6a35c6a728ec10b20ba38c5a23e901be683'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
APPLY, MK153 = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'), M('Lacquire;', 'marker153')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
FLAG, LG = M('Lacquire;', 'flag154'), M('Lacquire;', 'lg')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; X96_318 preview orientation opt-in; X96_319 gyroID opt-in; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_320 no-scenery opt-in; NO WARMUP')
MK = 'x96_noscen320_on.txt'
LAB = 'Leave out vivo Landscape-mode key, 50 MP session (320, AF test)'
LOGM = 'X96_320 session without vivo.control.scenery.subfunction'
p.strings = sorted(set(d.strings + [NEWMSG, MK, LAB, LOGM])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
oa = ops_of(APPLY)
SC = [j for j, x in oa.items() if x == [0x031a, d.strings.index('vivo.control.scenery.subfunction')]]; assert len(SC) == 1; SC = SC[0]
AT, NXT = SC - 2, SC + 15
assert oa[AT][0] == 0x0222 and oa[SC + 12][0] & 0xff == 0x6e and oa[NXT] [0] == 0x0222 and oa[NXT + 2] == [0x031a, d.strings.index('vivo.control.session.uiSwitch_state')]
b = A(); b.cs(2, MK); b.inv(0x71, FLAG, 2); b.mr(2); b.br(0x38 | 2 << 8, 'send')
b.cs(2, LOGM); b.inv(0x71, LG, 2); b.go(NXT)
b.label('send')
p.IN[APPLY] = {AT: b}
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 7] and all(od[j] == [0] for j in range(148, 161)) and od[135] == [0x6612]
assert ot[0] == [0x0013, 7] and all(ot[j] == [0] for j in range(39, 44)) and ot[34] == [0x6212]
assert ok[89] == [0x0029, 15] and ok[81] == [0x011a, d.strings.index('x96_gyro319_on.txt')]
EQS = ok[83][1]
u = A(); u.c(6, 7); u.cs(7, LAB); u.e(0x074d, 0x0604); u.cs(7, MK); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A(); v.c(2, 7); v.cs(3, MK); v.e(0x034d, 0x0201)
w = A(); w.cs(1, MK); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 91)
p.REPL[DLG] = {51: [0x0313, 8]}; p.REPL[TOG] = {0: [0x0013, 8]}
p.IN[DLG] = {148: u}; p.IN[TOG] = {39: v}; p.IN[MK153] = {89: w}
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
