#!/usr/bin/env python3
"""X96_316: opt-in vivo session key `vivo.control.advance_fullsize = 1` on the main camera (ID 3), as vivo's stock
camera sends it together with `ai_highresolution = 1` in its 50 MP mode (n3/d.s(): pref_advance_pixel sets both
remosaicAIEnhance and previewAdvanceFullSize). Test for the landscape AF excursions. Experimental item 4
"vivo full-size preview key, main (316)" / Download/x96_afs316_on.txt. Parent: exact X96_315.
Only classes5.dex changes: acquire.apply (one block before the camera-9 extLensInfo check of the session-key block),
X96E.onClick x2 (fifth item written into the existing nop padding) and the startup marker.

Usage: python3 build316.py XENIUS_X96_315_UNSIGNED.apk XENIUS_X96_316_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '891c0bf17cf937a1c7474fdc9891201c76df37d5467300e9d531edd480b93e6e', 'parent is not exact X96_315'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'f1944b278df888a5293467d51825753bb103a24742bba2686e82f316c7fd49af'
A = p.A
DLG = [i for i, m in enumerate(d.methods) if m[0] == 'LX96E;' and m[1] == 'onClick' and m[2] == '(Landroid/content/DialogInterface;I)V']
TOG = [i for i, m in enumerate(d.methods) if m[0] == 'LX96E;' and m[1] == 'onClick' and m[2] == '(Landroid/content/DialogInterface;IZ)V']
APPLY = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'apply' and m[2].startswith('(Ljava/lang/Object;Ljava/lang/Object;)')]
FLAG = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'flag154']
LG = [i for i, m in enumerate(d.methods) if m[0] == 'Lacquire;' and m[1] == 'lg' and m[2] == '(Ljava/lang/String;)V']
assert all(len(x) == 1 for x in (DLG, TOG, APPLY, FLAG, LG))
DLG, TOG, APPLY, FLAG, LG = DLG[0], TOG[0], APPLY[0], FLAG[0], LG[0]
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; NO WARMUP'
NEWMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; NO WARMUP'
LAB = 'vivo full-size preview key, main camera (316, AF test)'
MK = 'x96_afs316_on.txt'
KEY = 'vivo.control.advance_fullsize'
LOGM = 'X96_316 session key vivo.control.advance_fullsize=1 (camera 3)'
p.strings = sorted(set(d.strings + [NEWMSG, LAB, MK, KEY, LOGM]))
p.SI = {v: i for i, v in enumerate(p.strings)}
assert len(p.strings) < 65536
p.remap = [p.SI[v] for v in d.strings]
p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}
def ops_of(mi):
    return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
od, ot, oa = ops_of(DLG), ops_of(TOG), ops_of(APPLY)
SID = lambda v: d.strings.index(v)

# --- apply: session-key block (v14 = pic session builder, v0 = camera id). Insert before CU 4089 (const-string v1,'9').
assert oa[4089] == [0x011a, SID('9')] and oa[4072][0] == 0x0222 and oa[4074] == [0x031a, SID('vivo.control.session.uiSwitch_state')]
assert oa[3903] == [0x011a, SID('3')]
T_KEY = oa[3987][1]; T_INT = oa[4076][1]; M_KINIT = oa[4078][1]; M_VALOF = oa[4082][1]; M_Q = oa[4086][1]; M_EQ = oa[3905][1]
assert oa[4086][0] & 0xff == 0x6e and oa[4082][0] & 0xff == 0x71 and oa[4078][0] & 0xff == 0x70 and oa[4076][0] & 0xff == 0x1c
assert d.methods[M_Q][0] == 'Lpic;' and d.methods[M_Q][1] == 'q' and d.methods[M_EQ][1] == 'equals' and d.methods[M_VALOF][1] == 'valueOf'
a = A()
a.cs(2, MK); a.inv(0x71, FLAG, 2); a.mr(2); a.br(0x38 | 2 << 8, 'skip')          # if-eqz v2 -> skip
a.cs(2, '3'); a.inv(0x6e, M_EQ, 2, 0); a.mr(2); a.br(0x38 | 2 << 8, 'skip')     # "3".equals(cameraId)
a.e(0x22 | 2 << 8, T_KEY)                                                       # new-instance v2, Key
a.cs(3, KEY); a.e(0x1c | 4 << 8, T_INT)                                         # const-class v4, Integer
a.inv(0x70, M_KINIT, 2, 3, 4)
a.c(3, 1); a.inv(0x71, M_VALOF, 3); a.mr(3, 2)
a.inv(0x6e, M_Q, 14, 2, 3)                                                      # pic.q(key, 1)
a.cs(2, LOGM); a.inv(0x71, LG, 2)
a.label('skip')
p.IN[APPLY] = {4089: a}

# --- Experimental dialog: array 4 -> 5, fifth item in the 13-word nop pad (CU 109..121).
assert od[51] == [0x0313, 4] and all(od[j] == [0] for j in range(109, 122))
assert ot[0] == [0x0013, 4] and all(ot[j] == [0] for j in range(24, 29))
b = A()
b.c(6, 4)                                  # const/4 v6, 4
b.cs(7, LAB); b.e(0x074d, 0x0604)          # aput-object v7, v4, v6
b.cs(7, MK); b.inv(0x71, FLAG, 7); b.mr(8)
b.e(0x084e, 0x0605)                        # aput-boolean v8, v5, v6
assert len(b.w) == 13
t = A()
t.c(2, 4); t.cs(3, MK); t.e(0x034d, 0x0201)  # aput-object v3, v1, v2
assert len(t.w) == 5
# New strings can only come from IN blocks (REPL ids are OLD ids), so the item is inserted before the nop pad
# (the pad stays as harmless nops).
p.REPL[DLG] = {51: [0x0313, 5]}
p.REPL[TOG] = {0: [0x0013, 5]}
p.IN[DLG] = {109: b}
p.IN[TOG] = {24: t}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (DLG, TOG, APPLY)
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
print('PASS classes5: methods equal; only apply and the two X96E onClick methods changed; branches land on instructions')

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
