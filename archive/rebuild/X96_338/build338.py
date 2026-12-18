#!/usr/bin/env python3
"""X96_338: DCG night ZSL — viewfinder may slow down to 7 fps (default on, no txt). Exact parent: X96_337.
Only classes5 changes (X96V.pv + marker string; one new field reference CaptureRequest.CONTROL_AE_TARGET_FPS_RANGE).
Owner 2026-12-13 00:41: night ZSL, especially tele, is really dark. Logs: tele DCG ZSL frames are 20 ms at ISO
~4000-5300 with no boost (104454361 / 105353364 / 103854414), vs 337 HDR+e 531 ms @ 3200 (~16x the light).
12 MP ZSL uses the viewfinder frames at the driver's own exposure; the driver's AE is limited by the frame rate.
Owner 00:45: "Let's go with 1" (slower viewfinder in the dark, DCG only).
Change, at the start of X96V.pv (before the 335 block): 12 MP (!on()), request intent PREVIEW (1) or ZSL (5),
rear camera 3/4/5/9, request carries vivo.control.forceSensorMode (DCG XML) -> CONTROL_AE_TARGET_FPS_RANGE = [7, 30]
(a range every rear camera lists in aeAvailableTargetFpsRanges; [15, 30] is not offered) unless GCam's range already
starts at 7 or lower. The driver's AE stays in charge: it only lowers the frame rate (up to ~143 ms per frame) when
the scene needs it, so daylight preview keeps 30 fps. android.util.Range.create is reached by reflection (no new
method ids); the Range is created once and kept in System properties (X96R338).
Log, only when the line changes: `X96_338 DCG_FPS id=<id> intent=<1|5> <GCam's range> -> [7, 30]`.
Test: night tele/main ZSL in DCG; JPEG_EXIF refET should rise above 20 ms in the dark.

Usage: python3 build338.py XENIUS_X96_337_UNSIGNED.apk XENIUS_X96_338_UNSIGNED.apk
"""
import struct as s, hashlib, zlib, zipfile, copy, sys
from pathlib import Path

D = Path(__file__).resolve().parent
BASE, OUT = map(Path, sys.argv[1:3])
assert hashlib.file_digest(BASE.open('rb'), 'sha256').hexdigest() == \
    '33ddda0c7aaba84b3f7797c853b924316db7fb47e1de8fa3790375a9da1ac962', 'parent is not exact X96_337'
z = zipfile.ZipFile(BASE)
(D / 'base.dex').write_bytes(z.read('classes5.dex'))
sys.path.insert(0, str(D))
import dexinfo as d, reloc306 as p   # noqa: E402  (dexinfo reads base.dex)

assert hashlib.sha256(d.b).hexdigest() == '03ca034dbc7d47c8391760fecd54a534fefa6b19f50d14c1e0948bf345b77678'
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
OLDMSG = 'X96_305 exact 308 base; X96_310 AE guard; X96_312 HDR+e plan rule; X96_313 retry 12; X96_314 long HDR+e opt-in; X96_315 menu; X96_317 menu fix; X96_323 stock Photo session keys (no scenery.subfunction, uiSwitch_state 0); X96_324 stall watchdog 5 s; X96_326 window-close logging; X96_329 gentle first HDR+e per session; X96_331 RAW level logging opt-in (x96_levels331_on.txt); X96_332 lamp highlight AE opt-in (x96_hlev332_on.txt); X96_333 lamp plateau RGB opt-in (x96_lamp333_on.txt); X96_334 lamp detector: bump or spike; X96_335 DCG HDR+e ISO /8; X96_336 DCG ISO floor 400; X96_337 DCG top 3200 + default on (no txt); NO WARMUP'
NEWMSG = OLDMSG.replace('; NO WARMUP', '; X96_338 DCG night viewfinder 7-30 fps; NO WARMUP')
FPSN = 'CONTROL_AE_TARGET_FPS_RANGE'
NEWS = [NEWMSG, FPSN, 'android.util.Range', 'java.lang.Comparable', 'create', 'getLower', 'X96R338', 'X96L338',
        'X96_338 DCG_FPS id=', ' intent=', ' ', ' -> ']
assert NEWMSG != OLDMSG and OLDMSG in d.strings
p.strings = sorted(set(d.strings + NEWS)); p.SI = {v: i for i, v in enumerate(p.strings)}
p.remap = [p.SI[v] for v in d.strings]; p.remap[d.strings.index(OLDMSG)] = p.SI[NEWMSG]
newf = (T('Landroid/hardware/camera2/CaptureRequest;'), T('Landroid/hardware/camera2/CaptureRequest$Key;'), FPSN)
assert newf not in oldfields
p.FIELDS = sorted(oldfields + [newf], key=lambda x: (x[0], p.SI[x[2]], x[1])); idx = {x: i for i, x in enumerate(p.FIELDS)}
p.FREMAP = [idx[x] for x in oldfields]; p.NEW_BY_CLASS = {}
FPS = idx[newf]; R = lambda f: p.FREMAP[f]                         # inserted code uses NEW field ids
p.IN = {}; p.REPL = {}; p.REGS = {}; p.OUTS = {}
FORN = M('Ljava/lang/Class;', 'forName', '(Ljava/lang/String;)Ljava/lang/Class;')
GETM = M('Ljava/lang/Class;', 'getMethod'); MINV = M('Ljava/lang/reflect/Method;', 'invoke')
TCLA, TOBA = T('[Ljava/lang/Class;'), T('[Ljava/lang/Object;')
def ops_of(mi): return dict(d.ins(list(s.unpack_from('<%dH' % d.u4(d.codes[mi] + 12), d.b, d.codes[mi] + 16))))
o = ops_of(PV)
assert o[0] == [0x001a, d.strings.index('x96_dcgiso335_on.txt')] and o[8] == [0x0071, ON, 0x0000]
r = A()
r.inv(0x71, ON); r.mr(0); r.ifz(0, 'x', 0x39)                     # 12 MP only
r.iof(0, 14, TPIC); r.ifz(0, 'x')
r.e(0xe607); r.cast(6, TPIC); r.e(0x6654, R(PICA))                 # v6 = ((pic) v14).a
r.iof(0, 6, TB); r.ifz(0, 'x'); r.cast(6, TB)
r.e(0x62 | 1 << 8, R(FINT)); r.inv(0x6e, BGET, 6, 1); r.mr(7, 2); r.iof(0, 7, TINT); r.ifz(0, 'x')
r.cast(7, TINT); r.inv(0x6e, IVAL, 7); r.mr(7)
r.c(0, 1); r.if2(0x32, 7, 0, 'pv'); r.c(0, 5); r.if2(0x33, 7, 0, 'x')   # PREVIEW or ZERO_SHUTTER_LAG
r.label('pv')
r.inv(0x71, GETP); r.mr(1, 2); r.cs(2, 'X96ID'); r.inv(0x72, MGET, 1, 2); r.mr(8, 2); r.ifz(8, 'x')
for k in ['3', '4', '5', '9']:
    r.cs(2, k); r.inv(0x6e, EQ, 2, 8); r.mr(2); r.ifz(2, 'rear', 0x39)
r.go('x')
r.label('rear')
r.e(0x22 | 2 << 8, TKEY); r.cs(3, 'vivo.control.forceSensorMode'); r.e(0x62 | 4 << 8, R(ITYPE)); r.inv(0x70, KEYI, 2, 3, 4)
r.inv(0x6e, BGET, 6, 2); r.mr(11, 2); r.ifz(11, 'x')              # DCG XML active
r.e(0x62 | 2 << 8, FPS); r.inv(0x6e, BGET, 6, 2); r.mr(9, 2)      # v2 = key, v9 = GCam's range (may be null)
r.cs(0, 'X96R338'); r.inv(0x72, MGET, 1, 0); r.mr(3, 2); r.ifz(3, 'make'); r.go('have')
r.label('make')                                                    # v3 = Range.create(7, 30), once per process
r.cs(0, 'android.util.Range'); r.inv(0x71, FORN, 0); r.mr(3, 2)
r.cs(0, 'java.lang.Comparable'); r.inv(0x71, FORN, 0); r.mr(4, 2)
r.c(0, 2); r.e(0x23 | 5 << 8 | 0 << 12, TCLA); r.c(0, 0); r.e(0x4d | 4 << 8, 5 | 0 << 8); r.c(0, 1); r.e(0x4d | 4 << 8, 5 | 0 << 8)
r.cs(0, 'create'); r.inv(0x6e, GETM, 3, 0, 5); r.mr(3, 2)
r.c(0, 2); r.e(0x23 | 5 << 8 | 0 << 12, TOBA)
r.c(10, 7); r.inv(0x71, IVO, 10); r.mr(4, 2); r.c(0, 0); r.e(0x4d | 4 << 8, 5 | 0 << 8)
r.c(10, 30); r.inv(0x71, IVO, 10); r.mr(4, 2); r.c(0, 1); r.e(0x4d | 4 << 8, 5 | 0 << 8)
r.c(0, 0); r.inv(0x6e, MINV, 3, 0, 5); r.mr(3, 2)
r.cs(0, 'X96R338'); r.inv(0x72, MPUT, 1, 0, 3)
r.label('have')
r.ifz(9, 'set')
r.inv(0x6e, EQ, 9, 3); r.mr(0); r.ifz(0, 'x', 0x39)               # already ours
r.cs(0, 'android.util.Range'); r.inv(0x71, FORN, 0); r.mr(4, 2)
r.c(0, 0); r.e(0x23 | 5 << 8 | 0 << 12, TCLA); r.cs(0, 'getLower'); r.inv(0x6e, GETM, 4, 0, 5); r.mr(4, 2)
r.c(0, 0); r.e(0x23 | 5 << 8 | 0 << 12, TOBA); r.inv(0x6e, MINV, 4, 9, 5); r.mr(4, 2)
r.iof(0, 4, TINT); r.ifz(0, 'x'); r.cast(4, TINT); r.inv(0x6e, IVAL, 4); r.mr(4)
r.c(0, 7); r.if2(0x37, 4, 0, 'x')                                  # GCam already allows 7 fps or slower
r.label('set')
r.inv(0x6e, BSET, 6, 2, 3)
r.e(0x22 | 0 << 8, TSB); r.inv(0x70, SBI, 0)
r.cs(4, 'X96_338 DCG_FPS id='); r.inv(0x6e, SBS, 0, 4); r.inv(0x6e, SBO, 0, 8)
r.cs(4, ' intent='); r.inv(0x6e, SBS, 0, 4); r.inv(0x6e, SBII, 0, 7)
r.cs(4, ' '); r.inv(0x6e, SBS, 0, 4); r.inv(0x6e, SBO, 0, 9); r.cs(4, ' -> '); r.inv(0x6e, SBS, 0, 4); r.inv(0x6e, SBO, 0, 3)
r.inv(0x6e, SBT, 0); r.mr(0, 2)
r.cs(4, 'X96L338'); r.inv(0x72, MGET, 1, 4); r.mr(5, 2); r.inv(0x6e, EQ, 0, 5); r.mr(5); r.ifz(5, 'x', 0x39)   # same line as last time
r.inv(0x72, MPUT, 1, 4, 0); r.inv(0x71, LG, 0)
r.label('x')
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
            if 0x52 <= x[0] & 255 <= 0x6d: x[1] = p.FREMAP[x[1]]
            if x[0] & 255 == 0x1a: x[1] = p.remap[x[1]]
            elif x[0] & 255 == 0x1b: st = p.remap[x[1] | x[2] << 16]; x[1] = st & 65535; x[2] = st >> 16
            mapped += x
        assert ww == mapped, hex(i)
print('PASS classes5: methods equal; only X96V.pv (+ marker string user) changed (338); branches land on instructions')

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
