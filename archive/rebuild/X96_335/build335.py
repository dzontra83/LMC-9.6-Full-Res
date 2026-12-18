#!/usr/bin/env python3
"""X96_335: opt-in DCG HDR+e ISO fix (Download/x96_dcgiso335_on.txt). Exact parent: X96_334. Only classes5 changes.
Owner 2026-12-12 19:59: in 12 MP DCG, HDR+e frames came back at exactly 8x GCam's planned ISO (tele plan 60.4 ms ISO 391
-> 60.4 ms ISO 3128; main plan 33.3 ms ISO 377 -> 33.3 ms ISO 3012), i.e. 3 stops over the plan, so the lamps clip
although HDR+e plans short frames for them. 8x = the DCG data scale ((8696 - 1024) / (1023 - 64) = 8.0). 12 MP HDR+e
requests go from GCam straight to the driver (no X96_149/157/186 plan lines in 12 MP); 50 MP (GR3) captures at the plan
and keeps the lamps (owner 20:01).
X96V.pv (sees every GCam request while it is still a CaptureRequest.Builder, before GCam builds it) gets, at its start:
12 MP + switch + still capture (intent 2) + rear camera (3/4/5/9) + the request carries vivo.control.forceSensorMode
(i.e. the DCG XML is active) -> SENSOR_SENSITIVITY = max(50, ISO / 8); log
`X96_335 HDRE_ISO id=<cam> mode=<sensor mode> ET=<ns> ISO <requested> -> <new>`. Compare with the shot's refISO.
A builder that already holds the value 335 wrote to it is not divided again (X96B335 / X96V335).
Everything else (ZSL, 50 MP, normal 12 MP, front) unchanged; exceptions fall into pv's catch.

Usage: python3 build335.py XENIUS_X96_334_UNSIGNED.apk XENIUS_X96_335_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '8dbea843d5d5a05f6bf788b513ebb5e11ec7e553227cfac83eee592a27215413', 'parent is not exact X96_334'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'dd9e0dbffe854b51cdc033b8aa3c9edf2ca061fa2f528ffb5546299eec4a01e9'
A = p.A
def M(c, n, sig=None):
    r = [i for i, m in enumerate(d.methods) if m[0] == c and m[1] == n and (sig is None or m[2] == sig)]
    assert len(r) == 1, (c, n, sig, r); return r[0]
def T(t): return d.types.index(t)
oldfields = [(c, t, d.strings[n]) for c, t, n in [s.unpack_from('<HHI', d.b, d.u4(84) + 8 * i) for i in range(d.u4(80))]]
def F(c, n): r = [i for i, (fc, ft, fn) in enumerate(oldfields) if d.types[fc] == c and fn == n]; assert len(r) == 1, (c, n); return r[0]
PV = M('LX96V;', 'pv', '(Ljava/lang/Object;Ljava/lang/Object;)V')
LG, FLAG, ON = M('Lacquire;', 'lg'), M('Lacquire;', 'flag154'), M('Lacquire;', 'on')
MGET, MPUT, GETP, EQ = M('Ljava/util/Map;', 'get'), M('Ljava/util/Map;', 'put'), M('Ljava/lang/System;', 'getProperties'), M('Ljava/lang/Object;', 'equals')
BGET, BSET = M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'get'), M('Landroid/hardware/camera2/CaptureRequest$Builder;', 'set')
KEYI = M('Landroid/hardware/camera2/CaptureRequest$Key;', '<init>', '(Ljava/lang/String;Ljava/lang/Class;)V')
IVO, IVAL = M('Ljava/lang/Integer;', 'valueOf', '(I)Ljava/lang/Integer;'), M('Ljava/lang/Integer;', 'intValue')
SBI = M('Ljava/lang/StringBuilder;', '<init>', '()V')
SBS = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/String;)Ljava/lang/StringBuilder;')
SBO = M('Ljava/lang/StringBuilder;', 'append', '(Ljava/lang/Object;)Ljava/lang/StringBuilder;')
SBII = M('Ljava/lang/StringBuilder;', 'append', '(I)Ljava/lang/StringBuilder;')
SBT = M('Ljava/lang/StringBuilder;', 'toString')
TPIC, TB, TINT, TSB, TKEY = T('Lpic;'), T('Landroid/hardware/camera2/CaptureRequest$Builder;'), T('Ljava/lang/Integer;'), T('Ljava/lang/StringBuilder;'), T('Landroid/hardware/camera2/CaptureRequest$Key;')
PICA, ITYPE = F('Lpic;', 'a'), F('Ljava/lang/Integer;', 'TYPE')
FINT, FISO, FET = (F('Landroid/hardware/camera2/CaptureRequest;', k) for k in ('CONTROL_CAPTURE_INTENT', 'SENSOR_SENSITIVITY', 'SENSOR_EXPOSURE_TIME'))
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_335 DCG HDR+e ISO /8 opt-in (x96_dcgiso335_on.txt); NO WARMUP')
SW = 'x96_dcgiso335_on.txt'
NEWS = [NEWMSG, SW, 'X96ID', '3', '4', '5', '9', 'vivo.control.forceSensorMode', 'X96_335 HDRE_ISO id=', ' mode=', ' ET=', ' ISO ', ' -> ', 'X96B335', 'X96V335']
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
o = ops_of(PV)
assert o[6] == [0x0e1f, TPIC] and o[8] == [0xe654, PICA]          # check-cast v14, Lpic ; iget-object v6, v14, Lpic;->a
r = A()
r.cs(0, SW); r.inv(0x71, FLAG, 0); r.mr(0); r.ifz(0, 'end')
r.inv(0x71, ON); r.mr(0); r.ifz(0, 'end', 0x39)                   # 12 MP only
r.iof(0, 14, TPIC); r.ifz(0, 'end')
r.e(0xe607); r.cast(6, TPIC); r.e(0x6654, PICA)                   # v6 = ((pic) v14).a  [move-object v6,v14 ; iget-object v6,v6,a]
r.iof(0, 6, TB); r.ifz(0, 'end'); r.cast(6, TB)
r.e(0x62 | 1 << 8, FINT); r.inv(0x6e, BGET, 6, 1); r.mr(7, 2); r.iof(0, 7, TINT); r.ifz(0, 'end')
r.cast(7, TINT); r.inv(0x6e, IVAL, 7); r.mr(7); r.c(0, 2); r.if2(0x33, 7, 0, 'end')     # STILL_CAPTURE only
r.inv(0x71, GETP); r.mr(1, 2); r.cs(2, 'X96ID'); r.inv(0x72, MGET, 1, 2); r.mr(8, 2); r.ifz(8, 'end')
for k in ['3', '4', '5', '9']:
    r.cs(2, k); r.inv(0x6e, EQ, 2, 8); r.mr(2); r.ifz(2, 'rear', 0x39)
r.go('end')
r.label('rear')
r.e(0x22 | 2 << 8, TKEY); r.cs(3, 'vivo.control.forceSensorMode'); r.e(0x62 | 4 << 8, ITYPE); r.inv(0x70, KEYI, 2, 3, 4)
r.inv(0x6e, BGET, 6, 2); r.mr(11, 2); r.ifz(11, 'end')            # DCG XML active (LMC custom key on the request)
r.e(0x62 | 5 << 8, FISO); r.inv(0x6e, BGET, 6, 5); r.mr(9, 2); r.iof(0, 9, TINT); r.ifz(0, 'end')
r.cast(9, TINT); r.inv(0x6e, IVAL, 9); r.mr(9)
# guard against a second pass over the same builder: skip if it is the builder we changed last and still holds our value
r.cs(2, 'X96B335'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.if2(0x33, 3, 6, 'fresh')
r.cs(2, 'X96V335'); r.inv(0x72, MGET, 1, 2); r.mr(3, 2); r.ifz(3, 'fresh'); r.cast(3, TINT); r.inv(0x6e, IVAL, 3); r.mr(3)
r.if2(0x32, 3, 9, 'end')
r.label('fresh')
r.e(0xdb | 10 << 8, 9 | (8 << 8)); r.c(0, 50); r.if2(0x35, 10, 0, 'ok'); r.c(10, 50); r.label('ok')   # v10 = max(50, v9 / 8)
r.inv(0x71, IVO, 10); r.mr(3, 2); r.e(0x62 | 5 << 8, FISO); r.inv(0x6e, BSET, 6, 5, 3)
r.cs(2, 'X96B335'); r.inv(0x72, MPUT, 1, 2, 6); r.cs(2, 'X96V335'); r.inv(0x72, MPUT, 1, 2, 3)
r.e(0x62 | 5 << 8, FET); r.inv(0x6e, BGET, 6, 5); r.mr(12, 2)
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(1, 'X96_335 HDRE_ISO id='); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBO, 0, 8)
r.cs(1, ' mode='); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBO, 0, 11)
r.cs(1, ' ET='); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBO, 0, 12)
r.cs(1, ' ISO '); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBII, 0, 9); r.cs(1, ' -> '); r.inv(0x6e, SBS, 0, 1); r.inv(0x6e, SBII, 0, 10)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('end')
p.IN = {PV: {0: r}}

users = set()
for mi, co in d.codes.items():
    for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16))):
        if x[0] & 255 == 0x1a and d.strings[x[1]] in (OLDMSG,): users.add((mi, d.strings[x[1]]))
assert len(users) == 1, users
CHANGED = (PV,) + tuple(mi for mi, _ in users if mi != PV)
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
    for j, x in items:                                       # ART: invoke argument count must fit outs
        op = x[0] & 255
        if 0x6e <= op <= 0x72: assert (x[0] >> 12) <= no, ('outs', hex(i), j, x[0] >> 12, no)
        elif 0x74 <= op <= 0x78: assert (x[0] >> 8) <= no, ('outs/range', hex(i), j)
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
print('PASS classes5: methods equal; only X96V.pv (+ marker string user) changed (335); branches land on instructions')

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
