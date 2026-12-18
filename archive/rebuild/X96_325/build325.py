#!/usr/bin/env python3
"""X96_325: the 324 stall watchdog and the still-request keys as separate Experimental menu switches.
- Item 5 "Stall watchdog OFF" = Download/x96_wd324_off.txt (the file 324 already reads). Unticked (default) = the 324
  watchdog runs exactly as in 324; ticked = no automatic camera restart (only the `STALL detected, watchdog off` log).
- Item 6 "Stock Photo keys on 50 MP stills" = Download/x96_stillkeys325_on.txt, default OFF. When on, acquire.fire150
  and acquire.warmInner282 send no vivo.control.scenery.subfunction (was 5) and uiSwitch_state 0 (was 2) on the RAW50
  still requests, matching the session/preview keys 323 already uses (stock Photo). Hypothesis under test: the
  Landscape keys on the first still make the HAL switch pipelines, which may cause the first-shot stall / first-shot
  frame losses. Each still burst with the switch on logs `X96_325 still request: stock Photo keys ...`.
- Both names added to the marker153 whitelist (menu preference works, not only the txt file).
Parent: exact X96_324. Only classes5.dex changes.

Usage: python3 build325.py XENIUS_X96_324_UNSIGNED.apk XENIUS_X96_325_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'ddc91de42dfc824e2b3866ef0b4e140b7805afdf15f0c44c608d000e6169fac3', 'parent is not exact X96_324'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'de3a50e8e5bfbdaa865f844b718d4588548d356f69b04157898630e6ece7dd01'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
FIRE, WARM, MK153 = M('Lacquire;', 'fire150'), M('Lacquire;', 'warmInner282'), M('Lacquire;', 'marker153')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
LG, FLAG = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154')
KEY = 'Landroid/hardware/camera2/CaptureRequest$Key;'
KINIT = M(KEY, '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_325 menu: watchdog off / still keys opt-in; NO WARMUP')
WD, SK = 'x96_wd324_off.txt', 'x96_stillkeys325_on.txt'
LWD = 'Stall watchdog OFF: no automatic camera restart (324)'
LSK = 'Stock Photo keys on 50 MP stills: no scenery.subfunction, uiSwitch 0 (325)'
SKLOG = 'X96_325 still request: stock Photo keys (no scenery.subfunction, uiSwitch_state 0)'
UIK = 'vivo.control.session.uiSwitch_state'
p.strings = sorted(set(d.strings + [NEWMSG, SK, LWD, LSK, SKLOG])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))

# A. still keys: before `new-instance v2, Key` for scenery.subfunction; if on: set uiSwitch_state 0, skip both old sets.
for mi, at, nxt in ((FIRE, 521, 557), (WARM, 265, 301)):
    o = ops_of(mi)
    assert o[at] == [0x0222, T(KEY)] and o[at + 2] == [0x031a, d.strings.index('vivo.control.scenery.subfunction')]
    assert o[at + 9] == [0x0313, 5] and o[at + 15][1] == BSET and o[at + 15][2] == 0x32c
    assert o[at + 20] == [0x031a, d.strings.index(UIK)] and o[at + 27] == [0x0313, 2] and o[at + 33][1] == BSET
    assert o[nxt] == [0x0222, T(KEY)]
    a = A()
    a.cs(3, SK); a.inv(0x71, FLAG, 3); a.mr(3); a.br(0x38 | 3 << 8, 'orig')
    if mi == FIRE: a.cs(3, SKLOG); a.inv(0x71, LG, 3)
    a.e(0x22 | 2 << 8, T(KEY)); a.cs(3, UIK); a.e(0x1c | 4 << 8, T('Ljava/lang/Integer;')); a.inv(0x70, KINIT, 2, 3, 4)
    a.c(3, 0); a.inv(0x71, IVAL, 3); a.mr(3, 2); a.inv(0x6e, BSET, 12, 2, 3)
    a.go(nxt)
    a.label('orig')
    p.IN[mi] = {at: a}

# B. menu: 4 -> 6 items.
od, ot, ok = ops_of(DLG), ops_of(TOG), ops_of(MK153)
assert od[51] == [0x0313, 4] and all(od[j] == [0] for j in range(109, 202)) and od[202][0] & 255 == 0x6e
assert ot[0] == [0x0013, 4] and all(ot[j] == [0] for j in range(24, 61)) and ot[61][0] & 255 == 0x46
assert ok[113] == [0x0029, 15] and ok[105] == [0x011a, d.strings.index('x96_ui0322_on.txt')]
EQS = ok[107][1]
u = A()
for idx, lab, mk in ((4, LWD, WD), (5, LSK, SK)):
    u.c(6, idx); u.cs(7, lab); u.e(0x074d, 0x0604); u.cs(7, mk); u.inv(0x71, FLAG, 7); u.mr(8); u.e(0x084e, 0x0605)
v = A()
for idx, mk in ((4, WD), (5, SK)):
    v.c(2, idx); v.cs(3, mk); v.e(0x034d, 0x0201)
w = A()
for mk in (WD, SK):
    w.cs(1, mk); w.inv(0x6e, EQS, 1, 5); w.mr(0); w.br(0x39, 115)
p.REPL[DLG] = {51: [0x0313, 6]}; p.REPL[TOG] = {0: [0x0013, 6]}
p.IN[DLG] = {109: u}; p.IN[TOG] = {24: v}; p.IN[MK153] = {113: w}
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (FIRE, WARM, DLG, TOG, MK153)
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
print('PASS classes5: methods equal; only fire150, warmInner282, the two X96E onClick methods and marker153 changed; branches land on instructions')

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
