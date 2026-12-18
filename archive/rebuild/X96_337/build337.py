#!/usr/bin/env python3
"""X96_337: DCG HDR+e ISO handling ON BY DEFAULT (no txt switches) + DCG ISO top 3200. Exact parent: X96_336.
Only classes5 changes (X96V.pv + marker string).
Owner 2026-12-12 20:22 test of 336: floor works (plan 40.9 ms @ 230 -> delivered 23.5 ms @ 400). Night: plan ISO 5100,
asked 637, delivered ISO 3200 + post-RAW boost 3.46 -> the DCG analog top is 3200 (= 400 asked), not 6400.
Owner 20:27: "do 337, and make everything default, not to have txt".
Changes to the 336 code in X96V.pv:
  - 335 switch check (x96_dcgiso335_on.txt) and 336 switch check (x96_dcgrange336_on.txt) -> nops: always on. Still only
    when the request carries vivo.control.forceSensorMode (DCG XML active), 12 MP, still capture, rear 3/4/5/9.
  - high limit: plan > 3200 (was 6400) -> ask 400 (was 800), and SENSOR_EXPOSURE_TIME = ET * plan / 3200, at most 2 x ET
    (max +1 EV longer exposure; anything beyond stays under the plan, as before).
    Log `X96_336 DCG_RANGE high ISO <plan> -> 3200` then `X96_337 DCG_HIGH ET <old> -> <new>`.
Lamp (331-334) features stay opt-in.

Usage: python3 build337.py XENIUS_X96_336_UNSIGNED.apk XENIUS_X96_337_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    'cf3faa4d561ce6755d2f37a94033cd307e8aefecbc3644a59eca0459afcc4c5f', 'parent is not exact X96_336'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '6a2e86d0f687986d74a45884ca00da0316b4fbdd156a777aaa2e92b2ea03961d'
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
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; X96_335 DCG HDR+e ISO /8 opt-in (x96_dcgiso335_on.txt); X96_336 DCG ISO range 50-800 opt-in (x96_dcgrange336_on.txt); NO WARMUP'
NEWMSG = OLDMSG.replace('X96_335 DCG HDR+e ISO /8 opt-in (x96_dcgiso335_on.txt); X96_336 DCG ISO range 50-800 opt-in (x96_dcgrange336_on.txt)',
                        'X96_335 DCG HDR+e ISO /8; X96_336 DCG ISO floor 400; X96_337 DCG top 3200 + default on (no txt)')
NEWS = [NEWMSG, ' -> 3200', 'X96_337 DCG_HIGH ET ', ' -> ']
assert NEWMSG != OLDMSG and OLDMSG in d.strings
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.remap[d.strings.index(' -> 6400')] = p.SI[' -> 3200']
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
LVAL, LVO = M('Ljava/lang/Long;', 'longValue'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
TLONG = T('Ljava/lang/Long;')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
o = ops_of(PV)
S = d.strings.index
assert o[0] == [0x001a, S('x96_dcgiso335_on.txt')] and o[6] == [0x0038, 0x0155]
assert o[157] == [0x001a, S('x96_dcgrange336_on.txt')] and o[163] == [0x0038, 0x006b]
assert o[171] == [0x0013, 6400] and o[173] == [0x0937, 0x0061] and o[175] == [0x0a13, 800]
assert o[177] == [0x0022, TSB] and o[190] == [0x021a, S(' -> 6400')]
assert sum(1 for mi, co in d.codes.items() for j, x in d.ins(list(s.unpack_from('<%dH' % d.u4(co + 12), d.b, co + 16)))
           if x[0] & 255 == 0x1a and x[1] == S(' -> 6400')) == 1           # remapped string used only here
p.REPL = {PV: {6: [0, 0], 163: [0, 0], 171: [0x0013, 3200], 175: [0x0a13, 400]}}
r = A()                                                            # high path, v9 = plan > 3200, v10 = 400 asked
r.e(0x62 | 5 << 8, FET); r.inv(0x6e, BGET, 6, 5); r.mr(12, 2); r.iof(0, 12, TLONG); r.ifz(0, 'x')
r.cast(12, TLONG); r.inv(0x6e, LVAL, 12); r.mr(2, 1)               # v2:v3 = ET
r.e(0x81 | 4 << 8 | 9 << 12); r.e(0xbd | 2 << 8 | 4 << 12)         # v2 *= (long) plan
r.e(0x16 | 4 << 8, 3200); r.e(0xbe | 2 << 8 | 4 << 12)             # v2 /= 3200
r.inv(0x6e, LVAL, 12); r.mr(4, 1); r.e(0xbb | 4 << 8 | 4 << 12)    # v4:v5 = 2 * ET
r.e(0x31, 2 | 4 << 8); r.ifz(0, 'ok', 0x3d)                        # cmp-long v0, v2, v4 ; if <= 0 keep v2
r.e(0x04 | 2 << 8 | 4 << 12)                                       # move-wide v2, v4 (cap at 2 x ET)
r.label('ok')
r.inv(0x71, LVO, 2, 3); r.mr(4, 2); r.e(0x62 | 5 << 8, FET); r.inv(0x6e, BSET, 6, 5, 4)
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_337 DCG_HIGH ET '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBO, 0, 12); r.cs(2, ' -> '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBO, 0, 4)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('x')
p.IN = {PV: {177: r}}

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
print('PASS classes5: methods equal; only X96V.pv (+ marker string user) changed (337); branches land on instructions')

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
