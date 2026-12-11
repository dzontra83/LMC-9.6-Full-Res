#!/usr/bin/env python3
"""X96_323: landscape AF fix made permanent — main/other rear sessions use stock Photo key values.
Owner (2026-12-11 20:08, log 9170abe3): with 320 (no scenery.subfunction) + 322 (uiSwitch_state 0) "perfect now, not a
single spike". Root cause: the vivo key set we (and RawR) send was copied from stock's Pro/Landscape ("scenery pro")
ProRAW session; scenery.subfunction 5 = Landscape-mode high-res and uiSwitch_state 2 told the HAL it was not Photo.

- acquire.apply: scenery.subfunction always left out; session.uiSwitch_state always 0 (session + preview requests).
  Stills (fire150/warmInner282) unchanged.
- AF-test switches removed: 316 advance_fullsize, 318 orientation, 319 gyroID, 321 stock-like AF are hard-disabled
  (their flag results forced to 0, Download txt no longer works); 319's gyro-version probe in startGyro205 is nopped.
- Experimental menu back to the 4 items of 315 (long HDR+e 314, highlight 278, RAW dump 214, bright-area 291).
Parent: exact X96_322. Only classes5.dex changes.

Usage: python3 build323.py XENIUS_X96_322_UNSIGNED.apk XENIUS_X96_323_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'efdb02af6ef49572429c74884ae75d5895a5ec52c1dfc5680bf36c3319f9545d', 'parent is not exact X96_322'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'c34208c48ea91f6b7315b27fa1259940042047ac6c6e69b99c2e90cabc15d4f2'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
APPLY, SM, OV, START = M('Lacquire;', 'apply', '(Ljava/lang/Object;Ljava/lang/Object;)Ljava/lang/Object;'), M('LX96V;', 'sm'), M('LX96V;', 'ov'), M('Lacquire;', 'startGyro205')
DLG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;I)V'); TOG = M('LX96E;', 'onClick', '(Landroid/content/DialogInterface;IZ)V')
FLAG = M('Lacquire;', 'flag154')
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_316 advance_fullsize opt-in; X96_317 menu fix; X96_318 preview orientation opt-in; X96_319 gyroID opt-in; X96_320 no-scenery opt-in; X96_321 stock-like AF opt-in; X96_322 uiSwitch0 opt-in; NO WARMUP'
NEWMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); NO WARMUP'
OLDLOG = 'X96_320 session without vivo.control.scenery.subfunction'
NEWLOG = 'X96_323 session: stock Photo keys (no scenery.subfunction, uiSwitch_state 0)'
p.strings = sorted(set(d.strings + [NEWMSG, NEWLOG])); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]; p.remap[d.strings.index(OLDLOG)] = p.SI[NEWLOG]
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def items(mi): return list(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
def force_flag(mi, marker, value):
    """At each `const-string vR, marker; invoke-static flag154; move-result vR`, replace move-result with const/4 vR, value."""
    it = dict(items(mi)); sid = d.strings.index(marker); n = 0
    for j, x in it.items():
        if x[0] & 0xff == 0x1a and x[1] == sid and it.get(j + 2, [0])[0] == 0x1071 and it[j + 2][1] == FLAG:
            mr = it[j + 5]; assert mr[0] & 0xff == 0x0a, (hex(mi), j, mr); r = mr[0] >> 8; assert r < 16
            p.REPL.setdefault(mi, {})[j + 5] = [0x12 | r << 8 | (value & 15) << 12]; n += 1
    assert n >= 1, (marker, hex(mi)); return n
def nop_range(mi, a, b):
    for j, x in items(mi):
        if a <= j < b: p.REPL.setdefault(mi, {})[j] = [0] * len(x)
# permanent stock Photo keys
assert force_flag(APPLY, 'x96_noscen320_on.txt', 1) == 1
assert force_flag(APPLY, 'x96_ui0322_on.txt', 1) == 1
# removed AF tests: forced off
assert force_flag(APPLY, 'x96_afs316_on.txt', 0) == 1
assert force_flag(APPLY, 'x96_gyro319_on.txt', 0) == 1
assert force_flag(OV, 'x96_ori318_on.txt', 0) == 1 and force_flag(SM, 'x96_ori318_on.txt', 0) == 1
assert force_flag(OV, 'x96_stockaf321_on.txt', 0) == 1 and force_flag(SM, 'x96_stockaf321_on.txt', 0) == 1
# 319 gyro-version probe in startGyro205: CU 92 .. new-instance Lppj
st = items(START); ppj = [j for j, x in st if x[0] == 0x0322]; assert len(ppj) == 1
assert dict(st)[92] == [0x031c, d.types.index('Landroid/hardware/Sensor;')]
nop_range(START, 92, ppj[0])
# menu back to 4 items
dl = items(DLG); dd = dict(dl)
assert dd[51] == [0x0313, 10] and dd[109] == [0x4612]
smc = [j for j, x in dl if x[0] & 0xff == 0x6e and d.methods[x[1]][1] == 'setMultiChoiceItems']; assert len(smc) == 1
p.REPL[DLG] = {51: [0x0313, 4]}; nop_range(DLG, 109, smc[0])
tg = items(TOG); td = dict(tg)
assert td[0] == [0x0013, 10] and td[24] == [0x4212]
ag = [j for j, x in tg if x[0] & 0xff == 0x46]; assert ag[0] > 24
p.REPL[TOG] = {0: [0x0013, 4]}; nop_range(TOG, 24, ag[0])
users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG, OLDLOG): users.add((mi, d.strings[x[1]]))
assert len(users) == 2, users
CHANGED = (APPLY, SM, OV, START, DLG, TOG)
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
print('PASS classes5: methods equal; only apply, sm, ov, startGyro205 and the two X96E onClick methods changed; branches land on instructions')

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
