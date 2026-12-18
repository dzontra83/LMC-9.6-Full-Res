#!/usr/bin/env python3
"""X96_336: opt-in DCG ISO range 50-800 for 12 MP HDR+e (Download/x96_dcgrange336_on.txt; needs the 335 switch too).
Exact parent: X96_335. Only classes5 changes.
Owner 2026-12-12 20:10 (335 "much better"): driver multiplies the requested ISO by 8 in DCG, confirmed (287 -> 50 -> 400;
732 -> 91 -> 727). A DCG master's note (owner 20:13): DCG has a narrow range, limits per profile: 50-800 for DCG, 50-12800
normal. 50-800 asked = 400-6400 delivered; our logs never show a delivered ISO above 6400.
Changing GCam's own sensitivity range (tbt.u lower bound -> 400) was looked at and NOT used: GCam turns ISO into gain as
ISO / lower bound (ldp.d, tbt.R), so a lower bound of 400 would make every DCG scene look 8x brighter to GCam's AE tuning,
and tbt.B / NoiseMODELer would see different values (noise rule). Instead the limits are applied where 335 already acts:
X96V.pv, after 335 computed max(50, ISO / 8), before it writes SENSOR_SENSITIVITY:
  plan ISO < 400  -> ISO 50 (= 400) and SENSOR_EXPOSURE_TIME = ET * plan / 400, so ET x ISO stays GCam's plan
                     (main 335 test: 31.2 ms @ 287 -> 22.4 ms @ 400 instead of 31.2 ms @ 400 = +0.48 EV);
  plan ISO > 6400 -> ISO 800 (= 6400, the driver maximum), exposure unchanged (logged, so we learn if it happens);
  400..6400       -> unchanged (335 as before).
Log: `X96_336 DCG_RANGE low ISO <plan> -> 400 ET <old> -> <new>` or `X96_336 DCG_RANGE high ISO <plan> -> 6400`.
Everything else unchanged; the 335 guard (X96B335 / X96V335) still prevents a second pass over the same builder.

Usage: python3 build336.py XENIUS_X96_335_UNSIGNED.apk XENIUS_X96_336_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '45fb64aa3f4e776f7aceef4f014ecb1fad1c36e35d330021f7db3ce93dd3a179', 'parent is not exact X96_335'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == 'a29bc9f7195ceeed22b9ff1628be597ecca2ccab3c55523f9ddf145688245869'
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
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; X96_335 DCG HDR+e ISO /8 opt-in (x96_dcgiso335_on.txt); NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_336 DCG ISO range 50-800 opt-in (x96_dcgrange336_on.txt); NO WARMUP')
SW = 'x96_dcgrange336_on.txt'
NEWS = [NEWMSG, SW, 'X96_336 DCG_RANGE low ISO ', 'X96_336 DCG_RANGE high ISO ', ' -> 400 ET ', ' -> 6400', ' -> ']
assert NEWMSG != OLDMSG and OLDMSG in d.strings
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
p.FIELDS = oldfields; p.FREMAP = list(range(len(oldfields))); p.NEW_BY_CLASS = {}
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
LVAL, LVO = M('Ljava/lang/Long;', 'longValue'), M('Ljava/lang/Long;', 'valueOf', '(J)Ljava/lang/Long;')
TLONG = T('Ljava/lang/Long;')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
o = ops_of(PV)
# 335 block: 149 div-int/lit8 v10, v9, 8 ; 151 const/16 v0, 50 ; 153 if-ge v10, v0, +4 ; 155 const/16 v10, 50 ; 157 Integer.valueOf(v10)
assert o[0] == [0x001a, d.strings.index('x96_dcgiso335_on.txt')]
assert o[149] == [0x0adb, 0x0809] and o[151] == [0x0013, 50] and o[153] == [0x0a35, 4] and o[155] == [0x0a13, 50]
assert o[157] == [0x1071, IVO, 0x000a] and o[161] == [0x0562, FISO] and o[163] == [0x306e, BSET, 0x0356]
r = A()
r.cs(0, SW); r.inv(0x71, FLAG, 0); r.mr(0); r.ifz(0, 'x')
r.ifz(9, 'x', 0x3d)                                                # plan <= 0: leave alone
r.c(0, 400); r.if2(0x34, 9, 0, 'low')                              # plan < 400
r.c(0, 6400); r.if2(0x37, 9, 0, 'x')                               # plan <= 6400: 335 as before
r.c(10, 800)                                                       # high: driver maximum
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_336 DCG_RANGE high ISO '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 9); r.cs(2, ' -> 6400'); r.inv(0x6e, SBS, 0, 2)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0); r.go('x')
r.label('low')                                                     # here v10 == 50 (v9 / 8 < 50)
r.e(0x62 | 5 << 8, FET); r.inv(0x6e, BGET, 6, 5); r.mr(12, 2); r.iof(0, 12, TLONG); r.ifz(0, 'x')
r.cast(12, TLONG); r.inv(0x6e, LVAL, 12); r.mr(2, 1)               # v2:v3 = ET (ns)
r.e(0x81 | 4 << 8 | 9 << 12)                                       # int-to-long v4:v5, v9
r.e(0xbd | 2 << 8 | 4 << 12)                                       # mul-long/2addr v2, v4   (ET * plan)
r.e(0x16 | 4 << 8, 400)                                            # const-wide/16 v4, 400
r.e(0xbe | 2 << 8 | 4 << 12)                                       # div-long/2addr v2, v4   (/ 400)
r.inv(0x71, LVO, 2, 3); r.mr(4, 2)                                 # v4 = Long(new ET)
r.e(0x62 | 5 << 8, FET); r.inv(0x6e, BSET, 6, 5, 4)
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(2, 'X96_336 DCG_RANGE low ISO '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBII, 0, 9)
r.cs(2, ' -> 400 ET '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBO, 0, 12); r.cs(2, ' -> '); r.inv(0x6e, SBS, 0, 2); r.inv(0x6e, SBO, 0, 4)
r.inv(0x6e, SBT, 0); r.mr(0, 2); r.inv(0x71, LG, 0)
r.label('x')
p.IN = {PV: {157: r}}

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
print('PASS classes5: methods equal; only X96V.pv (+ marker string user) changed (336); branches land on instructions')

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
